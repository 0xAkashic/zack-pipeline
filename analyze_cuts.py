import json, glob
from scenedetect import detect, ContentDetector

results = {}
for path in sorted(glob.glob("videos/*.mp4")):
    scenes = detect(path, ContentDetector(threshold=27))
    shots = [[round(s.get_seconds(), 2), round(e.get_seconds(), 2)]
             for s, e in scenes]
    if not shots:
        continue
    durs = [e - s for s, e in shots]
    total = sum(durs)
    results[path] = {
        "total_sec": round(total, 1),
        "cuts": len(shots),
        "avg_shot_sec": round(total / len(shots), 2),
        "cuts_first_3s": sum(1 for s, _ in shots if s < 3),
        "shots": shots,
    }

json.dump(results, open("cut_stats.json", "w"), indent=2)
for k, v in results.items():
    print(k, "cuts:", v["cuts"], "avg:", v["avg_shot_sec"])
