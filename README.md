# Fact AI Video Engine V2 — Cloud Full-Video Edition

A starter project for generating short Bengali educational videos from a topic/scene plan, using a text-to-video API for each scene and FFmpeg for assembly.

## Reality check about a $0 budget
This project can render in GitHub Actions using a **public repository** and the standard GitHub-hosted runner allowance described by GitHub. However, **full AI text-to-video generation is not guaranteed to be free**. The Hugging Face text-to-video API requires Inference Providers credits (or purchased credits); a free Hugging Face account/token alone does not mean free video generation. The engine therefore:
- runs the cloud render workflow without a paid cloud GPU;
- uses Hugging Face Inference Providers when `HF_TOKEN` is configured and has usable credits;
- stops with a clear error if video-generation credits are unavailable;
- does not silently replace generated video with fake AI footage.

For a strictly $0 test, use `--dry-run` to validate the project and render a labelled motion-graphic preview. That preview is **not** AI-generated video. To get real generated motion, an eligible video-generation provider must be funded or grant free credits.

## Quick start (local)
Requirements: Python 3.11+, FFmpeg installed and available as `ffmpeg`, and (for real AI video) a Hugging Face token with Inference Providers permission and available credits.

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env
# Edit .env and set HF_TOKEN. Never commit this file.
python main.py --topic "বাংলাদেশের আকাশ প্রতিরক্ষা কীভাবে কাজ করে?" --scenes examples/sample_scenes.json
```

For a no-credit workflow test:
```bash
python main.py --topic "বাংলাদেশের আকাশ প্রতিরক্ষা" --scenes examples/sample_scenes.json --dry-run
```

## Cloud setup (GitHub Actions)
1. Create a **public** repository on GitHub and upload this project.
2. Open **Settings → Secrets and variables → Actions → New repository secret**.
3. Add `HF_TOKEN` (fine-grained token with “Make calls to Inference Providers” permission). Do not put the token in source code.
4. Open **Actions → Build Bengali Reel → Run workflow**.
5. Enter a topic and select `dry_run=true` first. This tests rendering without spending provider credits.
6. For actual AI video, run with `dry_run=false`. This can consume provider credits and may fail if the account has no balance/eligible credits.
7. Download `fact-reel-output` from the completed workflow's Artifacts section.

GitHub Actions standard hosted runner usage is free for public repositories under GitHub's policy. Private repositories have included limits and may incur charges if exceeded. Check current billing terms before changing repository visibility.

## Inputs and outputs
- `examples/sample_scenes.json`: example storyboard with 3 scene prompts.
- `output/`: local output directory (created automatically).
- `main.py`: command-line entry point.
- `engine/video_provider.py`: Hugging Face text-to-video integration.
- `engine/renderer.py`: FFmpeg clip assembly and subtitle burn-in.
- `engine/dry_run.py`: labelled motion-graphic test render.

## Current scope / limitations
- This V2 accepts a prepared scene plan. It does not autonomously research and write a verified script from a topic yet; that is the next module and needs an LLM/search integration.
- One generated clip per scene. Model/provider limits, clip length and output dimensions vary.
- The example model is `Wan-AI/Wan2.2-TI2V-5B`; provider availability and terms can change.
- Bengali narration uses gTTS in the starter implementation. It requires internet access and is not a guaranteed service-level API. Replace with a licensed TTS provider for production reliability.
- Generated visuals are illustrative, not documentary evidence. Verify factual claims and label illustrative scenes appropriately.
- Always review the final video before publishing.

## Security
- Never commit `.env`, API tokens, personal credentials or private content.
- Use a restricted Hugging Face token.
- Review model license and commercial-use rights before monetizing.
