import os
from pathlib import Path
from huggingface_hub import InferenceClient

def generate_scene_video(scene, index, output_dir: Path) -> Path:
    token = os.environ["HF_TOKEN"]
    model = os.getenv("HF_MODEL", "Wan-AI/Wan2.2-TI2V-5B")
    provider = os.getenv("HF_PROVIDER", "auto")
    prompt = scene["video_prompt"]
    client = InferenceClient(provider=provider, api_key=token, timeout=900)
    try:
        video_bytes = client.text_to_video(prompt, model=model)
    except Exception as exc:
        raise RuntimeError(
            f"Text-to-video generation failed for scene {index}. "
            "Check provider/model availability, token permission, model license and Inference Providers credits. "
            f"Provider error: {exc}"
        ) from exc
    path = output_dir / f"scene_{index:02d}.mp4"
    path.write_bytes(video_bytes)
    if path.stat().st_size < 1024:
        raise RuntimeError(f"Provider returned an unexpectedly small video for scene {index}.")
    return path
