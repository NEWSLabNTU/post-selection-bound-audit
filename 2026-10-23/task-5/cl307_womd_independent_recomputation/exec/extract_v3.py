"""CL307 validated extraction of the bound CL298 v3 archive (runs on 241 before anything else uses it).

  python -I -B extract_v3.py ARCHIVE LIST DEST
Checks: archive SHA-256 = line 1 of LIST (= SHA256SUMS_CL298.txt:124-125 / deploy_v3.tar.sha256); the member set equals
exactly LIST lines 2-29 (relative names, no absolute path, no '..', regular files only); every extracted member's digest
equals its line; config_c.json's embedded bound_code_sha256 equals the extracted files.  DEST must not exist.
"""
import hashlib
import io
import json
import os
import sys
import tarfile


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def main(argv):
    arc, lst, dest = argv[1], argv[2], argv[3]
    lines = [ln.split() for ln in open(lst, encoding='utf-8').read().splitlines() if ln.strip()]
    if len(lines) != 29 or lines[0][1] != 'deploy_v3.tar':
        raise SystemExit('LIST layout')
    raw = open(arc, 'rb').read()
    if sha_bytes(raw) != lines[0][0]:
        raise SystemExit('archive digest')
    want = {name: h for h, name in lines[1:]}
    if os.path.exists(dest):
        raise SystemExit('dest exists')
    with tarfile.open(fileobj=io.BytesIO(raw), mode='r:') as t:
        members = t.getmembers()
        names = [m.name for m in members]
        if sorted(names) != sorted(want) or len(set(names)) != len(names):
            raise SystemExit('member set')
        for m in members:
            if m.name.startswith('/') or '..' in m.name.split('/') or not m.isreg():
                raise SystemExit('member type or name: %s' % m.name)
        os.makedirs(dest)
        out = {}
        for m in members:
            data = t.extractfile(m).read()
            if sha_bytes(data) != want[m.name]:
                raise SystemExit('member digest: %s' % m.name)
            p = os.path.join(dest, m.name)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p, 'xb') as f:
                f.write(data)
            os.chmod(p, 0o444)
            out[m.name] = want[m.name]
    cfg = json.load(open(os.path.join(dest, 'config_c.json'), encoding='utf-8'))
    for f, h in cfg['bound_code_sha256'].items():
        if out.get(f) != h:
            raise SystemExit('config_c.json embedded digest differs: %s' % f)
    print('CL307-EXTRACT ok members=%d archive=%s' % (len(out), lines[0][0]))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
