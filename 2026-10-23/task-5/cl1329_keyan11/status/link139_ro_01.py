"""PC, research 11, 2026-12-22. Copy of the transport part of cl1312_139/link.py for my own read-only scripts on 139:
authenticated SSH, script on stdin, stdout and stderr kept in my folder with exclusive create, never removes or overwrites.
Usage: python -I -B link139_ro_01.py <script.sh> <alnum tag>"""
import datetime, hashlib, json, subprocess, sys
from pathlib import Path

src, tag = Path(sys.argv[1]).resolve(), sys.argv[2]
assert tag.isalnum()
out = Path(__file__).resolve().parent / 'link139'
out.mkdir(exist_ok=True)
def stamp(): return datetime.datetime.now().astimezone().isoformat()
def sha(b): return hashlib.sha256(b).hexdigest()
body = src.read_bytes()
p = out / (tag + '_139')
with p.with_suffix('.out').open('xb') as of, p.with_suffix('.err').open('xb') as ef:
    start = stamp()
    r = subprocess.run(['ssh', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes', '-o', 'ConnectTimeout=18', '-o', 'UpdateHostKeys=no',
                        '-o', 'ServerAliveInterval=15', 'thsxw@10.4.42.139', 'bash --noprofile --norc -s'], input=body, stdout=of, stderr=ef, timeout=120)
res = dict(script=str(src), host='139', start=start, end=stamp(), rc=r.returncode, request=sha(body),
           stdout=sha(p.with_suffix('.out').read_bytes()), stderr=sha(p.with_suffix('.err').read_bytes()))
with p.with_suffix('.json').open('x') as f:
    json.dump(res, f, sort_keys=True)
print(p.with_suffix('.out').read_text('utf-8', 'backslashreplace'))
print(p.with_suffix('.err').read_text('utf-8', 'backslashreplace'))
print(res)
sys.exit(r.returncode)
