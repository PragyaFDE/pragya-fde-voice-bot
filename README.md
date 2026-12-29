# Echo: P2 voice bot

A LiveKit voice agent that **qualifies a loan lead** in about two minutes. It's my P2 for the RevRag FDE training. In my P1 game, [Forward Deployed](https://github.com/PragyaFDE/pragya-fde-assignment), Echo is your companion.

| Assignment step | Where it is |
|---|---|
| LiveKit Cloud account + Voice AI quickstart | `agent.py`, built on LiveKit Agents 1.9.2 |
| A short prompt for a real use case | [`prompt.md`](prompt.md): Echo qualifies a loan lead |
| Talk to it in the browser, change one setting at a time | [Run it](#run-it) below, and my notes in [`SETTINGS_NOTES.md`](SETTINGS_NOTES.md) |
| Code and prompt on GitHub | This repo |

## How it works

```
you speak ─▶ STT (ears) ─▶ LLM (brain) ─▶ TTS (mouth) ─▶ Echo speaks
            AssemblyAI     Gemma 4         Fish Audio
            + turn detector decides when you've finished, + noise cancellation on your mic
```

All three models run through **LiveKit Inference**, so the only keys needed are LiveKit Cloud's.

| File | What it is |
|---|---|
| `agent.py` | The bot. The **SETTINGS LAB** block at the top holds every setting I experimented with |
| `prompt.md` | Echo's instructions: the loan-qualification use case |
| `SETTINGS_NOTES.md` | My 3 setting experiments: what I changed, what I expected, what happened |
| `transcripts/` | Each call's transcript and settings, saved when the call ends (gitignored) |

## Run it

You need Python 3.13 and a free [LiveKit Cloud](https://cloud.livekit.io) project.

**First time only**

```bash
python3.13 -m venv .venv
.venv/bin/pip install -r requirements.txt
cp .env.example .env.local     # then fill in LIVEKIT_URL, LIVEKIT_API_KEY and LIVEKIT_API_SECRET
```

The three values are in LiveKit Cloud under **Settings → API Keys**. Keep `.env.local` private; it is gitignored.

**Talk to Echo in the browser**

```bash
.venv/bin/python agent.py dev
```

1. Wait until the terminal says the worker is registered.
2. Open [cloud.livekit.io](https://cloud.livekit.io), go to your project → **Agents → Console**, and click **Start a session**.
3. Allow the microphone. Echo greets you and starts qualifying you as a lead.

**Or talk to it in the terminal** (no browser needed): `.venv/bin/python agent.py console`

`dev` reloads the bot whenever you save `agent.py` or `prompt.md`.

## My setting experiments

I changed a setting in the SETTINGS LAB block, restarted the bot, and had the same short conversation. Full notes: [`SETTINGS_NOTES.md`](SETTINGS_NOTES.md).

| Setting | What I changed | What happened |
|---|---|---|
| Voice | Fish Audio s3-pro → Cartesia sonic-3 | The voice changed, and Echo felt like a different persona too |
| Turn detection | Turn detector model → VAD, and `MIN_DELAY` 0.5 s → 0.2 s | Much faster replies, but Echo cut in when I paused with filler words |
| Interruption | `ALLOW_INTERRUPTIONS` True → False | Echo no longer stopped when I spoke; it talked to the end of its reply |

To try them yourself:

| Setting | Try | What to listen for |
|---|---|---|
| Voice (`TTS_MODEL`, `TTS_VOICE`) | The Cartesia voice that's commented out | Does it sound more natural? Faster to start talking? |
| Turn detection (`TURN_DETECTION`, `MIN_DELAY`) | `"vad"`, or `MIN_DELAY = 0.2` / `1.5` | Does Echo cut in when you pause to think, or leave awkward gaps? |
| Interruption (`ALLOW_INTERRUPTIONS`, `MIN_INTERRUPT_SECONDS`) | `False`, or `1.5` | Can you stop Echo mid-sentence? Does a cough or "mm-hmm" stop it? |

## Keys

No key is in this repo. LiveKit's URL, key and secret live only in `.env.local`, which git ignores. `.env.example` holds placeholders.
