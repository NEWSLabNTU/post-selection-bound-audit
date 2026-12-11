import ast, hashlib, json, os, sys, time, winreg, datetime
import anthropic

T = r"D:\Codex\2026-10-23\task-5"
C623 = os.path.join(T, "cl623_external_view_skills")
C625 = os.path.join(T, "cl625_skills_rebuttal")
R = os.path.join(T, "cl628_reading_scope_rebuttal")
OUT = os.path.join(R, "response_fable52")
MODEL = "claude-fable-5-2"
sha = lambda b: hashlib.sha256(b).hexdigest()
FILES = {  # key: (path, expected sha)
    "reb2": (os.path.join(R, "REBUTTAL2_CL628.md"), "53be9250de74b7870c42c51bc4f059de5f9a10b543f2772df3f75fd17e33890e"),
    "raw2": (os.path.join(C625, "response_fable52_r2", "raw_response.json"), "508a7c2d5fa67077d837ab0b1a24db4c5d5e49161ade15e7ec766cc22a16b026"),
    "txt2": (os.path.join(C625, "response_fable52_r2", "RESPONSE_CL625.md"), "0b79edd80c012bfadd369e9f1d3070495f722d8ab00f3cafe6479374b9615291"),
    "txt1": (os.path.join(C623, "response_fable52", "RESPONSE_CL623.md"), "8748775d429df157917da928407a76797357e88b10963ab3ab7c28dc852945bd"),
    "script625r2": (os.path.join(C625, "records", "call_cl625_r2.py"), "af418a33d6464eb2298083ef39d86c5dfcdf95e9a90e96326431cf63cd2a5308"),
    # inputs that call_cl625_r2.py reads to build messages 1-3
    "reb1": (os.path.join(C625, "REBUTTAL_CL625_FOR_FABLE.md"), "a35489546d61e85ea0a37a6eb06bcc8223b31956c41849f460873337267adb6c"),
    "pkt": (os.path.join(C623, "PACKET_SKILLS_CL623.md"), "f036a654a23cf38c6d8924d5e9d33bfe874528fc6d72690f8fe8eb27acdfa6f7"),
    "raw1": (os.path.join(C623, "response_fable52", "raw_response.json"), "70352c654d14fb022b89f294a6488e2758ea48c2c20e8bf117cb054c00de4c83"),
}
MSG_EXP = {"user_1": "0810b516b35efa91a65c0d7cc2ecf4dedd2bccc96e5d8eb5ce3b7bc0ed43825d",
           "assistant_2_canonical_json": "2bb94dfb239de2c28dfb72003fec8531638b22a618209ed5844857800a6e587e",
           "user_3": "1a70029461a2dc0a207d577351335999109f5767eaca82c2eacbb4bd740a7847"}
LINE5 = ("Here is the reviewer's second reply. Answer its section 4 (Q1 to Q4) in the format "
         "and length it sets, and commit to one view per question.")

B = {}
for k, (p, e) in FILES.items():
    B[k] = open(p, "rb").read()
    if sha(B[k]) != e:
        sys.exit(f"STOP digest mismatch {k} {sha(B[k])}")
if os.path.exists(OUT):
    sys.exit("STOP output folder exists")

# take LINE (msg 1) and LINE3 (msg 3) from call_cl625_r2.py source, LINE via its ast-read of call_cl623.py
src = B["script625r2"].decode("utf-8")
consts = {}
for n in ast.parse(src).body:
    if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", None) == "LINE3":
        consts["LINE3"] = ast.literal_eval(n.value)
src623 = open(os.path.join(C623, "records", "call_cl623.py"), encoding="utf-8").read()
for n in ast.parse(src623).body:
    if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", None) == "LINE":
        consts["LINE1"] = ast.literal_eval(n.value)

