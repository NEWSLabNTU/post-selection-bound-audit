#!/usr/bin/env python3
"""CL689: send the pinned consultation packet to one reviewer model in a single call, no tools.
usage: send_packet_cl689_r4.py check | send
check: verifies the packet digest, the pre-send review verdict and the spend reserve; sends nothing.
send : the same checks, then one request; writes fable.reserved, fable_response.json, fable_response.md beside this file.
Refuses when an output already exists. The answer is the text of the reply; the model is given no tools."""
import hashlib, json, sys, urllib.request
from pathlib import Path
here = Path(__file__).resolve().parent
PACKET = here / "PACKET_DIRECTION_READING_r4.md"
PIN = "368fbaa310355aaeb87ebfd19a6c105fd2ac44d1b8e167dec491769952be6118"
REVIEW = here / "PRE_SEND_REVIEW_CL689_r4.md"
MAX_TOKENS = 64000
CAP_USD = 4.0
action = sys.argv[1]
assert action in ("check", "send")
raw = PACKET.read_bytes()
assert hashlib.sha256(raw).hexdigest() == PIN, "packet digest differs from the pinned one"
review = REVIEW.read_text(encoding="utf-8")
verdicts = [l.strip() for l in review.splitlines() if l.strip().startswith("VERDICT:")]
assert verdicts == ["VERDICT: CLEAN"], f"pre-send review verdict is {verdicts}"
# same conservative bound as the earlier review helper: bytes as input tokens plus framing, full output allowance
reserve = (len(raw) + 8192) * 8e-6 + MAX_TOKENS * 40e-6
print(f"packet_bytes={len(raw)} reserve_usd={reserve:.4f} cap_usd={CAP_USD}")
assert reserve <= CAP_USD
outs = [here / "fable.reserved", here / "fable_response.json", here / "fable_response.md"]
assert not any(p.exists() for p in outs), "an output of an earlier send exists"
if action == "check":
    print("CHECK_OK nothing sent"); sys.exit(0)
import winreg
with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as registry:
    key = winreg.QueryValueEx(registry, "ANTHROPIC_API_KEY")[0]
data = json.dumps(dict(model="claude-fable-5-2", max_tokens=MAX_TOKENS, output_config={"effort": "high"},
                       messages=[{"role": "user", "content": raw.decode("utf-8")}])).encode()
req = urllib.request.Request("https://api.anthropic.com/v1/messages", data=data,
                             headers={"x-api-key": key, "anthropic-version": "2023-06-01", "content-type": "application/json"})
with outs[0].open("x") as fp:
    fp.write(str(reserve))
with urllib.request.urlopen(req, timeout=900) as resp:
    body = resp.read()
outs[1].write_bytes(body)
obj = json.loads(body)
outs[2].write_bytes("\n".join(b["text"] for b in obj["content"] if b["type"] == "text").encode("utf-8"))
print(obj["model"], obj["stop_reason"], obj["usage"])
