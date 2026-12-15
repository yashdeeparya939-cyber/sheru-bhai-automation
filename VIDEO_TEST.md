# Video test stage

This workflow creates a simple vertical 9:16 MP4 using a still character image, a Hinglish story, and local Hindi text-to-speech (eSpeak NG). It is a proof of concept, not photorealistic AI video generation.

## Configure the image
In repository Settings → Secrets and variables → Actions → Variables, add:
- Name: SHERU_IMAGE_URL
- Value: your approved Sheru Bhai character image URL

Do not put access tokens or passwords in variables or source files. Use GitHub Secrets for private credentials.

## Run
Open Actions → Sheru Bhai Video Test → Run workflow. The MP4, poster and caption are uploaded as a workflow artifact.

No Instagram publishing is included or enabled.


## Optional video hosting (adult-managed account)

The renderer can upload a validated MP4 to Cloudflare R2 after validation. This remains disabled until an adult account owner configures the storage account and GitHub Actions secrets. Do not create an account or share credentials to get around age requirements.

A parent/guardian or other authorized adult should:
1. Review the current Cloudflare terms and R2 pricing/limits.
2. Configure an R2 bucket and a public media domain suitable for Meta's media fetch requirements.
3. Create a narrowly scoped R2 access key for that bucket.
4. Add these values under GitHub repository Settings → Secrets and variables → Actions → Secrets:
   - `R2_ACCOUNT_ID`
   - `R2_ACCESS_KEY_ID`
   - `R2_SECRET_ACCESS_KEY`
   - `R2_BUCKET`
   - `R2_PUBLIC_BASE_URL` (base URL only, without a trailing slash)
5. Re-run the **Sheru Bhai Video Test** workflow.

If any value is absent, the upload step safely skips. The GitHub Actions artifact is still created. Never put credentials in source files, commits, issues, or chat messages.

R2 upload does not publish to Instagram. Instagram publishing remains a separate disabled stage and must not be enabled until the media URL, account permissions, and end-to-end behavior have been verified.
