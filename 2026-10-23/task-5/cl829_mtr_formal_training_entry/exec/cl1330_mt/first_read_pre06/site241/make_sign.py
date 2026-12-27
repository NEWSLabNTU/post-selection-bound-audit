"""The script that puts the signed correction paper at the path the candidate r4 names, and nothing else. It refuses to write over anything and makes no root folder of the read.
Usage: make_sign.py <candidate> <its sha256> <paper> <output script>"""
import base64, json, re, sys
from hashlib import sha256
from pathlib import Path, PurePosixPath
H = lambda b: sha256(b).hexdigest()
raw = Path(sys.argv[1]).read_bytes()
assert H(raw) == sys.argv[2]
d, paper = json.loads(raw), Path(sys.argv[3]).read_bytes()
at, pin = PurePosixPath(d['science_lock']['path']), d['science_lock']['sha256']
assert H(paper) == pin and at.name == Path(sys.argv[3]).name and at.parent == PurePosixPath('/home/thsxw/mtr_womd_first_read_run1/signed')
others = [d['registration'][k] for k in ('page', 'signature')]
text = '''nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -eu
umask 077
date "+%%F %%T"
[ "$(hostname)" = newslab-server-241 ]
df --output=avail -BG /home | tail -1
R=%s
S=%s
F=%s
for x in "$R" "$S"; do if [ -e "$x" ] || [ -L "$x" ]; then echo "there already: $x"; [ -d "$x" ] && [ ! -L "$x" ]; else mkdir -m 700 "$x"; echo "made: $x"; fi; done
echo "in the folders before:"; ls -la "$R" "$S"
[ ! -e "$F" ] && [ ! -L "$F" ]
set -C
base64 -d > "$F" <<'PAPER'
%sPAPER
sync "$F"
echo "%s  $F" | sha256sum -c -
stat -c '%%a %%U %%s %%n' "$R" "$S" "$F"
for x in %s; do if [ -e "$x" ]; then sha256sum "$x"; else echo "not there: $x"; fi; done
[ ! -e "$R/root" ] && echo "no root of the read"
date "+%%F %%T"
''' % (at.parent.parent, at.parent, at, base64.encodebytes(paper).decode(), pin, ' '.join(x['path'] for x in others))
assert not re.search(r'\b(sudo|su|kill|pkill|rm)\b', text)
with open(sys.argv[4], 'x', encoding='utf-8', newline='\n') as f:
    f.write(text)
print('paper', pin, len(paper), 'bytes ->', at)
