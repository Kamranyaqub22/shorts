# A minimal pipeline to turn a script + voiceover + background clip into a 9:16 Short.
# Requirements:
# - Python 3.10+
# - pip install moviepy==1.0.3 pydub==0.25.1
# - FFmpeg installed and on PATH
#
# Usage:
# python make_short.py \
#   --script "Your spoken script here" \
#   --voiceover path/to/voiceover.mp3 \
#   --background path/to/background.mp4 \
#   --music path/to/music.mp3 \
#   --out out_short.mp4
#
# Notes:
# - If you don't have TTS yet, you can record a temp VO or generate with your preferred TTS provider.
# - Captions are auto-chunked by words-per-minute; tweak --wpm to suit your voice.

import argparse
from moviepy.editor import VideoFileClip, AudioFileClip, TextClip, CompositeVideoClip, vfx
from moviepy.video.fx.all import crop
from moviepy.audio.fx.all import volumex
import math

# --- ADD these two lines ---
from PIL import Image
if not hasattr(Image, "ANTIALIAS"): Image.ANTIALIAS = Image.Resampling.LANCZOS
# ---------------------------


def chunk_script(script:str, wpm:int=130):
    words = script.split()
    seconds_per_word = 60 / wpm
    chunks = []
    i = 0
    while i < len(words):
        chunk_len = min(12, len(words)-i)  # ~1.5–2.5s chunks
        text = " ".join(words[i:i+chunk_len])
        duration = round(chunk_len * seconds_per_word, 2)
        chunks.append((text, duration))
        i += chunk_len
    return chunks

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--script", required=True)
    parser.add_argument("--voiceover", required=True)
    parser.add_argument("--background", required=True)
    parser.add_argument("--music", required=False, default=None)
    parser.add_argument("--out", required=True)
    parser.add_argument("--fps", type=int, default=30)
    parser.add_argument("--wpm", type=int, default=130)
    args = parser.parse_args()

    # Load media
    bg = VideoFileClip(args.background)
    vo = AudioFileClip(args.voiceover)
    vo = vo.set_fps(44100)
    if args.music:
        music = AudioFileClip(args.music).fx(volumex, 0.08)
    else:
        music = None

    # Force 9:16 crop, center
    w, h = bg.size
    target_ratio = 9/16
    if w/h > target_ratio:  # too wide, crop width
        new_w = int(h * target_ratio)
        x1 = (w - new_w)//2
        bg = crop(bg, x1=x1, y1=0, x2=x1+new_w, y2=h)
    elif w/h < target_ratio:  # too tall, crop height
        new_h = int(w / target_ratio)
        y1 = (h - new_h)//2
        bg = crop(bg, x1=0, y1=y1, x2=w, y2=y1+new_h)

    bg = bg.resize(height=1920).set_fps(args.fps)

    # Trim / loop background to VO duration
    duration = vo.duration
    if bg.duration < duration:
        loops = math.ceil(duration / bg.duration)
        bg = bg.loop(n=loops).subclip(0, duration)
    else:
        bg = bg.subclip(0, duration)

    # Compose audio
    if music:
        # Mix VO + music by setting bg music volume lower
        audio = vo.set_fps(44100).audio_fadein(0.1).audio_fadeout(0.1)
        music = music.set_duration(duration).audio_fadeout(0.3)
        # MoviePy mixes by setting a CompositeVideoClip's audio from multiple clips
        from moviepy.editor import CompositeAudioClip
        final_audio = CompositeAudioClip([audio, music])
    else:
        final_audio = vo

    # Captions
    chunks = chunk_script(args.script, args.wpm)
    clips = [bg.set_audio(final_audio)]
    t = 0
    for text, dur in chunks:
        txt = (TextClip(text, fontsize=90, font="Arial-Bold", method="caption", size=(900,None), align="West")
               .set_position(("center","bottom"))
               .set_duration(dur)
               .margin(bottom=160, opacity=0)
               .set_start(t))
        # Add a subtle pop-in
        txt = txt.fx(vfx.fadein, 0.1).fx(vfx.fadeout, 0.1)
        clips.append(txt)
        t += dur

    out = CompositeVideoClip(clips, size=(1080,1920))
    out = out.set_audio(final_audio)
    out.write_videofile(args.out, fps=args.fps, codec="libx264", audio_codec="aac", threads=4, preset="medium")

if __name__ == "__main__":
    main()
