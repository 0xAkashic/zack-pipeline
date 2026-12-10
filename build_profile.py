import json
from collections import Counter

cuts = json.load(open("cut_stats.json"))
shots = json.load(open("shot_analysis.json"))

avg = [v["avg_shot_sec"] for v in cuts.values()]
first3 = [v["cuts_first_3s"] for v in cuts.values()]

def dist(key):
    c = Counter(s.get(key, "unknown") for s in shots)
    n = sum(c.values()) or 1
    return {k: round(v / n, 2) for k, v in c.most_common()}

profile = {
    "videos_analyzed": len(cuts),
    "avg_shot_sec": round(sum(avg) / len(avg), 2),
    "avg_shot_sec_range": [min(avg), max(avg)],
    "avg_cuts_first_3s": round(sum(first3) / len(first3), 1),
    "shot_size": dist("shot_size"),
    "angle": dist("angle"),
    "camera_move": dist("camera_move"),
    "scale_contrast": dist("scale_contrast"),
    "lighting_examples": list({s.get("lighting", "") for s in shots})[:10],
    "palette_examples": [s.get("palette") for s in shots[:10]],
}
json.dump(profile, open("STYLE_PROFILE.json", "w"), indent=2)
print(json.dumps(profile, indent=2))
