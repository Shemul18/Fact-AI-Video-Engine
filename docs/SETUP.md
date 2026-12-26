# Setup guide

## A. GitHub cloud rendering
- Create a new public GitHub repository.
- Upload the project files.
- In repository Settings → Secrets and variables → Actions, add `HF_TOKEN`.
- Run Actions → Build Bengali Reel → Run workflow.
- First choose `dry_run=true`.
- For actual AI clips, choose `dry_run=false`; provider credits may be required.

## B. Hugging Face token
- Create/sign in to Hugging Face.
- Create a fine-grained access token.
- Grant the permission to make calls to Inference Providers.
- Add it to GitHub as secret `HF_TOKEN`.
- Never paste it into chat or commit it to the repository.

## C. Local Windows setup
Install Python 3.11+ and FFmpeg, then run:
```powershell
py -m venv .venv
.venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
# Edit .env with a private token if you have provider credits.
python main.py --topic "বাংলাদেশের আকাশ প্রতিরক্ষা" --scenes examples/sample_scenes.json --dry-run
```

## D. Troubleshooting
- `ffmpeg not found`: install FFmpeg and add it to PATH.
- `HF_TOKEN missing`: add the token as a GitHub Actions secret or local `.env`.
- Provider credit/permission error: check token scope, provider availability, model support and account credits.
- Bengali glyphs missing: ensure `fonts-noto-core` is installed on the render runner.
- Incorrect generated visuals: edit the scene prompt and regenerate; do not publish unreviewed clips.
