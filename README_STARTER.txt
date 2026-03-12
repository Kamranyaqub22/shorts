# YouTube Shorts Starter Kit

Files:
- shorts_content_bank.csv — 30-day calendar template
- shorts_prompts_library.md — prompt templates
- make_short.py — local video assembly (MoviePy)

Quick Start:
1) Fill a row in `shorts_content_bank.csv`.
2) Use prompts in the library to create a ≤100‑word script.
3) Generate a voiceover (e.g., TTS) and pick a background clip.
4) Run: `python make_short.py --script "..." --voiceover vo.mp3 --background bg.mp4 --music bgm.mp3 --out short.mp4`
5) Upload via YouTube Studio or the YouTube Data API.

Reminder: Only use media you own or have licensed. Label realistic AI where required.