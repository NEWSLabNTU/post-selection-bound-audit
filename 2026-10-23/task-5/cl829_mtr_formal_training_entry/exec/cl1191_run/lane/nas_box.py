"""CL1191 section 3: one small file handed from one server to the other through the NAS. First line "BOX1 <sha256> <bytes>", then the content. It is written under another name, read back, then renamed,
so a half-written file never has the final name; what does not fit its own first line is no file (None)."""
import hashlib
import os
from pathlib import Path


def put(path, body):
    path, data = Path(path), b"BOX1 %s %d\n" % (hashlib.sha256(body).hexdigest().encode(), len(body)) + body
    part = path.with_name(path.name + ".part")
    with open(part, "wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    if part.read_bytes() != data:
        raise OSError("the part file reads back differently: %s" % part)
    os.replace(part, path)


def get(path):
    try:
        raw = Path(path).read_bytes()
    except OSError:
        return None
    head, _, body = raw.partition(b"\n")
    w = head.split(b" ")
    return body if len(w) == 3 and w[0] == b"BOX1" and w[1].decode("ascii", "replace") == hashlib.sha256(body).hexdigest() and w[2] == b"%d" % len(body) else None
