"""Upload the validated Reel to Cloudinary and persist its public URL."""
from __future__ import annotations
import os
from datetime import date
from pathlib import Path
from urllib.request import Request, urlopen

def main():
    required=("CLOUDINARY_CLOUD_NAME","CLOUDINARY_API_KEY","CLOUDINARY_API_SECRET")
    missing=[key for key in required if not os.getenv(key)]
    if missing:
        print("Cloudinary upload skipped; missing GitHub Actions secrets: "+", ".join(missing))
        return
    try:
        import cloudinary
        import cloudinary.uploader
    except ImportError as exc:
        raise SystemExit("Install the cloudinary package before uploading.") from exc
    videos=sorted(Path("output").glob("sheru-reel-*.mp4"))
    if len(videos)!=1: raise SystemExit(f"Expected exactly one validated MP4, found {len(videos)}")
    cloudinary.config(cloud_name=os.environ["CLOUDINARY_CLOUD_NAME"],api_key=os.environ["CLOUDINARY_API_KEY"],api_secret=os.environ["CLOUDINARY_API_SECRET"],secure=True)
    result=cloudinary.uploader.upload_large(str(videos[0]),resource_type="video",folder="sheru-bhai/reels",public_id=f"sheru-reel-{date.today().isoformat()}",overwrite=True,unique_filename=False,chunk_size=20*1024*1024)
    url=result.get("secure_url")
    if not url or not url.startswith("https://"): raise SystemExit("Cloudinary did not return a secure public video URL.")
    req=Request(url,method="HEAD",headers={"User-Agent":"SheruBhai-Reel-Validator/1.0"})
    with urlopen(req,timeout=30) as response:
        if not 200<=response.status<300: raise SystemExit(f"Public video URL check failed: HTTP {response.status}")
        kind=response.headers.get("Content-Type","").lower()
        if "video/" not in kind and "application/octet-stream" not in kind: raise SystemExit(f"Unexpected media type: {kind}")
    Path("output/cloudinary_url.txt").write_text(url,encoding="utf-8")
    github_output=os.getenv("GITHUB_OUTPUT")
    if github_output:
        with open(github_output,"a",encoding="utf-8") as handle: handle.write(f"video_url={url}\n")
    print("Cloudinary upload and public URL check succeeded.")
if __name__=="__main__": main()
