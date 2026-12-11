import os, json, glob, re
from google import genai
from google.genai import types

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
MODEL = os.environ.get("MODEL", "gemini-3.5-flash-lite")

PROMPT = """These are the first and last frame of one shot from a 3D animated short.
Return JSON only, no other text:
{"shot_size": "wide|medium|close",
 "angle": "low|eye|high|top",
 "camera_move": "push_in|pull_out|orbit|pan|static|shake",
 "subject": "short description",
 "lighting": "short description",
 "palette": ["#hex", "#hex", "#hex"],
 "scale_contrast": "yes|no"}"""

def img(p):
    return types.Part.from_bytes(
        data=open(p, "rb").read(), mime_type="image/jpeg")

out = []
for a in sorted(glob.glob("frames/*_a.jpg")):
    b = a.replace("_a.jpg", "_b.jpg")
    if not os.path.exists(b):
        continue
    try:
        r = client.models.generate_content(
            model=MODEL, contents=[img(a), img(b), PROMPT])
        txt = re.sub(r"```json|```", "", r.text).strip()
        d = json.loads(txt)
        d["id"] = os.path.basename(a)[:-6]
        out.append(d)
    except Exception as ex:
        print("skip", a, ex)

json.dump(out, open("shot_analysis.json", "w"), indent=2)
print("analyzed shots:", len(out))