def jsha(x):
    return sha(json.dumps(x, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode("utf-8"))

def clean(raw_bytes):
    full = json.loads(raw_bytes.decode("utf-8"))["content"]
    c = [{k: v for k, v in blk.items() if v is not None and k != "parsed_output"} for blk in full]
    if [sorted(b) for b in c] != [["signature", "thinking", "type"], ["text", "type"]]:
        sys.exit("STOP block keys " + str([sorted(b) for b in c]))
    for a, b in zip(c, full):
        for f in ("signature", "thinking", "text"):
            if f in b and a[f].encode("utf-8") != b[f].encode("utf-8"):
                sys.exit("STOP field differs " + f)
    return c

m1 = consts["LINE1"] + "\n\n" + B["pkt"].decode("utf-8")
a2 = clean(B["raw1"])
m3 = consts["LINE3"] + "\n\n" + B["reb1"].decode("utf-8")
a4 = clean(B["raw2"])
m5 = LINE5 + "\n\n" + B["reb2"].decode("utf-8")
got = {"user_1": sha(m1.encode("utf-8")), "assistant_2_canonical_json": jsha(a2), "user_3": sha(m3.encode("utf-8"))}
for k in MSG_EXP:
    if got[k] != MSG_EXP[k]:
        sys.exit(f"STOP message hash mismatch {k} {got[k]}")

with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
    key = winreg.QueryValueEx(k, "ANTHROPIC_API_KEY")[0]
client = anthropic.Anthropic(api_key=key, max_retries=0, timeout=3600)
utc = lambda: datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

mode, failed, final, secs, end, other_retry = "raw_blocks", [], None, None, None, False
while True:
    if mode == "raw_blocks":
        A2, A4 = a2, a4
    else:
        A2 = [{"type": "text", "text": B["txt1"].decode("utf-8")}]
        A4 = [{"type": "text", "text": B["txt2"].decode("utf-8")}]
    msgs = [{"role": "user", "content": m1}, {"role": "assistant", "content": A2},
            {"role": "user", "content": m3}, {"role": "assistant", "content": A4},
            {"role": "user", "content": m5}]
    s = time.time()
    try:
        with client.messages.stream(model=MODEL, max_tokens=64000, messages=msgs) as st:
            final = st.get_final_message()
        secs = round(time.time() - s, 1); end = utc()
        break
    except Exception as e:
        err = f"{type(e).__name__}: {str(e)[:800]}"
        failed.append({"assistant_turns": mode, "seconds": round(time.time() - s, 1), "utc": utc(), "error": err})
        print("error:", err)
        low = err.lower()
        if (mode == "raw_blocks" and isinstance(e, anthropic.BadRequestError)
                and any(t in low for t in ("messages.1", "messages.3", "thinking", "signature"))):
            mode = "text_only"; continue
        if not other_retry:
            other_retry = True; continue
        break

os.makedirs(OUT)
meta = {"model_requested": MODEL, "max_tokens": 64000, "streaming": True, "system_prompt": None,
        "tools": None, "temperature": "default", "assistant_turns": mode,
        "raw_blocks_stripped": ["parsed_output", "null-valued fields"],
        "thinking_signature_text_identical": True,
        "message_sha256": {**got, "assistant_4_canonical_json": jsha(A4), "user_5": sha(m5.encode("utf-8")),
                           "assistant_2_sent_canonical_json": jsha(A2)},
        "assistant_sha_note": "SHA-256 of the content array as JSON (sort_keys, separators ',' ':', ensure_ascii False)",
        "input_sha256": {k: sha(B[k]) for k in B},
        "failed_attempts": failed, "sdk": anthropic.__version__}
if final is None:
    json.dump(meta, open(os.path.join(OUT, "META.json"), "w", encoding="utf-8"), indent=2)
    sys.exit("STOP no response")
sfx = "_attempt1" if final.stop_reason == "max_tokens" else ""
raw = final.model_dump(mode="json")
json.dump(raw, open(os.path.join(OUT, f"raw_response{sfx}.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)
ans = "".join(c.text for c in final.content if c.type == "text")
open(os.path.join(OUT, f"RESPONSE_CL628{sfx}.md"), "w", encoding="utf-8", newline="").write(ans)
meta.update({"model": final.model, "id": final.id, "stop_reason": final.stop_reason, "usage": raw.get("usage"),
             "request_seconds": secs, "request_utc_end": end,
             "content_block_types": [c.type for c in final.content], "answer_words": len(ans.split())})
json.dump(meta, open(os.path.join(OUT, f"META{sfx}.json"), "w", encoding="utf-8"), indent=2)
print(json.dumps({k: meta[k] for k in ("assistant_turns", "stop_reason", "usage", "request_seconds", "answer_words")}, indent=1))
