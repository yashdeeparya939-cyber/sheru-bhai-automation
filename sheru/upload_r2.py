"""Optional upload of a validated Reel to an adult-managed Cloudflare R2 bucket."""
from __future__ import annotations
import os, sys
from datetime import date
from pathlib import Path

def main() -> None:
    required = ("R2_ACCOUNT_ID", "R2_ACCESS_KEY_ID", "R2_SECRET_ACCESS_KEY",
                "R2_BUCKET", "R2_PUBLIC_BASE_URL")
    missing = [name for name in required if not os.getenv(name)]
    if missing:
        print("R2 upload skipped; missing GitHub Actions secrets/variables: " + ", ".join(missing))
        return

    try:
        import boto3
        from botocore.config import Config
    except ImportError as exc:
        raise SystemExit("boto3 is required for R2 upload. Install requirements.txt first.") from exc

    output = Path("output")
    videos = sorted(output.glob("sheru-reel-*.mp4"))
    if len(videos) != 1:
        raise SystemExit(f"Expected exactly one validated MP4, found {len(videos)}")

    account = os.environ["R2_ACCOUNT_ID"]
    bucket = os.environ["R2_BUCKET"]
    base = os.environ["R2_PUBLIC_BASE_URL"].rstrip("/")
    key = f"reels/sheru-reel-{date.today().isoformat()}.mp4"
    client = boto3.client(
        "s3",
        endpoint_url=f"https://{account}.r2.cloudflarestorage.com",
        aws_access_key_id=os.environ["R2_ACCESS_KEY_ID"],
        aws_secret_access_key=os.environ["R2_SECRET_ACCESS_KEY"],
        region_name="auto",
        config=Config(signature_version="s3v4"),
    )
    client.upload_file(
        str(videos[0]), bucket, key,
        ExtraArgs={"ContentType": "video/mp4", "CacheControl": "public, max-age=3600"},
    )
    print(f"Uploaded validated video. Public media URL: {base}/{key}")

if __name__ == "__main__":
    main()
