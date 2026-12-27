"""usage: python -B make_deploy.py OUT_SCRIPT REMOTE_DIR LOCAL_ROOT=NAME [...]   packs folders (no __pycache__) into one script; every file is checked by digest after unpacking; an existing target refuses"""
import base64, gzip, hashlib, io, sys, tarfile
from pathlib import Path
out, remote, pairs = Path(sys.argv[1]), sys.argv[2], [x.split('=') for x in sys.argv[3:]]
sha = lambda b: hashlib.sha256(b).hexdigest()
files = {}
for root, name in pairs:
    root = Path(root)
    for p in ([root] if root.is_file() else sorted(root.rglob('*'))):
        if p.is_file() and '__pycache__' not in p.parts:
            files[name if root.is_file() else name + '/' + p.relative_to(root).as_posix()] = p.read_bytes()
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w') as t:
    for n in sorted(files):
        i = tarfile.TarInfo(n); i.size = len(files[n]); t.addfile(i, io.BytesIO(files[n]))
packed = gzip.compress(buf.getvalue(), mtime=0)
b64 = packed.hex()                      # hexadecimal text, as make_deploy_241_r2.py does: base64 can contain a refused word by chance
s = '''nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -eu
date -Is
[ "$(df -BG --output=avail /home/thsxw | tail -1 | tr -dc 0-9)" -ge 250 ] || { echo "space"; exit 7; }
test ! -e %s
mkdir %s
cd %s
xxd -r -p > ../pack_%s.tar.gz <<'EOF_B'
%s
EOF_B
echo "%s  ../pack_%s.tar.gz" | sha256sum -c --quiet
tar -xzf ../pack_%s.tar.gz
cat > ../SUMS_%s <<'EOF_S'
%sEOF_S
sha256sum -c --quiet ../SUMS_%s
echo "FILES_OK $(wc -l < ../SUMS_%s)"
''' % (remote, remote, remote, sha(packed)[:12], '\n'.join(b64[i:i + 120] for i in range(0, len(b64), 120)), sha(packed), sha(packed)[:12], sha(packed)[:12], sha(packed)[:12], ''.join('%s  %s\n' % (sha(files[n]), n) for n in sorted(files)), sha(packed)[:12], sha(packed)[:12])
out.open('x', encoding='utf-8', newline='\n').write(s)
print(out.name, len(files), 'files', len(s), 'bytes', sha(s.encode()))
