# Shorts Prompts Library

Use these with your LLM of choice. Replace {{...}} with specifics.

## A. Idea → 30-sec Script (≤ 100 words)
You are a world-class YouTube Shorts scriptwriter. Write a punchy, fact-checked script (≤ 100 words) for a vertical Short.
**Niche:** {{niche}}
**Angle/Claim:** {{unique angle}}
**Audience:** {{who it's for}}
**Hook style:** {{pattern from section C}}
**Sources to cite or verify:** {{links or facts}}
Constraints:
- 1-sentence hook (≤ 9 words), then 2–3 tight beats, then CTA.
- Conversational, specific, no fluff, British spelling.
- Add 3 on-screen text beats (<= 4 words each).
Return: `script`, `beats`, `suggested_title` (≤ 55 chars), `hashtags` (3).

## B. Research → Golden Nuggets
Given this topic: {{topic}}, list 5 counterintuitive or little-known facts with source links. Each max 1 sentence. Prefer UK/EU data when relevant.

## C. Hook Patterns (fill the blanks)
- “You’re doing {{X}} wrong — here’s the {{10s fix}}.”
- “The {{risky mistake}} nobody mentions about {{topic}}.”
- “I tried {{method}} for 7 days — results shocked me.”
- “Before you {{action}}, watch this.”
- “{{Number}} things I wish I knew about {{topic}}.”
- “The cheapest way to {{outcome}} in the UK.”

## D. B‑roll / Visual Direction
Give 6 B‑roll ideas to match: {{script}}.
Return stock-style prompts (9:16), specify subject, motion, and framing.

## E. Title Optimiser
Rewrite this title into 8 variations (≤ 55 chars), maximise curiosity, include 1 keyword: {{keyword}}. No clickbait, no ALL CAPS.

## F. Caption Beat Timing
Given this script (≤ 100 words), split into 6 caption beats of ~1.5–2.5 seconds. Output JSON: [{"text": "...","duration_sec": 2.0} ...]

## G. CTA Picker
Suggest 3 CTAs matched to goal = {{follow | comment | click}}. Keep them 5–8 words.

## H. Voice Over Prompt (for TTS)
Style: {{confident, warm, witty}}, Pace: 120–140 wpm, Emphasis on {{keywords}}, Pauses: mid-sentence tiny, end-sentence short.