"""P2: Echo, a LiveKit voice bot that qualifies a loan lead.

The pipeline:  your voice ──▶ STT (ears) ──▶ LLM (brain) ──▶ TTS (mouth) ──▶ you hear Echo

All the models run through LiveKit Inference, so the only keys needed are your
LiveKit Cloud ones in .env.local.

Run:  python agent.py dev       then talk to it in the browser (see README)
      python agent.py console   talk to it right here in the terminal
"""
import json
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv
from livekit import agents
from livekit.agents import Agent, AgentServer, AgentSession, TurnHandlingOptions, inference, room_io
from livekit.plugins import ai_coustics

load_dotenv(".env.local")
HERE = Path(__file__).parent

# ══════════════════════════════════════════════════════════════════════════════
#  SETTINGS LAB: change ONE thing at a time, restart, talk, and write down what
#  happened in SETTINGS_NOTES.md. The comments show what each experiment changes.
# ══════════════════════════════════════════════════════════════════════════════

# 1. VOICE (the mouth). Try swapping to the Cartesia voice below and compare.
TTS_MODEL = "fishaudio/s3-pro"
TTS_VOICE = "fa4c9eb3dccc4806b382b40d61c6b10a"
# TTS_MODEL = "cartesia/sonic-3"
# TTS_VOICE = "9626c31c-bec5-4cca-baa8-f8ba9e84c8bc"

# 2. TURN DETECTION (when does Echo decide you've finished talking?)
#    "model" = LiveKit's turn-detector model: listens to WHAT you said, not just silence.
#    "vad"   = silence only: any pause counts as the end of your turn.
TURN_DETECTION = "model"
MIN_DELAY = 0.5   # seconds of silence before Echo may reply. Try 0.2 (snappy) or 1.5 (patient).
MAX_DELAY = 3.0   # the longest Echo will wait, even if you sound unfinished.

# 3. INTERRUPTION (can you cut Echo off mid-sentence?)
ALLOW_INTERRUPTIONS = True   # try False: Echo finishes every sentence, whatever you do
MIN_INTERRUPT_SECONDS = 0.5  # how long you must speak to interrupt. Try 1.5.

# The brain and the ears. Leave these alone unless you're testing them on purpose.
LLM_MODEL = "google/gemma-4-31b-it"
STT_MODEL = "assemblyai/assemblyai-stt-3-7-realtime-agent"
# ══════════════════════════════════════════════════════════════════════════════


class Echo(Agent):
    def __init__(self) -> None:
        super().__init__(instructions=(HERE / "prompt.md").read_text())


server = AgentServer()


@server.rtc_session()
async def entrypoint(ctx: agents.JobContext):
    session = AgentSession(
        stt=inference.STT(model=STT_MODEL),
        llm=inference.LLM(model=LLM_MODEL),
        tts=inference.TTS(model=TTS_MODEL, voice=TTS_VOICE),
        vad=inference.VAD(),  # hears when you start/stop making sound (runs locally)
        turn_handling=TurnHandlingOptions(
            turn_detection=inference.TurnDetector() if TURN_DETECTION == "model" else "vad",
            endpointing={"min_delay": MIN_DELAY, "max_delay": MAX_DELAY},
            interruption={"enabled": ALLOW_INTERRUPTIONS, "min_duration": MIN_INTERRUPT_SECONDS},
        ),
    )

    # When the call ends, save the transcript. Handy for your notes, and in Week 3 (P3)
    # this is where the call summary gets sent to the P1 backend's POST /webhook.
    async def save_transcript():
        folder = HERE / "transcripts"
        folder.mkdir(exist_ok=True)
        lines = [
            {"role": item.role, "text": item.text_content}
            for item in session.history.items
            if getattr(item, "type", "message") == "message" and item.text_content
        ]
        path = folder / f"call-{datetime.now():%Y%m%d-%H%M%S}.json"
        path.write_text(json.dumps({"settings": current_settings(), "transcript": lines}, indent=2))
        print(f"Transcript saved: {path}")

    ctx.add_shutdown_callback(save_transcript)

    await session.start(
        room=ctx.room,
        agent=Echo(),
        room_options=room_io.RoomOptions(
            audio_input=room_io.AudioInputOptions(
                noise_cancellation=ai_coustics.audio_enhancement(model=ai_coustics.EnhancerModel.QUAIL_VF_S),
            ),
        ),
    )
    await session.generate_reply(
        instructions="Greet the caller, say you're Echo calling about the loan enquiry they made, and check it's a good time."
    )


def current_settings() -> dict:
    return {
        "tts": f"{TTS_MODEL} ({TTS_VOICE})",
        "turn_detection": TURN_DETECTION,
        "min_delay": MIN_DELAY,
        "max_delay": MAX_DELAY,
        "interruptions": ALLOW_INTERRUPTIONS,
        "min_interrupt_seconds": MIN_INTERRUPT_SECONDS,
        "llm": LLM_MODEL,
        "stt": STT_MODEL,
    }


if __name__ == "__main__":
    agents.cli.run_app(server)
