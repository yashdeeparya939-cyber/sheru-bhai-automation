# Sheru Bhai Automation — Project Status

## Goal
Build a free-first daily Hinglish Sheru Bhai Reel workflow.

## Implemented
- [x] Daily story selection from the local story bank.
- [x] Four distinct story-beat scenes with generated backgrounds and the Sheru character artwork.
- [x] Motion in each scene using FFmpeg's slow zoom/pan effect; 9:16, 1080x1920 output.
- [x] On-screen scene headings and story subtitles.
- [x] Original locally generated cinematic BGM mixed below narration.
- [x] Optional Bunty narration input: place a daily recording at `input/narration.mp3`; renderer uses it when present.
- [x] Free local Hindi eSpeak fallback when no Bunty MP3 is supplied.
- [x] Validation checks the MP4, audio, four scene assets, dimensions and duration.
- [x] GitHub Actions schedule targets 9 PM IST and uploads the MP4, caption and scene previews as an artifact.

## Not yet automated / verified
- [ ] Bunty voice generation is not connected to the scheduled workflow. The selected voice ID is not itself an audio file; paid generation requires explicit approval and credits.
- [ ] Verify latest Actions run and visually inspect the generated MP4 for scene quality, timing and subtitle legibility.
- [ ] Cloudinary upload needs valid repository secrets; previous run skipped it because secrets were empty.
- [ ] Instagram publishing remains disabled; Meta permissions and end-to-end publishing are not configured.

## Cost and safety
- Target cost: ₹0; use free local rendering tools.
- Do not spend voice/video credits or add paid services without explicit approval.
- Never commit API keys, access tokens or passwords.
- A successful GitHub artifact is not a public media URL and does not prove Instagram publishing works.
