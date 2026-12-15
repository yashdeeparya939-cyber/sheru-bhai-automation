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
