import os, subprocess, tempfile
from pathlib import Path
from gtts import gTTS

def run(cmd):
    subprocess.run(cmd, check=True)

def render_video(topic, scenes, clips, output_dir: Path):
    output_dir = Path(output_dir)
    normalized = []
    for i, clip in enumerate(clips, 1):
        target = output_dir / f"normalized_{i:02d}.mp4"
        # Normalize dimensions/fps; pad/crop to vertical 9:16.
        run(["ffmpeg", "-y", "-i", str(clip), "-vf",
             "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1",
             "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "24",
             "-pix_fmt", "yuv420p", str(target)])
        normalized.append(target)

    concat_file = output_dir / "concat.txt"
    concat_file.write_text("".join(f"file '{p.resolve().as_posix()}'\n" for p in normalized), encoding="utf-8")
    joined = output_dir / "joined.mp4"
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_file), "-c", "copy", str(joined)])

    narration = " ".join(s.get("narration", "") for s in scenes).strip()
    audio = output_dir / "narration.mp3"
    if narration:
        lang = os.getenv("TTS_LANG", "bn")
        gTTS(text=narration, lang=lang, slow=False).save(str(audio))
        # Mix narration over low-level background-free track; loop video if voiceover runs longer.
        final = output_dir / "fact_reel.mp4"
        run(["ffmpeg", "-y", "-stream_loop", "-1", "-i", str(joined), "-i", str(audio),
             "-vf", "subtitles=" + str(write_srt(scenes, output_dir)).replace("\\", "/").replace(":", r"\\:"),
             "-map", "0:v:0", "-map", "1:a:0", "-shortest", "-c:v", "libx264",
             "-preset", "veryfast", "-crf", "23", "-c:a", "aac", "-b:a", "160k",
             "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(final)])
    else:
        final = output_dir / "fact_reel.mp4"
        run(["ffmpeg", "-y", "-i", str(joined), "-c", "copy", str(final)])
    return final

def write_srt(scenes, output_dir):
    # Estimate subtitle timing by scene duration; narration is a single continuous voice track.
    def stamp(sec):
        h = int(sec // 3600); m = int((sec % 3600) // 60); s = int(sec % 60); ms = int((sec-int(sec))*1000)
        return f"{h:02}:{m:02}:{s:02},{ms:03}"
    rows, cursor = [], 0.0
    for scene in scenes:
        dur = float(scene.get("duration", 5))
        text = scene.get("subtitle") or scene.get("narration", "")
        rows += [str(len(rows)//3+1), f"{stamp(cursor)} --> {stamp(cursor+dur)}", text, ""]
        cursor += dur
    path = output_dir / "captions.srt"
    path.write_text("\n".join(rows), encoding="utf-8")
    return path
