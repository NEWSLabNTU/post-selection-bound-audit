"""PAD.txt of 241 out of a reading of read_pad_01.sh, its digest compared with the one the server printed. usage: python -I -B unpack_pad.py READING OUT"""
import base64, hashlib, lzma, re, sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8").replace("\r", "")
raw = lzma.decompress(base64.b32decode("".join(t.split("PAD_B64\n")[1].split("PAD_B64_END")[0].split())))
have = hashlib.sha256(raw).hexdigest()
assert have in t, have
Path(sys.argv[2]).write_bytes(raw); print(have, raw.count(b"\n"), "lines")
