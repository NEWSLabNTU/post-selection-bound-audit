"""Read only: the programs packed for 241 (b04 .. b12) against code/, rehearsal/, records/, watch/ of today. Prints names and verdicts."""
import base64, gzip, hashlib, io, re, sys, tarfile
from pathlib import Path
Q = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
H = lambda b: hashlib.sha256(b).hexdigest()
code = {p.relative_to(Q).as_posix(): H(p.read_bytes()) for p in (Q / 'code').rglob('*') if p.is_file() and '__pycache__' not in p.parts}
print('code files today', len(code))
for n in ('b04', 'b05', 'b06', 'b07', 'b08', 'b12'):
    t = (Q / 'site241' / ('x01_place_%s.sh' % n)).read_text('utf-8')
    k = re.search(r"<<'KIT'\n(.*?)\nKIT\n", t, re.S)[1]
    raw = gzip.decompress(base64.b64decode(k))
    with tarfile.open(fileobj=io.BytesIO(raw)) as f:
        there = {i.name: H(f.extractfile(i).read()) for i in f.getmembers()}
    c = {a: b for a, b in there.items() if a.startswith('code/')}
    other = {a for a in there if not a.startswith('code/')}
    print(n, 'files', len(there), 'code', len(c), 'code same as today:', c == code, 'differ:', sorted(a for a in set(c) | set(code) if c.get(a) != code.get(a)))
    print('    others that differ from today:', sorted(a for a in other if not (Q / a).exists() or H((Q / a).read_bytes()) != there[a]))
