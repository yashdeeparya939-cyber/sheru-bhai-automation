# Sheru Bhai Automation — Project Status

## Goal
Build a free-first daily workflow for short Hinglish Sheru Bhai Instagram Reels.

## Completed
- [x] GitHub repository connected.
- [x] Story bank and deterministic story selection.
- [x] Basic 9:16 Reel rendering with still character artwork and local Hindi TTS.
- [x] Original cinematic BGM generator added using Python's standard library; no third-party track is copied or downloaded.
- [x] Renderer mixes BGM beneath narration at a lower level and applies an audio limiter.
- [x] Video output validation.
- [x] Scheduled GitHub Actions workflow at 9 PM IST.
- [x] GitHub Actions artifact upload for test videos.
- [x] Cloudinary uploader integration added; credentials and live upload still need adult-managed setup and verification.

## Remaining
- [ ] Run the updated workflow and verify the MP4 contains both narration and original BGM.
- [ ] Replace the current static poster visual with a genuine multi-scene moving-video renderer.
- [ ] Adult account holder configures Cloudinary Free account and repository secrets, without adding a payment method or upgrading.
- [ ] Verify Cloudinary returns a publicly reachable video URL.
- [ ] Separately verify Meta/Instagram API permissions and end-to-end publishing before considering automation.

## Publishing safety
Instagram publishing remains disabled. A rendered video or public media URL is not proof that Instagram publishing works. Never commit access tokens, passwords, or other secrets.

## Cost constraint
Target monthly budget: ₹0. Use free tiers only. Stop if a service asks for payment, an upgrade, or paid usage. Monitor quotas; this project does not promise unlimited AI video, voice, storage, or delivery.
