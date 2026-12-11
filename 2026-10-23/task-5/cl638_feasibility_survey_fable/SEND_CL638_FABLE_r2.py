"""CL638-F: relay PACKET_CL638_FEASIBILITY_SURVEY_r2.md sections 1-6 + six files to claude-fable-5-2."""
import hashlib, json, os, sys, time, winreg
from pathlib import Path
import anthropic

T5 = Path(r"D:\Codex\2026-10-23\task-5")
OUT = T5 / "cl638_feasibility_survey_fable"
PACKET = T5 / "cl638_feasibility_survey" / "PACKET_CL638_FEASIBILITY_SURVEY_r2.md"
PACKET_SHA = "0834bb9291c914435455209a5c46d582fb2a021bc37745c41000e781544fcbc9"
FILES = [  # (packet path, expected sha256), order as in section 5
    (r"cl473_lit_oracle_headroom_usage\REPORT_CL473.md", "e2c8ab67a04f5730520a3089479066f6a8185b6a64583604afb3a177a07197ac"),
    (r"cl241d_lit_round4_codex_gaps\REPORT_CL241D.md", "e7a19f4646fe841b03f59e9dffde961473f76693502f3c589a89a49f3761495d"),
    (r"cl241a_lit_round4_codex\REPORT_CL241A.md", "8dfe390624676894e9e4885167789494254632e4cf08c45579e06b15420a3239"),
    (r"cl112_lit_review\PAPER_CARDS.md", "1ae06796b2cd2e29f9e84537014be28915d4546f44817df6539a40f290b837be"),
    (r"cl112_lit_review\CLAIM_OVERLAP_MATRIX.md", "15b7ba77a50b497ea0ee9e0fa8371cce44a19077c78226c5cf00cb4f0c3c0bb0"),
    (r"cl113_lit_crosscheck\CROSSCHECK_REPORT.md", "c79214adf2c7bfe9d8d4b449319aea06023a62c7f46c4f153612818647097a99"),
]
DROP_ORDER = [r"cl112_lit_review\PAPER_CARDS.md", r"cl112_lit_review\CLAIM_OVERLAP_MATRIX.md"]
ADDED = ("You are recipient (b). You have web search and web fetch in this call; cite a URL for every fact about a paper or repository and mark anything without one as 'unsourced'. You cannot open local paths: for step 0, the packet's receipt is `CLAIMS_PACKET_CL638_FEASIBILITY_SURVEY_r2.txt`, which ends in RESULT: PASS and names digest "
         + PACKET_SHA + ". Answer in English.")
TOOLS = [{"type": "web_search_20260209", "name": "web_search"}, {"type": "web_fetch_20260209", "name": "web_fetch"}]
MODEL, MAX_TOKENS = "claude-fable-5-2", 64000

def sha(b): return hashlib.sha256(b).hexdigest()

pb = PACKET.read_bytes()
assert sha(pb) == PACKET_SHA, "packet digest differs"
start = pb.index(b"## 1 What this is for")
end = pb.index(b"```claims")
sections = pb[start:end].rstrip(b"\r\n") + b"\n"   # sections 1-6, trailing blank lines before claims block trimmed
assert b"## 6 Step 0" in sections

blobs = {}
for p, h in FILES:
    b = (T5 / p).read_bytes()
    assert sha(b) == h, f"digest differs: {p}"
    blobs[p] = b

def build(names):
    parts = [sections, b"\n", ADDED.encode(), b"\n"]
    for p, _ in FILES:
        if p in names:
            parts += [b"\n===== FILE: " + Path(p).name.encode() + b" =====\n", blobs[p]]
            if not blobs[p].endswith(b"\n"): parts.append(b"\n")
    return b"".join(parts).decode("utf-8")

k = winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment")
key = winreg.QueryValueEx(k, "ANTHROPIC_API_KEY")[0]
client = anthropic.Anthropic(api_key=key, max_retries=0, timeout=1800)

attached = [p for p, _ in FILES]
attempt = 0
while True:
    attempt += 1
    text = build(attached)
    body = {"model": MODEL, "max_tokens": MAX_TOKENS, "tools": TOOLS, "messages": [{"role": "user", "content": text}]}
    sfx = "_r2" if attempt == 1 else f"_r2_attempt{attempt}"
    (OUT / f"REQUEST_CL638_FABLE{sfx}.json").write_text(json.dumps(body, ensure_ascii=False, indent=1), encoding="utf-8")
    t0 = time.time()
    try:
        with client.messages.stream(**body) as s:
            msg = s.get_final_message()
        break
    except anthropic.BadRequestError as e:
        (OUT / f"ERROR_CL638_FABLE_r2_attempt{attempt}.txt").write_text(repr(e), encoding="utf-8")
        if ("too long" in str(e).lower() or "context" in str(e).lower()) and DROP_ORDER:
            attached.remove(DROP_ORDER.pop(0)); continue
        raise
# pause_turn: server-tool loop paused; continue the same turn (each continuation request/response saved)
msgs = [body["messages"][0]]
raws = [msg.model_dump(mode="json")]
cont = 0
while msg.stop_reason == "pause_turn" and cont < 5:
    cont += 1
    msgs = msgs + [{"role": "assistant", "content": raws[-1]["content"]}]
    cbody = dict(body, messages=msgs)
    (OUT / f"REQUEST_CL638_FABLE_r2_cont{cont}.json").write_text(json.dumps(cbody, ensure_ascii=False, indent=1), encoding="utf-8")
    with client.messages.stream(**cbody) as s:
        msg = s.get_final_message()
    raws.append(msg.model_dump(mode="json"))
el = time.time() - t0
for i, r in enumerate(raws):
    name = "RESPONSE_CL638_FABLE_r2_RAW.json" if i == 0 else f"RESPONSE_CL638_FABLE_r2_cont{i}_RAW.json"
    (OUT / name).write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
blocks = [b for r in raws for b in r["content"]]
ans = "".join(b["text"] for b in blocks if b["type"] == "text")
with open(OUT / "ANSWER_CL638_FABLE_r2.md", "w", encoding="utf-8", newline="") as f:  # r1 crashed on write_text(newline=)
    f.write(ans)
stu = [r["usage"].get("server_tool_use") for r in raws]
meta = {"attempts": attempt, "continuations": cont, "attached": [Path(p).name for p in attached], "elapsed_s": round(el, 1),
        "tools_enabled": TOOLS, "stop_reason": msg.stop_reason, "usage": [r.get("usage") for r in raws],
        "server_tool_use": stu,
        "web_search_blocks": sum(1 for b in blocks if b["type"] == "server_tool_use" and b.get("name") == "web_search"),
        "web_fetch_blocks": sum(1 for b in blocks if b["type"] == "server_tool_use" and b.get("name") == "web_fetch"),
        "user_message_sha256": sha(text.encode()), "answer_words": len(ans.split())}
(OUT / "META_CL638_FABLE_r2.json").write_text(json.dumps(meta, indent=1), encoding="utf-8")
print(json.dumps(meta, indent=1))
