import argparse, json, os, sys
from pathlib import Path
from dotenv import load_dotenv
from engine.video_provider import generate_scene_video
from engine.renderer import render_video
from engine.dry_run import render_dry_run

def main():
    load_dotenv()
    p = argparse.ArgumentParser(description="Fact AI Video Engine V2")
    p.add_argument("--topic", required=True)
    p.add_argument("--scenes", default="examples/sample_scenes.json")
    p.add_argument("--dry-run", action="store_true", help="Render labelled motion-graphic preview without AI video API")
    args = p.parse_args()
    data = json.loads(Path(args.scenes).read_text(encoding="utf-8"))
    scenes = data.get("scenes", [])
    if not scenes:
        raise SystemExit("Scene plan is empty.")
    out = Path(os.getenv("OUTPUT_DIR", "output"))
    out.mkdir(parents=True, exist_ok=True)
    if args.dry_run:
        clips = render_dry_run(args.topic, scenes, out)
    else:
        if not os.getenv("HF_TOKEN"):
            raise SystemExit("HF_TOKEN is missing. Add a Hugging Face token with Inference Providers permission. Video inference may require paid credits.")
        clips = []
        for i, scene in enumerate(scenes, 1):
            print(f"[{i}/{len(scenes)}] Generating scene: {scene.get('title', f'Scene {i}')}")
            clips.append(generate_scene_video(scene, i, out))
    final_path = render_video(args.topic, scenes, clips, out)
    print(f"Finished: {final_path}")

if __name__ == "__main__":
    main()
