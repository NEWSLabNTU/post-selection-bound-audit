from pathlib import Path
import hashlib
import tarfile
import re
import difflib
import ast

root = Path(__file__).resolve().parents[1]
def untar(path):
    with tarfile.open(root/path) as tar:
        return {m.name:tar.extractfile(m).read() for m in tar}
a,b = [untar('V1_3_PACKAGE_CL739_'+s+'.tar') for s in ('final','final2')]
expected = {'cl162/run_planted.py','cl162/s07_watchdog.py'}
def package_ok(x):
    return len(x)==49 and set(x)==set(a) and {k for k in a if a[k]!=x[k]}==expected
assert package_ok(b)
print('members', len(b),'expected 49; changed', sorted(k for k in a if a[k]!=b[k]),'expected',sorted(expected))
tree = root/'v1_3_final2/code'
assert {p.relative_to(tree).as_posix():p.read_bytes() for p in tree.rglob('*') if p.is_file()}==b
assert (root/'V1_3_FINAL2_FILE_SHA.txt').read_text().splitlines()==[hashlib.sha256(v).hexdigest()+'  '+k for k,v in b.items()]
for k in expected:
    ast.parse(b[k])
assert not package_ok(dict(b, **{'cl162/driver_planted.py':b['cl162/driver_planted.py']+b' '}))
print('tree and manifest match; third-file mutation rejected as expected')
old=(root/'FREEZE_RECORD_v1_3.md').read_bytes().decode().splitlines(True)
new=(root/'FREEZE_RECORD_v1_3_r2.md').read_bytes().decode().splitlines(True)
def outside_allowed(lines):
    i=next(i for i,s in enumerate(lines) if s.startswith('- **本记录'))
    j=next(i for i,s in enumerate(lines) if s.startswith('- 下面是候选'))
    k=next(i for i,s in enumerate(lines) if '到时限时' in s and i>j)
    z=next(i for i,s in enumerate(lines) if '看门狗以' in s and i>k)
    return [s for s in lines[:i]+lines[j:k]+lines[z:] if not s.startswith('3. **超时记录在组进程退出时已经存在') and not s.startswith('3. **r5 的正常存储回归证据')]
assert outside_allowed(old)==outside_allowed(new)
assert outside_allowed(old)!=outside_allowed(new+['x\n'])
print('freeze scope outside supersession, watchdog steps and timing heading equal; trailing mutation rejected')
