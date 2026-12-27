"""Static identity and diff audit. Does not load any target as code."""
import hashlib
import re
from pathlib import Path
s = Path(__file__).resolve().parents[1]
base = s.parent
root = base.parents[2]
assert root == Path.cwd()
request = base/'REVIEW_REQUEST_CL1164_MULTIOBJ_WOMD_LAUNCHER_R3.md'
receipt = request.with_name('CLAIMS_' + request.stem + '.txt')
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    return p.read_text(encoding='utf-8-sig')
def compare(key, obs, exp):
    print(f'{key} | expected {exp} | observed {obs} | {"MATCH" if obs == exp else "MISMATCH"}', flush=True)
    if obs != exp:
        raise SystemExit(1)
print('tool',sha(Path(__file__)))
compare('received', sha(request), '46689935c3a7f3393d11b7574a618da4524ab5be68ac1c0575ef4c7a12cfe618')
compare('receipt',read(receipt).splitlines()[1],'draft sha256 after fill: '+sha(request))
compare('receipt last',read(receipt).splitlines()[-1],'RESULT: PASS')
bindings = {}
for row in read(request).split(chr(96)*3+'claims\n')[1].split(chr(96)*3)[0].splitlines():
    k, kind, path, *args = row.split(' | ')
    if kind == 'nocode':
        continue
    assert path.startswith('T5\\') and not re.search('truth|sealed|confirmation|cl250_|cl[0-9]+s_|真值|封存|确认集',path,re.I)
    f = root / path[3:]
    bindings[k] = f
    if kind == 'sha':
        compare(k+' '+f.name,sha(f),args[0])
    else:
        assert kind == 'line'
        compare(k+' '+f.name+':'+args[0]+' '+args[1],args[1][10:-1] in read(f).splitlines()[int(args[0])-1],True)
compare('claims checked',len(bindings),37)
r2, r3 = base/'s01/stage_r2',s/'stage'
parts=re.split(r'^==== (.*)\n',read(bindings['C27']),flags=re.M)
compare('sections',parts[1::2],[bindings['C%02d'%i].name for i in range(1,8)])
def patch(name,a,b,rows):
    before,after=read(a).splitlines(),read(b).splitlines()
    pos=0
    rebuilt=[]
    i=2
    while i<len(rows):
        m=re.fullmatch(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@.*',rows[i])
        assert m,rows[i]
        begin,n,end,k=(int(x) if x is not None else 1 for x in m.groups())
        start=begin-int(n!=0)
        rebuilt.extend(before[pos:start])
        pos=start
        p=len(rebuilt)
        assert p==end-int(k!=0)
        i+=1
        while i<len(rows) and not rows[i].startswith('@@ '):
            row=rows[i]
            assert row and row[0] in ' +-'
            if row[0] in ' -':
                assert row[1:]==before[pos]
                pos+=1
            if row[0] in ' +':
                rebuilt.append(row[1:])
            i+=1
        assert pos==start+n and len(rebuilt)==p+k
    rebuilt.extend(before[pos:])
    compare(name+' reconstructed lines',rebuilt==after,True)
for name,body in zip(parts[1::2],parts[2::2]):
    a,b=r2/name,r3/name
    rows=body.splitlines()
    compare('R2 '+name,sha(a),rows[0].split()[1])
    compare('R3 '+name,sha(b),rows[1].split()[1])
    if len(rows)>2:
        patch(name,a,b,rows[2:])
    else:
        compare(name+' unchanged bytes',a.read_bytes()==b.read_bytes(),True)
for f in sorted((s/'records').glob('DIFF_*__*.txt')):
    first,second=read(f).splitlines()[:2]
    a,b=first[4:],second[4:]
    assert Path(a).name==a and Path(b).name==b and a.endswith(('.py','.sh')) and b.endswith(('.py','.sh'))
    patch(f.name,r2/'call_rehearsal.sh' if a=='r2_call_rehearsal.sh' else r3/a,r3/b,read(f).splitlines())
plan=read(s/'records/PLAN_SHA.txt').splitlines()
print('recorded plan timestamp',plan[0])
for row in plan[1:]:
    h,rel=row.split(' *')
    if rel in ('../ACCEPTANCE_PLAN_CL1164_R3.md','records/STAGE_SHA256.txt','check/test_shared_log_s05.py','check/check_s05.py'):
        compare(rel,sha(s/rel),h)
for i in range(1,17):
    f=bindings['C%02d'%i]
    h=[row.split()[0] for row in read(s/'records/STAGE_SHA256.txt').splitlines() if row.split()[1]==f.name]
    compare('stage '+f.name,h,[sha(f)])
for q in ('t_host.sh','call_t_tmux.sh','call_t_evfail.sh','wmo_evidence_fails.py','call_t_term.sh'):
    print('extra',q,sha(r3/q))
for f in (s/'records/PLAN_SHA.txt',s/'records/CALLER_TEXT_2_utf8.txt',receipt, s/'records/DIFF_call_formal.sh__call_rehearsal.sh.txt', s/'records/DIFF_shared_log.py__shared_log_rehearsal.py.txt'):
    print('reference',f.name,sha(f))
print('RESULT: PASS')
