import os, json, glob, base64, re
import anthropic

client = anthropic.Anthropic()
MODEL = os.environ.get("MODEL", "claude-sonnet-4-6")

PROMPT = """These are the first and last frame of one shot from a 3D animated short.
Return JSON only, no other text:
{"shot_size": "wide|medium|close",
 "angle": "low|eye|high|top",
 "camera_move": "push_in|pull_out|orbit|pan|static|shake",
 "subject": "short description",
 "lighting": "short description",
 "palette": ["#hex", "#hex", "#hex"],
 "scale_contrast": "yes|no"}"""

def b64(p):
    return base64.standard_b64encode(open(p, "rb").read()).decode()

def img(p):
    return {"type": "image",
            "source": {"type": "base64", "media_type": "image/jpeg",
                       "data": b64(p)}}

out = []
for a in sorted(glob.glob("frames/*_a.jpg")):
    b = a.replace("_a.jpg", "_b.jpg")
    if not os.path.exists(b):
        continue
    try:
        r = client.messages.create(
            model=MODEL, max_tokens=400,
            messages=[{"role": "user",
                       "content": [img(a), img(b),
                                   {"type": "text", "text": PROMPT}]}])
        txt = re.sub(r"```json|```", "", r.content[0].text).strip()
        d = json.loads(txt)
        d["id"] = os.path.basename(a)[:-6]
        out.append(d)
    except Exception as ex:
        print("skip", a, ex)

json.dump(out, open("shot_analysis.json", "w"), indent=2)
print("analyzed shots:", len(out))
