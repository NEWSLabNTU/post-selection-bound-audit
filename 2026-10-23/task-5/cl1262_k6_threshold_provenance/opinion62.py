"""One approved method-only question. Preserve full response before extracting text."""
import hashlib, json, os, pathlib, urllib.request, urllib.error
root = pathlib.Path(__file__).resolve().parent
q = (root / "QUESTION_CL1262.md").read_bytes()
if hashlib.sha256(q).hexdigest() != "457c73baabf7204adadfb9b8b96773fcd23cce4bd35b8b391a3e69557f525a30":
    raise SystemExit("packet mismatch")
body = json.dumps(dict(model="gpt-6.3-astra", input=q.decode("utf-8"), store=False,
                       max_output_tokens=48000)).encode()
req = urllib.request.Request("https://api.openai.com/v1/responses", data=body,
    headers={"Content-Type":"application/json", "Authorization":"Bearer "+os.environ["OPENAI_API_KEY"]})
def digest(x):
    return hashlib.sha256(x).hexdigest()
with (root / "RESPONSE_CL1262.json").open("xb") as out:
    try:
        with urllib.request.urlopen(req, timeout=900) as result:
            while True:
                part = result.read(65536)
                if not part:
                    break
                out.write(part)
                out.flush()
    except urllib.error.HTTPError as err:
        print("HTTP", err.code, json.loads(err.read()).get("error",{}).get("code"))
        raise SystemExit(2)
raw = (root / "RESPONSE_CL1262.json").read_bytes()
r = json.loads(raw)
s = "\n".join(c["text"] for o in r.get("output", []) for c in o.get("content",[]) if c["type"]=="output_text").encode()
with (root / "RAW_CL1262.md").open("xb") as f:
    f.write(s)
a = dict(model=r.get("model"), status=r.get("status"), question=digest(q), body=digest(raw), text=digest(s),
         bytes=len(s), usage=r.get("usage"))
with (root / "RECEIPT_CL1262.txt").open("x",encoding="utf-8") as f:
    print(json.dumps(a,ensure_ascii=False),file=f)
print(a)
if r.get("status")!="completed" or not s:
    raise SystemExit(3)
