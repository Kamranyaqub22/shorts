# Automation Blueprint (Make.com)

Goal: Every day at 10:00 Europe/London, pick the next row from the content bank, generate script + TTS, render a vertical Short, upload to YouTube, and write back the URL.

## Prereqs
- Import `shorts_content_bank.csv` into Google Sheets. Name the sheet tab: `bank`.
- Create columns exactly as in the CSV.
- Prepare a folder with background clips (vertical-friendly) in Google Drive OR host a few at fixed URLs.
- Get API keys: OpenAI (or your preferred LLM), ElevenLabs/Azure TTS (or your preferred TTS).
- Connect a YouTube OAuth account in Make.com (YouTube > Upload a video).

## Scenario (high-level modules)
1) **Scheduler** — run daily 10:00 (Europe/London).
2) **Google Sheets > Search Rows** — Spreadsheet: your content bank; Query: `status = "script-ready" AND yt_url = "" AND publish_date <= TODAY()`; Limit: 1; Sort by publish_date asc.
3) **OpenAI > Create Chat Completion** — prompt: use `script_prompt` from the row; Return JSON with `script`, `beats` (3), `suggested_title`, `hashtags` (3).
4) **HTTP > Make a Request (TTS)** — POST to your TTS provider with the `script`; Save MP3 (`voiceover.mp3`).
5) **HTTP > Get File (Background)** — Choose a background video URL, or rotate from a list in a Make variable; Save MP4 (`background.mp4`).
6) **Webhook > Custom (Render Service)** — Send JSON {script, voiceover_url, background_url, music_url?, wpm:130}. Your service responds with `video_url` (mp4).  

   - *Option A (fastest):* Run the provided `make_short.py` on a small VM and expose an endpoint that takes the inputs and returns the rendered file URL (S3/GDrive).
   - *Option B (manual):* Skip this step; render locally with the Python script, then continue from step 8.
7) **YouTube > Upload a video** — File: `video_url` (or local file from step 6/Manual); Title: `suggested_title`; Description: your CTA + hashtags + brief line; Tags: from `hashtags`; Audience: not made for kids (unless applicable); Visibility: Public or Scheduled (10:15 same day).
8) **Google Sheets > Update Row** — Set `status = posted`, write back `yt_url`.
9) **Slack/Email (optional)** — Send yourself the link and analytics reminder.

## Field mappings & tips
- Use a Make variable called `today` = now in Europe/London. Compare `publish_date` as a date.
- In step 3, force the model to return strict JSON. Use a JSON parse module immediately after.
- In step 4, for ElevenLabs: POST `https://api.elevenlabs.io/v1/text-to-speech/{voice_id}` with headers `xi-api-key: YOUR_KEY` and JSON body `{ "text": "<script>", "model_id": "eleven_multilingual_v2" }`.
- In step 7, set a default description template like: `{{script first line}}\n\nMore tips daily. Follow.\n#hashtag1 #hashtag2 #hashtag3`.
- If you schedule instead of publish instantly, set `publishAt` to `{{today 10:15}}` in RFC3339.

## Render microservice (if you want full automation)
- Create a tiny FastAPI/Flask app that wraps `make_short.py` and stores output to a bucket. Return the public URL.
- Ensure FFmpeg is installed in your container. Base image: `python:3.11-slim` + `apt-get install -y ffmpeg`.
- Expose POST `/render` expecting JSON `{script, voiceover_url, background_url, music_url, wpm}`.

Security: store API keys as Make variables/connection secrets. Never hardcode.