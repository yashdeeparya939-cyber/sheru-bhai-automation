"""Validate the generated Reel before it can be handed to later stages."""
from __future__ import annotations
import json, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output"

def main() -> None:
    videos = sorted(OUT.glob("sheru-reel-*.mp4"))
    if len(videos) != 1:
        raise SystemExit(f"Expected exactly one MP4, found {len(videos)}")
    video = videos[0]
    for required in (OUT/"poster.png", OUT/"caption.txt", OUT/"narration.wav"):
        if not required.exists() or required.stat().st_size == 0:
            raise SystemExit(f"Missing or empty output: {required.name}")
    raw = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_streams", "-show_format",
        "-of", "json", str(video)
    ], text=True)
    data = json.loads(raw)
    streams = data.get("streams", [])
    v = next((s for s in streams if s.get("codec_type") == "video"), None)
    a = next((s for s in streams if s.get("codec_type") == "audio"), None)
    if not v or not a:
        raise SystemExit("MP4 must contain both video and audio.")
    if (v.get("width"), v.get("height")) != (1080, 1920):
        raise SystemExit(f"Wrong dimensions: {v.get('width')}x{v.get('height')}")
    duration = float(data.get("format", {}).get("duration", 0))
    if not 5 <= duration <= 90:
        raise SystemExit(f"Duration outside 5–90 seconds: {duration:.1f}s")
    if video.stat().st_size < 50_000:
        raise SystemExit("MP4 file is unexpectedly small.")
    print(f"VALID: {video.name}, 1080x1920, {duration:.1f}s, audio present.")

if __name__ == "__main__":
    main()
