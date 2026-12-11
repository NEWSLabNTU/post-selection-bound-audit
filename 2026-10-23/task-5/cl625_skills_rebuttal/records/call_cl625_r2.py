import ast, hashlib, json, os, sys, time, winreg, datetime
import anthropic

T = r"D:\Codex\2026-10-23\task-5"
C623 = os.path.join(T, "cl623_external_view_skills")
R = os.path.join(T, "cl625_skills_rebuttal")
OUT = os.path.join(R, "response_fable52_r2")
MODEL = "claude-fable-5-2"
EXP = {
    "reb": "a35489546d61e85ea0a37a6eb06bcc8223b31956c41849f460873337267adb6c",
    "pkt": "f036a654a23cf38c6d8924d5e9d33bfe874528fc6d72690f8fe8eb27acdfa6f7",
    "raw": "70352c654d14fb022b89f294a6488e2758ea48c2c20e8bf117cb054c00de4c83",
    "txt": "8748775d429df157917da928407a76797357e88b10963ab3ab7c28dc852945bd",
}
PATHS = {
    "reb": os.path.join(R, "REBUTTAL_CL625_FOR_FABLE.md"),
    "pkt": os.path.join(C623, "PACKET_SKILLS_CL623.md"),
    "raw": os.path.join(C623, "response_fable52", "raw_response.json"),
    "txt": os.path.join(C623, "response_fable52", "RESPONSE_CL623.md"),
}
M1_EXP = "0810b516b35efa91a65c0d7cc2ecf4dedd2bccc96e5d8eb5ce3b7bc0ed43825d"
LINE3 = ("Here is the reviewer's reply to your answer. Answer its section 3 (Q1 to Q5) "
         "in the format and length it sets, and commit to one view per question.")
sha = lambda b: hashlib.sha256(b).hexdigest()

B = {k: open(p, "rb").read() for k, p in PATHS.items()}
for k in B:
    if sha(B[k]) != EXP[k]:
        sys.exit(f"STOP digest mismatch {k}")
if os.path.exists(OUT):
    sys.exit("STOP output folder exists")

# first line of CL623 message, taken from call_cl623.py source without executing it
src = open(os.path.join(C623, "records", "call_cl623.py"), encoding="utf-8").read()
LINE1 = None
for n in ast.parse(src).body:
    if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", None) == "LINE":
        LINE1 = ast.literal_eval(n.value)
m1 = LINE1 + "\n\n" + B["pkt"].decode("utf-8")
if sha(m1.encode("utf-8")) != M1_EXP:
    sys.exit("STOP message 1 sha mismatch " + sha(m1.encode("utf-8")))
raw_full = json.loads(B["raw"].decode("utf-8"))["content"]
raw_content = [{k: v for k, v in blk.items() if v is not None and k != "parsed_output"} for blk in raw_full]
assert [sorted(b) for b in raw_content] == [["signature", "thinking", "type"], ["text", "type"]], "STOP block keys"
for a, b in zip(raw_content, raw_full):
    for f in ("signature", "thinking", "text"):
        if f in b:
            assert a[f].encode("utf-8") == b[f].encode("utf-8"), "STOP field differs " + f
ident = {"thinking_signature_text_identical": True}
txt = B["txt"].decode("utf-8")
m3 = LINE3 + "\n\n" + B["reb"].decode("utf-8")

def jsha(x):
    return sha(json.dumps(x, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode("utf-8"))

with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
    key = winreg.QueryValueEx(k, "ANTHROPIC_API_KEY")[0]
client = anthropic.Anthropic(api_key=key, max_retries=0, timeout=3600)
utc = lambda: datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

mode = "raw_blocks"
failed, final, secs, end = [], None, None, None
other_retry_used = False
while True:
    a_content = raw_content if mode == "raw_blocks" else [{"type": "text", "text": txt}]
    msgs = [{"role": "user", "content": m1}, {"role": "assistant", "content": a_content},
            {"role": "user", "content": m3}]
    s = time.time()
    try:
        with client.messages.stream(model=MODEL, max_tokens=64000, messages=msgs) as st:
            final = st.get_final_message()
        secs = round(time.time() - s, 1); end = utc()
        break
    except Exception as e:
        err = f"{type(e).__name__}: {str(e)[:800]}"
        failed.append({"assistant_turn": mode, "raw_blocks_stripped": ["parsed_output", "null-valued fields"], **ident, "seconds": round(time.time() - s, 1), "utc": end or utc(), "error": err})
        print("error:", err)
        low = err.lower()
        if (mode == "raw_blocks" and isinstance(e, anthropic.BadRequestError)
                and ("messages.1" in low or "thinking" in low or "signature" in low)):
            mode = "text_only"; continue
        if not other_retry_used:
            other_retry_used = True; continue
        break

os.makedirs(OUT)
meta = {"model_requested": MODEL, "max_tokens": 64000, "streaming": True, "system_prompt": None,
        "tools": None, "temperature": "default", "assistant_turn": mode, "raw_blocks_stripped": ["parsed_output", "null-valued fields"], **ident,
        "message_sha256": {"user_1": sha(m1.encode("utf-8")),
                           "assistant_2_canonical_json": jsha(a_content),
                           "user_3": sha(m3.encode("utf-8"))},
        "assistant_2_sha_note": "SHA-256 of the content array as JSON (sort_keys, separators ',' ':', ensure_ascii False)",
        "input_sha256": {k: sha(B[k]) for k in B},
        "failed_attempts": failed, "sdk": anthropic.__version__}
if final is None:
    json.dump(meta, open(os.path.join(OUT, "META.json"), "w", encoding="utf-8"), indent=2)
    sys.exit("STOP no response")
sfx = "_attempt1" if final.stop_reason == "max_tokens" else ""
raw = final.model_dump(mode="json")
json.dump(raw, open(os.path.join(OUT, f"raw_response{sfx}.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)
ans = "".join(c.text for c in final.content if c.type == "text")
open(os.path.join(OUT, f"RESPONSE_CL625{sfx}.md"), "w", encoding="utf-8", newline="").write(ans)
meta.update({"model": final.model, "id": final.id, "stop_reason": final.stop_reason, "usage": raw.get("usage"),
             "request_seconds": secs, "request_utc_end": end,
             "content_block_types": [c.type for c in final.content], "answer_words": len(ans.split())})
json.dump(meta, open(os.path.join(OUT, f"META{sfx}.json"), "w", encoding="utf-8"), indent=2)
print(json.dumps({k: meta[k] for k in ("assistant_turn", "stop_reason", "usage", "request_seconds", "answer_words")}, indent=1))
