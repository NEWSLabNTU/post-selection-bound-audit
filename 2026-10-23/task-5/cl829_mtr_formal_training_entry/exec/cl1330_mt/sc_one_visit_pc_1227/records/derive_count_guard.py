from pathlib import Path
import sys,hashlib,json,re,os
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
rec=home/'records'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

import difflib
for rel,h in [["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DECISION_MTR_PC_INSPECT_COUNT_20261227.txt","9cb4f5ae5bd03006ff31e988414aeb9d107354b3192d1b9f013f85876ed50e30"],["cl_mainline_coord_resume_20261226\\takeover\\DECISION_MTR_PC_INSPECT_COUNT_20261227.md","9f4f5212d04fd428e5803c273e9c3e6dbbe03595b5cb304b7026be5b671423bf"]]:
    raw=(root/rel).read_bytes()
    ck(rel,sha(raw),h)
claims=raw.decode('utf-8-sig').split(chr(96)*3+'claims\n')[1].split(chr(96)*3)[0].strip().splitlines()
ck('decision binding count',len(claims),15)
for item in claims:
    k,t,file,pin=item.split(' | ')
    ck(k+' '+file,sha((root/file[3:]).read_bytes()),pin)
base=rec/'live_visit_before.py'
old=base.read_bytes()
ck('source',sha(old),'c8c2857a95328d1196e3f6e0cfa7f6c108dba4219936b7b896746745fad29be2')
say('Reason: controlling decision lines 9-11. Object count required by accepted_pc.py L60-69. Preserve SID, ACL and physical checks; replace only line 53. All other bytes fixed.')
lines=old.splitlines(keepends=True)
needle=b"ck('owner, SID, ACL, physical directory',pc.inspect(pc.PRIVATE),None)"
ck('location',[i for i,l in enumerate(lines,1) if l.rstrip(b'\r\n')==needle],[53])
eol=lines[52][len(needle):]
patch=eol.join([b"paths=(pc.PRIVATE,)",b"inspected=pc.inspect(*paths)",b"ck('owner, SID, ACL, physical directory type',type(inspected) is int,True)",b"ck('owner, SID, ACL, physical directory count',inspected,len(paths))",b"ck('parent is a directory',pc.PRIVATE.is_dir(),True)"])+eol
new=old.replace(lines[52],patch,1)
ck('restore old from delta',sha(new.replace(patch,lines[52],1)),sha(old))
dest=rec/'verify_visit_parent.py'
diff=rec/'inspect_count.diff'
with diff.open('xb') as f:
    f.writelines(difflib.diff_bytes(difflib.unified_diff,lines,new.splitlines(keepends=True),base.name.encode(),dest.name.encode()))
with dest.open('xb') as f:f.write(new)
say(diff,sha(diff.read_bytes()))
say(diff.read_text(encoding='utf-8'))
ck('unchanged original',sha(base.read_bytes()),sha(old))
ck('new before',sha(dest.read_bytes()),sha(new))
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
