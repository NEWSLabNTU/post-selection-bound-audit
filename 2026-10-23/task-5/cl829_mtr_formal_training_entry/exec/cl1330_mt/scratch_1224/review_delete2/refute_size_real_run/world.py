"""world.py <name>: a made-up BASE, 4 entries of 600 files in 20 folders each, one small folder that stays; the counts come from the building itself."""
import json
import sys
from hashlib import sha256
from pathlib import Path


def build(name, before=()):
    W = Path(__file__).resolve().parent / name
    assert W.drive == 'D:' and not W.exists()
    base, kept = W / 'scratch', W / 'kept'
    kept.mkdir(parents=True)
    (base / 'stays').mkdir(parents=True)
    (base / 'stays/s.txt').write_bytes(b's')
    for x in before:
        open(str(base / x), 'xb').close()
    E = []
    for e in range(4):
        p, size = base / 'w' / ('e%d' % e), 0
        for d in range(20):
            (p / ('d%d' % d)).mkdir(parents=True)
            for f in range(30):
                b = b'z' * (f * 7)
                (p / ('d%d' % d) / ('f%d' % f)).write_bytes(b)
                size += len(b)
        E.append([str(p), 600, 20, 0, size])
    (kept / 'a.txt').write_bytes(b'a')
    m = ('sha256\tbytes\tcopies\tpath\tfrom\tequal\n%s\t1\t1\ta.txt\tx\tyes\n' % sha256(b'a').hexdigest()).encode()
    (kept / 'MANIFEST.tsv').write_bytes(m)
    (W / 'word.txt').write_bytes('删'.encode())
    (W / 'const.json').write_text(json.dumps(dict(BASE=str(base), KEPT=str(kept), KEPT_SHA=sha256(m).hexdigest(), RECEIPT=str(W / 'RECEIPT.jsonl'), ENTRIES=E)), 'utf-8')
    return W


if __name__ == '__main__':
    print(build(sys.argv[1]))
