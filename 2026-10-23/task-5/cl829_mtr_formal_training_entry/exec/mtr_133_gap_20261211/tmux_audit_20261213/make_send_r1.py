# Builds the two files sent over SSH: header with the base64 of the two programs and their digests, then install_observe_r1.sh unchanged.
import base64, hashlib, sys
from pathlib import Path
d = Path(__file__).parent; out = d.parent / "records"
o = (d / "observe_r1.sh").read_bytes(); r = (d / "reader_r1.sh").read_bytes(); i = (d / "install_observe_r1.sh").read_text(encoding="utf-8")
assert b"\r" not in o + r and "\r" not in i
for host in ("139", "133"):
    head = "set -- %s\nOBS_B64=%s\nREAD_B64=%s\nOBS_SHA=%s\nREAD_SHA=%s\n" % (host, base64.b64encode(o).decode(), base64.b64encode(r).decode(), hashlib.sha256(o).hexdigest(), hashlib.sha256(r).hexdigest())
    f = out / ("SEND_OBSERVE_%s.sh" % host); assert not f.exists(); f.write_bytes((head + i).encode()); print(f.name, hashlib.sha256(f.read_bytes()).hexdigest(), f.stat().st_size)
