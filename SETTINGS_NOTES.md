# Settings Lab: 3 experiments

Change **one** setting at a time in the SETTINGS LAB block of `agent.py`, restart the bot, have the
same short conversation, and fill in a row. Each saved transcript in `transcripts/` records the settings used.

**Baseline:** Fish Audio s3-pro voice · turn detector model · min_delay 0.5s · interruptions on (0.5s)

# Settings Lab: my experiments

## 1. Voice
- **What I changed:** TTS_MODEL to cartesia sonic-3 from fishaudio s3-pro
- **What I expected:** Voice change
- **What happened:** Voice changed, different persona as well


## 2. Turn detection
- **What I changed:** Changed turn detection to VAD and MIN_DELAY 0.5 → 0.2
- **What I expected:** Echo replies very fast
- **What happened:** Fast but doesn't let me pause with filler words


## 3. Interruption
- **What I changed:** ALLOW_INTERRUPTIONS = False from True
- **What I expected:** Echo takes time to reply when interrupted
- **What happened:** No interruptions logged at all and Echo just goes on and on

