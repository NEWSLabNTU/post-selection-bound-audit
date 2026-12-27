"""fetch_code118_02.sh = 01 with the excludes before the names and tar's messages kept out of the stream."""
from pathlib import Path
S = Path(__file__).resolve().parents[1] / 'scripts'; s = (S / 'fetch_code118_01.sh').read_text(encoding='utf-8')
ex = " --exclude=__pycache__ --exclude='*.so' --exclude=build"; assert s.count(ex) == 1
s = s.replace(ex, '').replace('tar -cz -C', 'tar -cz' + ex + ' -C').replace(' | base64 -w 120', ' 2>/dev/null | base64 -w 120')
(S / 'fetch_code118_02.sh').open('xb').write(s.encode()); print('ok')
