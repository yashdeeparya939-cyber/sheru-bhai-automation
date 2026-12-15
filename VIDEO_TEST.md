# Video test and free hosting

The workflow creates a simple vertical 9:16 MP4 using a still character image, a Hinglish story, and local Hindi text-to-speech (eSpeak NG). It is a proof of concept, not photorealistic AI video generation.

## Configure the character image

In repository Settings → Secrets and variables → Actions → Variables, add:
- Name: SHERU_IMAGE_URL
- Value: your approved Sheru Bhai character image URL

Do not put access tokens or passwords in variables or source files. Use GitHub Secrets for private credentials.

## Free video hosting: Cloudinary

Cloudinary currently advertises a $0 Free plan with no credit card required and 25 monthly credits. Credits are shared across storage, bandwidth, and transformations, so this is a limited trial-sized production allowance—not unlimited hosting. Check the current plan and usage in Cloudinary before enabling uploads. Do not add a payment method, upgrade, or enable paid usage.

An eligible adult account holder should create/manage the Cloudinary account and add these GitHub Actions repository secrets:
- `CLOUDINARY_CLOUD_NAME`
- `CLOUDINARY_API_KEY`
- `CLOUDINARY_API_SECRET`

Open repository Settings → Secrets and variables → Actions → New repository secret for each value. Never paste credentials into chat, issues, commits, or source files.

When all three secrets exist, the workflow uploads the validated MP4 and checks that the returned HTTPS media URL is publicly reachable. If secrets are missing, upload safely skips and the GitHub Actions artifact is still created.

## Run and inspect

Open Actions → Sheru Bhai Video Test → Run workflow. The MP4, poster and caption are uploaded as a workflow artifact. If Cloudinary is configured, inspect the job log for the public URL check result.

## Important limits

- Cloudinary Free has usage limits and may not support unlimited daily viewing. Monitor its usage dashboard; stop uploads if the free allowance is exhausted.
- The public URL check does not prove Instagram publishing permissions or a successful Instagram upload.
- No Instagram publishing is included or enabled. Keep it disabled until public media hosting and Meta permissions are separately verified.
- The scheduled workflow runs at 9 PM IST, but that does not mean it automatically publishes to Instagram.
