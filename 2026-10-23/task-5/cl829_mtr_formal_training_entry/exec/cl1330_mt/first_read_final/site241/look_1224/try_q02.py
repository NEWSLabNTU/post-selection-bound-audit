"""q02_look.py on made-up files below a new folder: as it should be, and with one thing wrong each time. No label, no server."""
import hashlib, json, os, subprocess, sys, time
from pathlib import Path
here = Path(__file__).resolve().parent
base = Path(sys.argv[1]); base.mkdir()
CODE = here.parents[1] / 'code'
def make(name, wrong):
    d = base / name; root = d / 'converted'; paths = []
    for i in range(6):
        p = root / ('%05d' % (i % 2)) / ('sd_%d.pkl' % i)
        p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(b'x' * (100 + i)); paths.append(p)
    ann = d / 'ann.tfrecord'; ann.write_bytes(b'y' * 50)
    old = time.time() - 86400 * 30
    for p in paths + [ann]: os.utime(p, (old, old))
    if wrong == 'absent': paths[3] = root / '00000' / 'gone.pkl'
    if wrong == 'empty': paths[2].write_bytes(b''); os.utime(paths[2], (old, old))
    b = d / 'RELEASE.json'
    b.write_text(json.dumps(dict(locators={str(i): dict(path=p.as_posix(), sha256='0' * 64, scenario_id=str(i), sdc_id=1) for i, p in enumerate(paths)}, annotations=dict(path=ann.as_posix()))))
    if wrong == 'newer': os.utime(paths[1], (time.time() + 60, time.time() + 60))
    pin = hashlib.sha256(b.read_bytes()).hexdigest() if wrong != 'pin' else '0' * 64
    x = subprocess.run([sys.executable, '-B', '-s', '-X', 'utf8', str(here / 'q02_look.py'), str(b), pin, root.as_posix(), str(CODE)], capture_output=True, text=True, encoding='utf-8')
    return x.returncode, x.stdout, x.stderr
want = {'right': ["'plain file': 6", "contents changed after the bindings were written': 0", 'as pinned: True'], 'absent': ["'not there: FileNotFoundError': 1", "'plain file': 5"],
        'empty': ["'EMPTY': 1"], 'newer': ["contents changed after the bindings were written': 1"], 'pin': ['as pinned: False']}
bad = 0
for k, ws in want.items():
    rc, out, err = make(k, k)
    for w in ws:
        ok = rc == 0 and w in out; bad += not ok
        print('%-7s rc %d expected %-62s %s' % (k, rc, w, 'seen' if ok else 'NOT SEEN'))
    if k == 'right' or rc: print(out, err)
print('RESULT', 'bad', bad); sys.exit(bad > 0)
