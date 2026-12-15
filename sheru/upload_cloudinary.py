"""Upload one validated Sheru Bhai Reel to Cloudinary's free-tier media CDN.

Required GitHub Actions secrets:
  CLOUDINARY_CLOUD_NAME, CLOUDINARY_API_KEY, CLOUDINARY_API_SECRET
No credentials are read from files or printed.
"""
from __future__ import annotations

import os
import sys
from datetime import date
from pathlib import Path
from urllib.request import Request, urlopen


def main() -> None:
    required = ("CLOUDINARY_CLOUD_NAME", "CLOUDINARY_API_KEY", "CLOUDINARY_API_SECRET")
    missing = [name for name in required if not os.getenv(name)]
    if missing:
        print("Cloudinary upload skipped; missing GitHub Actions secrets: " + ", ".join(missing))
        return

    try:
        import cloudinary
        import cloudinary.uploader
    except ImportError as exc:
        raise SystemExit("Install the cloudinary package before uploading.") from exc

    videos = sorted(Path("output").glob("sheru-reel-*.mp4"))
    if len(videos) != 1:
        raise SystemExit(f"Expected exactly one validated MP4, found {len(videos)}")

    cloudinary.config(
        cloud_name=os.environ["CLOUDINARY_CLOUD_NAME"],
        api_key=os.environ["CLOUDINARY_API_KEY"],
        api_secret=os.environ["CLOUDINARY_API_SECRET"],
        secure=True,
    )

    result = cloudinary.uploader.upload_large(
        str(videos[0]),
        resource_type="video",
        folder="sheru-bhai/reels",
        public_id=f"sheru-reel-{date.today().isoformat()}",
        overwrite=True,
        unique_filename=False,
        chunk_size=20 * 1024 * 1024,
    )
    url = result.get("secure_url")
    if not url or not url.startswith("https://"):
        raise SystemExit("Cloudinary did not return a secure public video URL.")

    # Confirm that the returned asset is reachable without authentication.
    request = Request(url, method="HEAD", headers={"User-Agent": "SheruBhai-Reel-Validator/1.0"})
    with urlopen(request, timeout=30) as response:
        if response.status < 200 or response.status >= 300:
            raise SystemExit(f"Public video URL check failed with HTTP {response.status}.")
        content_type = response.headers.get("Content-Type", "").lower()
        if "video/" not in content_type and "application/octet-stream" not in content_type:
            raise SystemExit(f"Unexpected public media content type: {content_type or 'missing'}")

    print("Cloudinary upload and public URL check succeeded.")
    print(f"Public video URL: {url}")


if __name__ == "__main__":
    main()
