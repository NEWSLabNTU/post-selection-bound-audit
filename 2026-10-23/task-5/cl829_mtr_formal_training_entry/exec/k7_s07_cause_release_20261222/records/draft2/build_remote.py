"""Builds remote/launch_k7cause07.sh from the reviewed parts, so that the bytes sent are the bytes reviewed.  usage: build_remote.py OUT.sh"""
import hashlib
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PC = HERE.parents[1] / 'cl1330_nuplan_pc_20261222' / 'k7_cause_impl_pc01' / 'cause07.py'
sys.path.insert(0, str(HERE.parents[1] / 'eval_4090_118_20261212' / 'tools'))
DENY = re.compile(r"\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-smi\s+-(r|pm|c|lgc|pl)|nvidia-cuda-mps|rm|mv|docker)\b")     # the list of run118.py
OUT = Path(sys.argv[1])
text = lambda p: p.read_bytes().replace(b'\r\n', b'\n').decode('utf-8')
sha = lambda s: hashlib.sha256(s.encode('utf-8')).hexdigest()
cause, entry, run = text(PC), text(HERE / 'run_cause07.py'), text(HERE / 'run.sh')
assert sha(cause) == '8927ef2b4eacdbeff8549f5e945507fe3a838fe56ed86b9d2831e27b76cb8bf9'
body = text(HERE / 'launch_head.sh')
for name, s in (('cause07.py', cause), ('run_cause07.py', entry), ('run.sh', run)):
    mark = 'EOF_' + name.replace('.', '_')
    assert mark not in s and s.endswith('\n')
    body += "cat > %s <<'%s'\n%s%s\n" % (name, mark, s, mark)
body += "sha256sum -c <<'EOF_OWN'\n" + ''.join('%s  %s\n' % (sha(s), n) for n, s in (('cause07.py', cause), ('run_cause07.py', entry), ('run.sh', run))) + 'EOF_OWN\n'
body += text(HERE / 'launch_tail.sh')
assert body.startswith('nvidia-smi') and not DENY.search(body), DENY.search(body)
with OUT.open('xb') as f:
    f.write(body.encode('utf-8'))
print('BUILT', OUT.name, len(body), sha(body))
