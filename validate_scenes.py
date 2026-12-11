import json, os, sys

cfg = json.load(open("scenes.json"))
ALLOWED_MOVES = {"push_in", "pull_out", "orbit", "pan", "shake", "static"}
ALLOWED_SIZES = {"wide", "medium", "close"}
errs, warns = [], []
total = 0.0

for s in cfg["scenes"]:
    d = s.get("duration", 0)
    total += d
    if not 0.7 <= d <= 6:
        errs.append(f"scene {s.get('id')}: duration {d} not in 0.7-6")
    if s.get("camera_move") not in ALLOWED_MOVES:
        errs.append(f"scene {s.get('id')}: bad camera_move")
    if s.get("shot_size") not in ALLOWED_SIZES:
        errs.append(f"scene {s.get('id')}: bad shot_size")

if not 22 <= total <= 45:
    errs.append(f"total {total:.1f}s not in 22-45")

n = len(cfg["scenes"])
static = sum(1 for s in cfg["scenes"] if s.get("camera_move") == "static")
if n and static / n > 0.5:
    errs.append("more than 50 percent static shots")
push = sum(1 for s in cfg["scenes"] if s.get("camera_move") == "push_in")
if n and push / n < 0.3:
    warns.append("push_in under 30 percent, profile is ~45")
medium = sum(1 for s in cfg["scenes"] if s.get("shot_size") == "medium")
if n and medium / n < 0.4:
    warns.append("medium shots under 40 percent, profile is ~54")

if os.path.exists("STYLE_PROFILE.json"):
    prof = json.load(open("STYLE_PROFILE.json"))
    mine = total / n if n else 0
    ref = prof.get("avg_shot_sec", mine)
    if abs(mine - ref) > 1.5:
        warns.append(f"avg shot {mine:.2f}s vs profile {ref}s")

for w in warns:
    print("WARN:", w)
if errs:
    for e in errs:
        print("ERROR:", e)
    sys.exit(1)
print(f"OK: {n} scenes, {total:.1f}s")
