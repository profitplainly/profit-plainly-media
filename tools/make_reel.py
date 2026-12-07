"""Turn a rendered 5-slide carousel folder into a 1080x1920 Instagram Reel (MP4).
Usage: python3 tools/make_reel.py posts/FOLDER/SLUG [out.mp4]
Each slide is placed on the brand background inside the Reels safe zone and
cross-faded; a silent audio track is included so Instagram accepts it."""
import os, subprocess, sys, tempfile
from PIL import Image

BG = (18, 61, 48)
W, H = 1080, 1920
DUR = [2.6, 3.4, 3.4, 3.6, 3.0]   # seconds per slide (cover shorter, CTA last)
FADE = 0.4

src = sys.argv[1].rstrip("/")
out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(src, "reel.mp4")
tmp = tempfile.mkdtemp()
frames = []
for i in range(1, 6):
    slide = Image.open(f"{src}/ig-0{i}.png").convert("RGB")
    if i == 1:  # hide the carousel-only "Swipe ->" prompt on the cover
        from PIL import ImageDraw
        ImageDraw.Draw(slide).rectangle([60, 1350 - 190, 520, 1350 - 115], fill=slide.getpixel((20, 1350 - 150)))
    slide = slide.resize((1000, 1250), Image.LANCZOS)
    canvas = Image.new("RGB", (W, H), BG)
    canvas.paste(slide, (40, 250))           # 250px top, 420px bottom (IG UI zone)
    p = f"{tmp}/f{i}.png"; canvas.save(p); frames.append(p)

cmd = ["ffmpeg", "-y", "-loglevel", "error"]
for p, d in zip(frames, DUR):
    cmd += ["-loop", "1", "-t", str(d), "-framerate", "30", "-i", p]
total = sum(DUR) - FADE * (len(DUR) - 1)
cmd += ["-f", "lavfi", "-t", f"{total:.2f}", "-i", "anullsrc=r=44100:cl=stereo"]
fc, prev, off = [], "0:v", 0.0
for i in range(1, 5):
    off += DUR[i - 1] - FADE
    lab = f"v{i}"
    fc.append(f"[{prev}][{i}:v]xfade=transition=fade:duration={FADE}:offset={off:.2f}[{lab}]")
    prev = lab
fc.append(f"[{prev}]format=yuv420p[vout]")
cmd += ["-filter_complex", ";".join(fc), "-map", "[vout]", "-map", "5:a",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-r", "30",
        "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", out]
subprocess.run(cmd, check=True)
print(out, f"{total:.1f}s")
