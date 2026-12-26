# Automation workflow

## Current automated path
GitHub Actions `workflow_dispatch` → checkout code → install FFmpeg/fonts → install Python packages → call the text-to-video provider per scene → normalize clips → concatenate → generate Bengali TTS → burn subtitles → upload MP4 artifact.

## Why it is not fully hands-off yet
The current version uses a supplied storyboard JSON file. It does not automatically research a topic, write a verified Bengali script, create a scene plan, or publish to Facebook. These require separate LLM/search and publishing integrations, plus human review.

## Recommended next modules
1. `research_agent`: web research and claim/source sheet.
2. `script_agent`: Bengali script and scene JSON generation.
3. `asset_agent`: generate consistent characters/visual references.
4. `video_provider`: selectable text-to-video backends.
5. `render_worker`: FFmpeg render and quality checks.
6. `approval_gate`: human review before publication.
7. `publisher`: optional official publishing integration after credentials and permissions are configured.

## Cost guardrails
- Always run `dry_run=true` before enabling provider calls.
- Set a per-run maximum scene count and maximum duration.
- Do not automatically retry failed paid generations without a retry cap.
- Keep API tokens in GitHub Secrets.
- Check the provider's current pricing and account balance before every production batch.
