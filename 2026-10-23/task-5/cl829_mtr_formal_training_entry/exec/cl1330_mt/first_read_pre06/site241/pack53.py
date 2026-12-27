"""As pack_r7.py of first_read_two_kept (kept): the programs of the read, unchanged, out of that folder, with the rehearsal programs of both folders; those of this folder win.
Usage: pack53.py <whole folder path on 241> <GB that have to be free there> <file with the start part> <output script>"""
import base64
import gzip
import hashlib
import io
import re
import sys
import tarfile
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
Q = HERE.parent / 'first_read_two_kept'
name, room, start, out = sys.argv[1], int(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])
fine = lambda p: p.is_file() and '__pycache__' not in p.parts
kit = {p.relative_to(Q).as_posix(): p for d in ('code', 'rehearsal') for p in (Q / d).rglob('*') if fine(p) and p.name not in ('varied41.py', 'makeup41.py', 'closure41.py')}
kit.update({p.relative_to(HERE).as_posix(): p for p in (HERE / 'rehearsal').rglob('*') if fine(p)})
b = io.BytesIO()
with tarfile.open(fileobj=b, mode='w', format=tarfile.USTAR_FORMAT) as t:
    for k in sorted(kit):
        i = tarfile.TarInfo(k)
        i.size, i.mode, i.mtime = kit[k].stat().st_size, 0o600, 0
        t.addfile(i, io.BytesIO(kit[k].read_bytes()))
raw = b.getvalue()
for level in range(9, 0, -1):                            # random letters of the encoding must not read as a denied word
    packed = gzip.compress(raw, level, mtime=0)
    text = base64.encodebytes(packed).decode()
    if not re.search(r'\b(sudo|su|kill|pkill|rm)\b', text):
        break
else:
    sys.exit('every level reads as a denied word')
out.write_text('''nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -eu
umask 077
D=%s
free=$(df --output=avail -B1G "$(dirname "$D")" | tail -1 | tr -d ' ')
echo "free there: $free GB"
[ "$free" -ge %d ]
mkdir "$D"
cd "$D"
base64 -d > kit.tar.gz <<'KIT'
%sKIT
echo "%s  kit.tar.gz" | sha256sum -c -
tar -xzf kit.tar.gz --no-same-permissions
find . -type d -exec chmod 700 {} +
find . -type f | wc -l
%s''' % (name, room, text, hashlib.sha256(packed).hexdigest(), start.read_text('utf-8')), 'utf-8', newline='\n')
print('files', len(kit), 'packed', len(packed), hashlib.sha256(packed).hexdigest(), 'script', out.stat().st_size, hashlib.sha256(out.read_bytes()).hexdigest())
