#!/usr/bin/env python3
"""CL802 property 4: the saved answer fable_response.md equals the join of the text blocks in fable_response.json.
Same join as send_packet_cl802.py:42. usage: python -I -B verify_saved_cl802.py <dir> ; exit 0 only when equal."""
import hashlib, json, sys
from pathlib import Path

sys.stdout.reconfigure(errors="backslashreplace")
d = Path(sys.argv[1])
body = (d / "fable_response.json").read_bytes()
md = (d / "fable_response.md").read_bytes()
obj = json.loads(body)
blocks = obj.get("content", [])
joined = "\n".join(b["text"] for b in blocks if b.get("type") == "text").encode("utf-8")
print(f"json sha256 {hashlib.sha256(body).hexdigest()} bytes {len(body)}")
print(f"md   sha256 {hashlib.sha256(md).hexdigest()} bytes {len(md)}")
print(f"join sha256 {hashlib.sha256(joined).hexdigest()} bytes {len(joined)}")
print(f"model={obj.get('model')} stop_reason={obj.get('stop_reason')} usage={obj.get('usage')}")
print(f"block types={[b.get('type') for b in blocks]}")
print(f"whitespace words in md: {len(md.decode('utf-8').split())}")
ok = md == joined
print(f"{'PASS' if ok else 'FAIL'} md == join of text blocks (observed equal={ok}, expected True)")
sys.exit(0 if ok else 1)
