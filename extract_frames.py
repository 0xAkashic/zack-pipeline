import json, os, subprocess

MAX = int(os.environ.get("MAX_SHOTS", "25"))
os.makedirs("frames", exist_ok=True)
stats = json.load(open("cut_stats.json"))

for vi, (path, info) in enumerate(stats.items()):
    for si, (s, e) in enumerate(info["shots"][:MAX]):
        for tag, t in (("a", s + 0.1), ("b", max(s + 0.1, e - 0.1))):
            out = f"frames/v{vi}_s{si}_{tag}.jpg"
            subprocess.run(
                ["ffmpeg", "-y", "-loglevel", "error", "-ss", str(t),
                 "-i", path, "-frames:v", "1", "-vf", "scale=480:-2", out],
                check=True)
