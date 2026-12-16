"""Render a vertical Sheru Bhai story video with original locally generated BGM."""
from __future__ import annotations

import json
import subprocess
import urllib.request
import wave
from datetime import date
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from sheru.music_bed import create_music_bed

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output"
CHARACTER_URL = "https://cdn.creativeclaw.co/u/8ae3bef9/images/d343954a-98f5-42d9-ba56-9084c1f0e581.png"
W, H = 1080, 1920


def run(cmd: list[str]) -> None:
    subprocess.run(cmd, check=True)


def font(size: int, bold: bool = False):
    candidates = [
        "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for candidate in candidates:
        if Path(candidate).exists():
            return ImageFont.truetype(candidate, size)
    return ImageFont.load_default()


def wrap(draw, text, selected_font, max_width):
    words, lines, line = text.split(), [], ""
    for word in words:
        candidate = (line + " " + word).strip()
        if draw.textbbox((0, 0), candidate, font=selected_font)[2] <= max_width:
            line = candidate
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def main():
    OUT.mkdir(exist_ok=True)
    stories = json.loads((ROOT / "stories/story_bank.json").read_text(encoding="utf-8"))
    story = stories[date.today().toordinal() % len(stories)]
    image_path = OUT / "sheru-character.png"
    if not CHARACTER_URL:
        raise RuntimeError("SHERU_IMAGE_URL is not configured.")
    urllib.request.urlretrieve(CHARACTER_URL, image_path)

    canvas = Image.new("RGB", (W, H))
    pixels = canvas.load()
    for y in range(H):
        t = y / H
        shade = (int(9 + 12 * t), int(13 + 9 * t), int(27 + 15 * t))
        for x in range(W):
            pixels[x, y] = shade

    draw = ImageDraw.Draw(canvas)
    title_font, body_font, small_font = font(72, True), font(48, True), font(32)
    draw.text((72, 95), "SHERU BHAI", font=title_font, fill=(236, 190, 94), stroke_width=2, stroke_fill=(40, 25, 10))
    draw.text((76, 190), story["title"], font=body_font, fill=(255, 255, 255))
    character = Image.open(image_path).convert("RGBA")
    character.thumbnail((900, 1050))
    canvas_rgba = canvas.convert("RGBA")
    canvas_rgba.alpha_composite(character, ((W - character.width) // 2, 330))
    canvas = canvas_rgba.convert("RGB")

    draw = ImageDraw.Draw(canvas)
    draw.rounded_rectangle((55, 1440, 1025, 1840), radius=34, fill=(8, 10, 18), outline=(183, 139, 60), width=3)
    text = " ".join(story[key] for key in ("hook", "scene", "twist", "ending"))
    y = 1480
    for line in wrap(draw, text, small_font, 880)[:8]:
        draw.text((95, y), line, font=small_font, fill=(248, 244, 235))
        y += 43

    still = OUT / "poster.png"
    canvas.save(still)

    narration = " ".join(story[key] for key in ("hook", "scene", "twist", "ending"))
    voice_path = OUT / "narration.wav"
    music_path = OUT / "original-cinematic-bgm.wav"
    run(["espeak-ng", "-v", "hi", "-s", "135", "-w", str(voice_path), narration])

    with wave.open(str(voice_path), "rb") as voice:
        duration = voice.getnframes() / voice.getframerate()
    create_music_bed(music_path, duration)

    video = OUT / f"sheru-reel-{date.today().isoformat()}.mp4"
    run([
        "ffmpeg", "-y", "-loop", "1", "-i", str(still), "-i", str(voice_path), "-i", str(music_path),
        "-filter_complex",
        "[1:a]volume=1.0[voice];[2:a]volume=0.14[bgm];"
        "[voice][bgm]amix=inputs=2:duration=first:dropout_transition=2,"
        "alimiter=limit=0.95[aout]",
        "-map", "0:v:0", "-map", "[aout]",
        "-vf", "scale=1080:1920,format=yuv420p",
        "-c:v", "libx264", "-tune", "stillimage", "-r", "30",
        "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(video),
    ])

    caption = story["title"] + "\n\n" + story["ending"] + "\n\n#SheruBhai #HinglishStories #Motivation"
    (OUT / "caption.txt").write_text(caption, encoding="utf-8")
    print(f"Created {video}")


if __name__ == "__main__":
    main()
