"""Publish a Cloudinary-hosted video as an Instagram Reel via Meta Graph API.

Uses the Facebook Login route: a Professional Instagram account linked to a Facebook
Page, with a Page access token authorized for Instagram publishing.
"""
from __future__ import annotations
import json, os, sys, time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

API_VERSION=os.getenv("META_GRAPH_API_VERSION","v25.0")
BASE=f"https://graph.facebook.com/{API_VERSION}"

def call(method,path,params,token):
    data=urlencode({**params,"access_token":token}).encode()
    req=Request(BASE+path,data=data if method=="POST" else None,
                headers={"User-Agent":"SheruBhai-Reel-Publisher/1.0"},
                method=method)
    if method=="GET":
        from urllib.parse import urlencode as enc
        req=Request(BASE+path+"?"+enc({**params,"access_token":token}),headers={"User-Agent":"SheruBhai-Reel-Publisher/1.0"})
    try:
        with urlopen(req,timeout=45) as response:
            payload=json.loads(response.read().decode("utf-8"))
    except HTTPError as exc:
        # Never print request URLs or tokens.
        try: detail=json.loads(exc.read().decode("utf-8")).get("error",{})
        except Exception: detail={}
        message=detail.get("message","Meta API request failed")
        code=detail.get("code")
        raise SystemExit(f"Meta API error (HTTP {exc.code}, code {code}): {message}") from None
    except URLError as exc:
        raise SystemExit(f"Could not reach Meta Graph API: {exc.reason}") from None
    if isinstance(payload,dict) and payload.get("error"):
        err=payload["error"]
        raise SystemExit(f"Meta API error (code {err.get('code')}): {err.get('message','unknown error')}")
    return payload

def main():
    ig_id=os.getenv("META_IG_USER_ID","").strip()
    token=os.getenv("META_PAGE_ACCESS_TOKEN","").strip()
    if not ig_id or not token:
        raise SystemExit("Instagram publishing is enabled but META_IG_USER_ID or META_PAGE_ACCESS_TOKEN is missing.")
    url=os.getenv("CLOUDINARY_VIDEO_URL","").strip()
    if not url:
        p=Path("output/cloudinary_url.txt")
        if p.exists(): url=p.read_text(encoding="utf-8").strip()
    if not url.startswith("https://"): raise SystemExit("Missing verified public Cloudinary video URL.")
    caption=Path("output/caption.txt").read_text(encoding="utf-8").strip()
    container=call("POST",f"/{ig_id}/media",{
        "media_type":"REELS","video_url":url,"caption":caption,"share_to_feed":"true"
    },token)
    creation_id=container.get("id")
    if not creation_id: raise SystemExit("Meta did not return a Reel container ID.")
    print("Instagram Reel container created; waiting for Meta processing.")
    status="IN_PROGRESS"
    for attempt in range(20):
        state=call("GET",f"/{creation_id}",{"fields":"status_code,status"},token)
        status=state.get("status_code","")
        print(f"Meta processing status: {status or 'unknown'}")
        if status=="FINISHED": break
        if status in ("ERROR","EXPIRED","PUBLISHED"):
            raise SystemExit(f"Reel container cannot be published; status={status}.")
        time.sleep(15)
    if status!="FINISHED": raise SystemExit("Meta did not finish processing within five minutes; not publishing.")
    published=call("POST",f"/{ig_id}/media_publish",{"creation_id":creation_id},token)
    media_id=published.get("id")
    if not media_id: raise SystemExit("Meta response did not include the published media ID.")
    Path("output/instagram_media_id.txt").write_text(media_id,encoding="utf-8")
    print(f"Instagram Reel published successfully. Media ID: {media_id}")

if __name__=="__main__": main()
