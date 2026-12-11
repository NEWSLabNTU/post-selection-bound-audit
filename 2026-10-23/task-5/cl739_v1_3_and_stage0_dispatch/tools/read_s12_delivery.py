"""Read only copied SSH stdout logs and the pre-run acceptance plan."""
import hashlib
import re
import sys
from pathlib import Path

root=Path(sys.argv[1])
logs=root/'fetch_final2'
plan=root/'ACCEPTANCE_PLAN_CL739_SUPP12.md'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(plan) in (root/'records/acceptance_plan_digest_s12.txt').read_text()
for digest,p in re.findall(r'^([a-f0-9]{64})  (.+)$',plan.read_text(encoding='utf8'),re.M):
    assert sha(root/p)==digest
print('all pinned digests matched after execution')
def lines(name):
    return (logs/name).read_text(encoding='utf8').splitlines()
def hits(name,pattern):
    return [(i,s) for i,s in enumerate(lines(name),1) if re.search(pattern,s)]
for n,pat in [('run_final.status',r'.'),('tests_supp11.log',r'^(Ran |OK$|FAILED|CHECK P33\.(r5|must_fail))'),
              ('faults.log',r'expected|^Ran |^OK$|^FAILED'),('launch.log',r'byte_equal|all reading values equal')]:
    if (logs/n).is_file():
        for i,s in hits(n,pat): print(n,i,s)
if len(sys.argv)>2:
    status=lines('run_final.status')
    assert status[-1].startswith('end ')
    assert any('tests_rc=0 ' in s for s in status) and any('faults_rc=0 ' in s for s in status)
    for k in ('P','G'):
        assert any('s12_final2b_'+k+'_rc=0 ' in s for s in status)
    for name,count in [('tests_supp11.log',30),('faults.log',2)]:
        assert hits(name,'^Ran '+str(count)+' tests in ') and hits(name,'^OK$')
    assert len(hits('launch.log','byte_equal True expected True'))==36
    assert len(hits('launch.log','all reading values equal True'))==2
    print('acceptance readback PASS')
