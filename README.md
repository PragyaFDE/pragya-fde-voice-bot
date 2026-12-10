# Echo: P2 voice bot

A LiveKit voice agent that **qualifies a loan lead** in about two minutes. It's my P2 for the RevRag FDE training, and the "Echo" companion from my P1 game, [Forward Deployed](https://github.com/PragyaFDE/pragya-fde-assignment).

```
you speak ─▶ STT (ears) ─▶ LLM (brain) ─▶ TTS (mouth) ─▶ Echo speaks
            AssemblyAI     Gemma 4         Fish Audio
            + turn detector decides when you've finished, + noise cancellation on your mic
```

All three models run through **LiveKit Inference**, so the only keys needed are LiveKit Cloud's.

| File | What it is |
|---|---|
| `agent.py` | The bot. The **SETTINGS LAB** block at the top has every setting I experiment with |
| `prompt.md` | Echo's instructions: the loan-qualification use case |
| `SETTINGS_NOTES.md` | My 3 setting experiments: what I changed, what I expected, what happened |
| `transcripts/` | Each call's transcript and settings, saved when the call ends (gitignored) |

## Run it

You need Python 3.13 and a free [LiveKit Cloud](https://cloud.livekit.io) project.

**First time only**

```bash
python3.13 -m venv .venv
.venv/bin/pip install -r requirements.txt
cp .env.example .env.local     # then paste LIVEKIT_URL, LIVEKIT_API_KEY and LIVEKIT_API_SECRET
```

You'll find the three values in LiveKit Cloud under **Settings → API Keys**. Keep `.env.local` private.

**Talk to Echo in the browser**

```bash
.venv/bin/python agent.py dev
```

1. Wait until the terminal says the worker is registered.
2. Open [cloud.livekit.io](https://cloud.livekit.io), go to your project → **Agents → Console**, and click **Start a session**.
3. Allow the microphone. Echo greets you and starts qualifying you as a lead.

**Or talk to it in the terminal** (no browser needed): `.venv/bin/python agent.py console`

`dev` reloads the bot whenever you save `agent.py` or `prompt.md`.

## The Settings Lab

Change **one** setting at a time in `agent.py`, have the same short conversation, then fill in `SETTINGS_NOTES.md`:

| Setting | Try | What to listen for |
|---|---|---|
| Voice (`TTS_MODEL`, `TTS_VOICE`) | The Cartesia voice that's commented out | Does it sound more natural? Faster to start talking? |
| Turn detection (`TURN_DETECTION`, `MIN_DELAY`) | `"vad"`, or `MIN_DELAY = 0.2` / `1.5` | Does Echo cut in when you pause to think, or leave awkward gaps? |
| Interruption (`ALLOW_INTERRUPTIONS`, `MIN_INTERRUPT_SECONDS`) | `False`, or `1.5` | Can you stop Echo mid-sentence? Does a cough or "mm-hmm" stop it? |

## Coming in Week 3 (P3)

When a call ends, `save_transcript()` in `agent.py` already runs. P3 adds one step there: send a summary, signed with HMAC, to `POST /webhook` on my P1 backend, so every finished call shows up on the Field Radio.
