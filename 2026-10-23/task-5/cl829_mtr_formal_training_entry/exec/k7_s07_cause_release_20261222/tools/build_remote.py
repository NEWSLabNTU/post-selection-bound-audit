"""Builds the script that is sent from the reviewed parts, so that the bytes sent are the bytes reviewed.  usage: build_remote.py OUT.sh"""
import hashlib
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EX = HERE.parents[1]
DENY = re.compile(r"\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-smi\s+-(r|pm|c|lgc|pl)|nvidia-cuda-mps|rm|mv|docker)\b")     # the list of run118.py
OUT = Path(sys.argv[1])
text = lambda p: p.read_bytes().replace(b'\r\n', b'\n').decode('utf-8')
sha = lambda s: hashlib.sha256(s.encode('utf-8')).hexdigest()
new = {'cause07.py': text(EX / 'cl1330_nuplan_pc_20261222/k7_cause_impl_pc01/cause07.py'), 'run_cause07.py': text(HERE / 'run_cause07.py'), 'run.sh': text(HERE / 'run.sh')}
assert sha(new['cause07.py']) == '8927ef2b4eacdbeff8549f5e945507fe3a838fe56ed86b9d2831e27b76cb8bf9'
old = {n: text(EX / 'eval_4090_production_20261212/tools' / n) for n in ('diag_float64_r3.py', 'diag_map_selection_r2.py', 'judge_float64_r2.py')}
body = text(HERE / 'launch.tpl.sh')
for n, s in old.items():
    assert '%s  $P/diag_64k7/%s\n' % (sha(s), n) in body, n
files = ''
for n, s in new.items():
    mark = 'EOF_' + n.replace('.', '_')
    assert mark not in s and s.endswith('\n')
    files += "cat > %s <<'%s'\n%s%s\n" % (n, mark, s, mark)
own = ''.join('%s  %s\n' % (sha(s), n) for n, s in dict(old, **new).items())
for mark, s in (('@OWN@\n', own), ('@FILES@\n', files)):
    assert body.count(mark) == 1
    body = body.replace(mark, s)
assert body.startswith('nvidia-smi') and not DENY.search(body), DENY.search(body)
with OUT.open('xb') as f:
    f.write(body.encode('utf-8'))
print('BUILT', OUT.name, len(body), sha(body))
