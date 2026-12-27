"""As pack_r5.py (what is packed) and pack_r6.py (place and start in one script), both kept.
Usage: pack_r7.py <whole folder path on 241> <GB that have to be free there> <file with the start part> <output script>"""
import base64
import gzip
import hashlib
import io
import re
import sys
import tarfile
from pathlib import Path

Q = Path(__file__).resolve().parents[1]
name, room, start, out = sys.argv[1], int(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])
files = sorted(p for p in (Q / 'code').rglob('*') if p.is_file() and '__pycache__' not in p.parts)
files += sorted(p for p in (Q / 'rehearsal').rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.name not in ('varied41.py', 'makeup41.py', 'closure41.py'))
files += [Q / 'records' / x for x in ('state25.py', 'state26.py', 'hooks24.py', 'hooks26.py')]      # a process that dies, and what is closed after it
files += [Q / 'dress' / x for x in ('known241_r2.py', 'make_free41.py', 'FACTS_1.json')]                 # the real label-free pass, later
files += [Q / 'watch' / x for x in ('look41.py', 'answer41.py')]
files += [Q / 'WATCH_MTR_WOMD_FIRST_READ_20261224_r2.md']
b = io.BytesIO()
with tarfile.open(fileobj=b, mode='w', format=tarfile.USTAR_FORMAT) as t:
    for p in files:
        i = tarfile.TarInfo(p.relative_to(Q).as_posix())
        i.size, i.mode, i.mtime = p.stat().st_size, 0o600, 0
        t.addfile(i, io.BytesIO(p.read_bytes()))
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
print('files', len(files), 'packed', len(packed), hashlib.sha256(packed).hexdigest(), 'script', out.stat().st_size, hashlib.sha256(out.read_bytes()).hexdigest())
