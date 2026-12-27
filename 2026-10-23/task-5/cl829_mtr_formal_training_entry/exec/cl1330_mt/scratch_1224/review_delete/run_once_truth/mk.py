"""Makes a made-up world: BASE with entries (folders of files), a small rest, kept copies, constants."""
import json, os, shutil, stat, sys
from hashlib import sha256
from pathlib import Path
HERE = Path(__file__).resolve().parent
SHA = sha256((HERE.parent / 'delete_copy.py').read_bytes()).hexdigest()
def look(p):
    f = d = b = 0
    for a, ds, fs in os.walk(p):
        d += len(ds); f += len(fs); b += sum(os.lstat(os.path.join(a, x)).st_size for x in fs)
    return [str(p), f, d, 0, b]
def make(name, entries=3, folders=3, files=4, size=100, ro=0):
    w = HERE / name; assert not w.exists()
    base, kept = w / 'scratch', w / 'kept'
    kept.mkdir(parents=True); (base / 'rest').mkdir(parents=True)
    (base / 'rest/small.txt').write_bytes(b'small')
    E = []
    for i in range(entries):
        e = base / 'w' / ('e%02d' % i)
        for j in range(folders):
            q = e / ('run%03d' % j) / 'sub'; q.mkdir(parents=True)
            for k in range(files):
                (q / ('f%04d.bin' % k)).write_bytes(b'x' * size)
                if ro and k % ro == 0: os.chmod(q / ('f%04d.bin' % k), stat.S_IREAD)
        E.append(look(e))
    (kept / 'copy.txt').write_bytes(b'copy')
    m = ('sha256\tbytes\tcopies\tpath\tfrom\tequal\n%s\t4\t1\tcopy.txt\tx\tyes\n' % sha256(b'copy').hexdigest()).encode()
    (kept / 'MANIFEST.tsv').write_bytes(m)
    (w / 'words.txt').write_text('删', 'utf-8')
    (w / 'consts.json').write_text(json.dumps(dict(BASE=str(base), KEPT=str(kept), KEPT_SHA=sha256(m).hexdigest(), RECEIPT=str(w / 'RECEIPT.jsonl'), ENTRIES=E)), 'utf-8')
    return w
def lines(w):
    p = w / 'RECEIPT.jsonl'
    return [json.loads(x) for x in p.read_text('utf-8').splitlines()] if p.exists() else None
