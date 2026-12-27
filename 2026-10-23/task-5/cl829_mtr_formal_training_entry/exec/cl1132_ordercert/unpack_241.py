"""Writes the files of fetch_241_r1.sh out of the saved wrapper record, each checked against its printed size and digest.
usage: python -I -B unpack_241.py STDOUT.txt OUT_DIR (must not exist)"""
import base64
import hashlib
import sys
import zlib
from pathlib import Path

src, out, n = Path(sys.argv[1]), Path(sys.argv[2]), 0
out.mkdir()
with open(src, "rb") as f:
    for line in f:
        if not line.startswith(b"FILE "):
            if line[:10] in (b"READ_START", b"READ_END r", b"FETCH241_O"):
                print(line.decode().strip())
            continue
        _, name, size, digest, how, data = line.decode().split(" ")
        raw = base64.b64decode(data)
        raw = zlib.decompress(raw) if how == "z" else raw
        if len(raw) != int(size) or hashlib.sha256(raw).hexdigest() != digest:
            sys.exit("UNPACK_REFUSED " + name)
        p = out / name
        p.parent.mkdir(exist_ok=True)
        p.write_bytes(raw)
        n += 1
        print("UNPACKED", name, size, digest)
print("UNPACK_OK files", n)
