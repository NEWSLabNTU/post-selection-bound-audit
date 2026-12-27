"""CHECK_PASS.json out of records/READ_PAD2_01.txt, digest compared. usage: python -I -B unpack_check.py"""
import base64, hashlib
from pathlib import Path
t = Path("records/READ_PAD2_01.txt").read_text(encoding="utf-8").replace("\r", "")
raw = base64.b32decode("".join(t.split("CHECK_B64\n")[1].split("CHECK_B64_END")[0].split()))
assert hashlib.sha256(raw).hexdigest() == "c4bab3d625719a490bcb382b0263b9ae1bcd5833bd751c28515e1a52d8282250"
Path("records/CHECK_PASS_241p0.json").write_bytes(raw); print(raw.decode())
