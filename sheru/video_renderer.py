"""Render a simple vertical Sheru Bhai story video using free local tools."""
from __future__ import annotations
import json, os, subprocess, textwrap, urllib.request
from datetime import date
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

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
    for p in candidates:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def wrap(draw, text, f, max_width):
    words, lines, line = text.split(), [], ""
    for word in words:
        candidate = (line + " " + word).strip()
        if draw.textbbox((0,0), candidate, font=f)[2] <= max_width:
            line = candidate
        else:
            if line: lines.append(line)
            line = word
    if line: lines.append(line)
    return lines

def main():
    OUT.mkdir(exist_ok=True)
    stories = json.loads((ROOT/"stories/story_bank.json").read_text(encoding="utf-8"))
    story = stories[date.today().toordinal() % len(stories)]
    image_path = OUT/"sheru-character.png"
    if not CHARACTER_URL:
        raise RuntimeError("SHERU_IMAGE_URL is not configured.")
    urllib.request.urlretrieve(CHARACTER_URL, image_path)

    canvas = Image.new("RGB", (W,H))
    pix = canvas.load()
    for y in range(H):
        t = y/H
        c = (int(9+12*t), int(13+9*t), int(27+15*t))
        for x in range(W): pix[x,y] = c
    draw = ImageDraw.Draw(canvas)
    title_font, body_font, small_font = font(72,True), font(48,True), font(32)
    draw.text((72,95), "SHERU BHAI", font=title_font, fill=(236,190,94), stroke_width=2, stroke_fill=(40,25,10))
    draw.text((76,190), story["title"], font=body_font, fill=(255,255,255))
    character = Image.open(image_path).convert("RGBA")
    character.thumbnail((900,1050))
    canvas_rgba = canvas.convert("RGBA")
    canvas_rgba.alpha_composite(character, ((W-character.width)//2, 330))
    canvas = canvas_rgba.convert("RGB")
    draw = ImageDraw.Draw(canvas)
    draw.rounded_rectangle((55,1440,1025,1840), radius=34, fill=(8,10,18), outline=(183,139,60), width=3)
    text = story["hook"] + " " + story["scene"] + " " + story["twist"] + " " + story["ending"]
    lines = wrap(draw, text, small_font, 880)
    y = 1480
    for line in lines[:8]:
        draw.text((95,y), line, font=small_font, fill=(248,244,235))
        y += 43
    still = OUT/"poster.png"
    canvas.save(still)

    narration = " ".join([story["hook"], story["scene"], story["twist"], story["ending"]])
    audio = OUT/"narration.wav"
    run(["espeak-ng","-v","hi","-s","135","-w",str(audio),narration])
    video = OUT/f"sheru-reel-{date.today().isoformat()}.mp4"
    run(["ffmpeg","-y","-loop","1","-i",str(still),"-i",str(audio),
         "-vf","scale=1080:1920,format=yuv420p","-c:v","libx264","-tune","stillimage",
         "-r","30","-c:a","aac","-b:a","128k","-shortest","-movflags","+faststart",str(video)])
    (OUT/"caption.txt").write_text(story["title"]+"\n\n"+story["ending"]+"\n\n#SheruBhai #HinglishStories #Motivation",encoding="utf-8")
    print(f"Created {video}")

if __name__ == "__main__":
    main()
