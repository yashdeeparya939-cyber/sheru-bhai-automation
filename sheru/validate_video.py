"""Validate the rendered vertical Reel and its source assets."""
from __future__ import annotations
import json, subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/"output"
def main():
    videos=list(OUT.glob("sheru-reel-*.mp4"))
    if len(videos)!=1: raise SystemExit(f"Expected exactly one MP4, found {len(videos)}")
    video=videos[0]
    voice_ok=any(p.exists() and p.stat().st_size>0 for p in (OUT/"narration.wav",OUT/"narration-bunty.mp3"))
    if not voice_ok: raise SystemExit("Missing narration audio (WAV or Bunty MP3).")
    for p in [OUT/"poster.png",OUT/"caption.txt",*(OUT/f"scene-{i}.png" for i in range(1,5))]:
        if not p.exists() or p.stat().st_size==0: raise SystemExit(f"Missing/empty output: {p.name}")
    raw=subprocess.check_output(["ffprobe","-v","error","-show_streams","-show_format","-of","json",str(video)],text=True)
    data=json.loads(raw); streams=data.get("streams",[])
    v=next((s for s in streams if s.get("codec_type")=="video"),None)
    a=next((s for s in streams if s.get("codec_type")=="audio"),None)
    if not v or not a: raise SystemExit("MP4 must contain video and audio.")
    if (v.get("width"),v.get("height"))!=(1080,1920): raise SystemExit("Wrong video dimensions.")
    duration=float(data.get("format",{}).get("duration",0))
    if not 5<=duration<=90: raise SystemExit(f"Duration outside 5–90 seconds: {duration:.1f}s")
    if video.stat().st_size<50000: raise SystemExit("MP4 file is unexpectedly small.")
    print(f"VALID: {video.name}, 1080x1920, {duration:.1f}s, audio and four scenes present.")
if __name__=="__main__": main()
