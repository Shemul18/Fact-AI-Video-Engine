from pathlib import Path
import subprocess, textwrap
from PIL import Image, ImageDraw, ImageFont

def render_dry_run(topic, scenes, output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    clips = []
    font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    try:
        font = ImageFont.truetype(font_path, 42)
    except Exception:
        font = ImageFont.load_default()
    for i, scene in enumerate(scenes, 1):
        img = Image.new("RGB", (720, 1280), (8, 18, 38))
        d = ImageDraw.Draw(img)
        d.rectangle((35, 40, 685, 1240), outline=(35, 125, 150), width=4)
        d.text((65, 110), "FACT AI ENGINE — DRY RUN", fill=(255, 210, 70), font=font)
        d.text((65, 260), f"SCENE {i}", fill=(80, 220, 210), font=font)
        y = 390
        for line in textwrap.wrap(scene.get("title", "Scene"), 24):
            d.text((65, y), line, fill="white", font=font); y += 65
        d.text((65, 780), "PREVIEW ONLY", fill=(255, 110, 90), font=font)
        d.text((65, 850), "Not AI-generated footage", fill=(220, 220, 220), font=font)
        still = output_dir / f"dry_{i:02}.png"
        img.save(still)
        clip = output_dir / f"dry_scene_{i:02}.mp4"
        dur = str(scene.get("duration", 5))
        subprocess.run(["ffmpeg", "-y", "-loop", "1", "-i", str(still), "-t", dur,
                        "-vf", "zoompan=z='min(zoom+0.0008,1.08)':d=1:s=720x1280,format=yuv420p",
                        "-r", "30", "-c:v", "libx264", "-pix_fmt", "yuv420p", str(clip)],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        clips.append(clip)
    return clips
