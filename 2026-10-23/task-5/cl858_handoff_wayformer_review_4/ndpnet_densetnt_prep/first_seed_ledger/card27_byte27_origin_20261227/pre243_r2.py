from pathlib import Path
import hashlib
o=Path(__file__).resolve().parent
t=o.parents[3]
d=t/'cl_mainline_coord_resume_20261226/takeover'
name='ORDER_CARD27_243_NDP_20261227'
md=d/(name+'.md')
claim=d/('CLAIMS_'+name+'.txt')
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def compare(tag,actual,expected):
    print(tag,'observed',actual,'expected',expected,flush=True)
    if actual!=expected:raise SystemExit(1)
def receipt(a,b):
    lines=b.read_text('utf-8-sig').splitlines()
    compare(b.name,lines[1],'draft sha256 after fill: '+sha(a))
    compare(b.name,lines[-1],'RESULT: PASS')
compare('order',sha(md),'7521fc1e11b070922f6acfb8cecfe58c1eb2e0c2825a102b9ed1f433f9f5ee3d')
compare('claims',sha(claim),'ca66f36aa6480f463134a2aec38d99bd0fa8628d33797ad836bfbbcf998de144')
receipt(md,claim)
refs={}
for line in md.read_text('utf-8-sig').splitlines():
    if ' | sha | ' in line or ' | exec | ' in line:
        key,kind,name,pin=line.split(' | ')
        path=t/name[3:]
        compare(key,sha(path),pin)
        refs[key]=path
compare('references',len(refs),25)
for x,y in [('C2011','C2012'),('C2081','C2082'),('C2094','C2095')]:receipt(refs[x],refs[y])
first=refs['C2164'].read_bytes()
lines=refs['C2165'].read_text('utf-8-sig').splitlines()
compare('first digest',lines[1],'draft sha256 after fill: '+sha(refs['C2164']))
compare('first decision',lines[-1],'RESULT: REFUSE')
compare('reason',lines[-2],'line 1: expectation without claim tag: '+first.decode('utf8').splitlines()[0])
compare('flags',lines[-3],'flags: 1')
compare('first claims',sum(b' | sha | ' in l for l in first.splitlines()),37)
compare('first matches',sum(l.endswith(' | MATCH') for l in lines),37)
compare('request binding',refs['C2160'],o/'CARD27_243.request.txt')
compare('admin audit',refs['C2163'].read_text('utf-8-sig').splitlines()[-1],'RESULT: PASS')
print('No slot. No site invocation. No access to SSH log entries.')
print('RESULT: PASS')

