import hashlib, json, os, sys, time, winreg, datetime
import anthropic

D = r"D:\Codex\2026-10-23\task-5\cl623_external_view_skills"
PKT = os.path.join(D, "PACKET_SKILLS_CL623.md")
EXP = "f036a654a23cf38c6d8924d5e9d33bfe874528fc6d72690f8fe8eb27acdfa6f7"
OUT = os.path.join(D, "response_fable52")
MODEL = "claude-fable-5-2"
LINE = ("Please answer the questions of the following packet (Q1 to Q9, then S1 and S2), in order, "
        "in the format and within the length its section 3 sets. Commit to one view per question; "
        "where unsure, give a probability. The packet contains no preference of the authors about the "
        "answers; reason from the texts. In S1, list every fact you needed and did not find.")

b = open(PKT, "rb").read()
psha = hashlib.sha256(b).hexdigest()
if psha != EXP:
    sys.exit("STOP packet sha mismatch " + psha)
if os.path.exists(OUT):
    sys.exit("STOP output folder exists")
crlf = b"\r\n" in b
text = b.decode("utf-8")
if crlf:
    text = text.replace("\r\n", "\n")
msg = LINE + "\n\n" + text
msha = hashlib.sha256(msg.encode("utf-8")).hexdigest()

try:
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
        key = winreg.QueryValueEx(k, "ANTHROPIC_API_KEY")[0]
except OSError:
    sys.exit("STOP no API key")
client = anthropic.Anthropic(api_key=key, max_retries=0, timeout=3600)

failed, final, secs, end = [], None, None, None
for i in range(2):
    s = time.time()
    try:
        with client.messages.stream(model=MODEL, max_tokens=64000,
                                    messages=[{"role": "user", "content": msg}]) as st:
            final = st.get_final_message()
        secs = round(time.time() - s, 1)
        end = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        break
    except Exception as e:
        failed.append({"attempt": i + 1, "seconds": round(time.time() - s, 1),
                       "utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                       "error": f"{type(e).__name__}: {str(e)[:500]}"})
        print("error:", failed[-1]["error"])

os.makedirs(OUT)
meta = {"model_requested": MODEL, "max_tokens": 64000, "streaming": True, "system_prompt": None,
        "tools": None, "temperature": "default", "packet_sha256": psha,
        "packet_crlf_converted": crlf, "user_message_sha256": msha,
        "failed_attempts": failed, "sdk": anthropic.__version__}
if final is None:
    json.dump(meta, open(os.path.join(OUT, "META.json"), "w", encoding="utf-8"), indent=2)
    sys.exit("STOP no response after retry")
sfx = "_attempt1" if final.stop_reason == "max_tokens" else ""
raw = final.model_dump(mode="json")
json.dump(raw, open(os.path.join(OUT, f"raw_response{sfx}.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)
ans = "".join(c.text for c in final.content if c.type == "text")
open(os.path.join(OUT, f"RESPONSE_CL623{sfx}.md"), "w", encoding="utf-8", newline="").write(ans)
meta.update({"model": final.model, "id": final.id, "stop_reason": final.stop_reason, "usage": raw.get("usage"),
             "request_seconds": secs, "request_utc_end": end,
             "content_block_types": [c.type for c in final.content], "answer_words": len(ans.split())})
json.dump(meta, open(os.path.join(OUT, f"META{sfx}.json"), "w", encoding="utf-8"), indent=2)
print(json.dumps({k: meta[k] for k in ("stop_reason", "usage", "request_seconds", "answer_words")}, indent=1))
