# Sheru Bhai Automation — Project Status

## Implemented
- [x] Daily Hinglish story selection and 9:00 PM IST schedule.
- [x] Four-beat vertical Reel with animated zoom/pan scenes and on-screen story text.
- [x] Original locally generated cinematic BGM mixed under narration.
- [x] Optional Bunty narration file input; local Hindi TTS fallback if none is supplied.
- [x] MP4 and scene asset validation.
- [x] Cloudinary uploader verifies the public HTTPS video URL and writes it to output/cloudinary_url.txt.
- [x] Meta Graph API Reels publisher creates a Reel container, polls processing status, then publishes only after Meta reports FINISHED.
- [x] Instagram publishing step is gated by repository variable INSTAGRAM_AUTO_PUBLISH=true; default is disabled.
- [x] Setup instructions and exact GitHub secret/variable names documented in README.md.

## User configuration still required
- [ ] Add CLOUDINARY_CLOUD_NAME, CLOUDINARY_API_KEY and CLOUDINARY_API_SECRET as GitHub Actions repository secrets.
- [ ] Add META_IG_USER_ID and META_PAGE_ACCESS_TOKEN as GitHub Actions repository secrets.
- [ ] Confirm Instagram is a Professional account linked to a Facebook Page and Meta token has publishing permissions.
- [ ] Run a test with Instagram auto-publishing disabled; confirm Cloudinary upload works.
- [ ] Set repository variable INSTAGRAM_AUTO_PUBLISH=true only after the test and account setup are confirmed.

## Important
- This GitHub integration cannot create or read repository secrets; the account owner must add them in Settings.
- Publishing uses the Facebook Login route of Meta Graph API (v27.0) and requires a valid Page access token.
- Cloudinary credentials previously shared outside GitHub should be rotated before saving replacements.
- Bunty voice generation is not connected; the renderer can use a supplied input/narration.mp3, otherwise it uses local Hindi TTS.
- Do not spend paid voice/video credits without explicit approval.
