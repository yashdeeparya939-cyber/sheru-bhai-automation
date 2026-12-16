# Sheru Bhai Automation

Free-first daily Hinglish Reel workflow. Scheduled for 9:00 PM India time.

## Pipeline
1. Select a story and render a vertical Reel.
2. Validate the MP4.
3. Upload the MP4 to Cloudinary and verify its public HTTPS URL.
4. If the repository variable `INSTAGRAM_AUTO_PUBLISH` is exactly `true`, publish it as an Instagram Reel through Meta Graph API.
5. Save the MP4, caption and previews as a GitHub Actions artifact.

## Required GitHub configuration

Open **Repository → Settings → Secrets and variables → Actions**.

### Repository secrets — Cloudinary
Add these three Actions secrets:
- `CLOUDINARY_CLOUD_NAME`
- `CLOUDINARY_API_KEY`
- `CLOUDINARY_API_SECRET`

Find their values in the Cloudinary Console dashboard / API keys page. Never commit them or paste them into chat. If a key or secret was previously shared in a message, rotate it first and store only the replacement in GitHub Secrets.

### Repository secrets — Meta / Instagram
This workflow uses the Facebook Login route for the Instagram Graph API. The Instagram account must be a **Professional (Creator or Business)** account linked to a Facebook Page. The Meta app must have the permissions required for publishing, including `instagram_basic`, `instagram_content_publish`, `pages_show_list` and `pages_read_engagement`, with the Page access token authorized for the linked account.

Add:
- `META_IG_USER_ID` — Instagram Professional Account ID (not the @username).
- `META_PAGE_ACCESS_TOKEN` — Page access token for the linked Facebook Page, with the publishing permissions above.

Use Meta's official developer tools to create the app, connect the Page/account, grant permissions and obtain the token. Tokens can expire or be revoked; rotate/update the GitHub secret when needed. Do not paste the token into chat or commit it.

### Enable automatic publishing only when ready
Add a **repository variable** (not a secret):
- Name: `INSTAGRAM_AUTO_PUBLISH`
- Value: `true`

Until this variable is set to exactly `true`, the workflow renders and uploads but does not publish to Instagram. Setting it to true enables publishing on the daily 9 PM IST schedule. Pushes never publish. A manual workflow run publishes only if you explicitly set its `publish_to_instagram` input to true. Set the repository variable to `false` or delete it to pause all publishing.

## Test safely
1. Add Cloudinary secrets first and leave `INSTAGRAM_AUTO_PUBLISH` unset.
2. Run **Actions → Sheru Bhai Video Test → Run workflow**.
3. Confirm the Cloudinary step succeeds and the artifact contains the Reel.
4. Configure Meta credentials and verify the connected account/permissions.
5. Only then set `INSTAGRAM_AUTO_PUBLISH=true`. The next eligible workflow run will publish.

## Troubleshooting
- Cloudinary step says missing secrets: check exact secret names and repository Actions access.
- Meta error: check account is Professional, linked to the correct Page, token is a Page token, permissions are granted, and token has not expired.
- Publishing is disabled unless the repository variable is exactly `true`.

## Cost and safety
- Local rendering uses free tools; Cloudinary usage is subject to its current plan and limits.
- Do not add paid voice/video generation without explicit approval.
- Never commit credentials. A successful render/upload does not guarantee Instagram publication.
