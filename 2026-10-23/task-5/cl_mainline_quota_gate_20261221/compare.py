"""Check two released PC synthetic summary records and immutable code manifests.
Usage: python -B compare.py (after the serial and parallel summaries are complete).
"""
from pathlib import Path
import hashlib,json
root=Path(__file__).resolve().parents[1]
r=root/'cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5'
records=root/'cl1330_keyan10/records'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check(condition):
    if not condition:raise ValueError('summary or binding mismatch')
def check_tree(folder):
    d=r/folder
    manifest=d/'FILES.sha256'
    checks=manifest.read_text(encoding='utf-8-sig').splitlines()
    for row in checks:
        dig,name=row.split('  ')
        check('/' not in name and chr(92) not in name and sha(d/name)==dig)
    print(folder,len(checks),'ok',sha(manifest))
check_tree('retained107')
check_tree('parent_pc_r2')
def receipt(which):
    p=records/('s5_'+which+'_01.txt')
    lines=p.read_text(encoding='utf-8-sig').splitlines()
    check(lines[-1].startswith('{'))
    row=json.loads(lines[-1])
    check(row['groups']==107 and row['training']=='pending_control' and row['release'] is False)
    check(row['proof']==dict(oracle_agrees=True,faults_covered=True,cv_both=True))
    if which=='parallel':
        buckets=[(int(z[2]),int(z[3])) for z in (line.split() for line in lines) if z[:2]==['PC','draw']]
        check(len(buckets)==20 and sorted(buckets)==[(j,7 if not j else 12 if j<=3 else 4) for j in range(20)])
        check('four negative cases refused' in lines[-2])
    else:
        check('107 ' in lines[-2])
    print(which,sha(p),len(lines))
    return row,lines[-1].encode('utf-8')
s,raws=receipt('serial')
p,rawp=receipt('parallel')
check(set(s)==set(p))
for key in sorted(s):
    print(key,'MATCH' if s[key]==p[key] else 'DIFFERENT',s[key])
check(raws==rawp)
print('Same final JSON bytes; timings excluded. No claim on unrecorded tensors or production.')
