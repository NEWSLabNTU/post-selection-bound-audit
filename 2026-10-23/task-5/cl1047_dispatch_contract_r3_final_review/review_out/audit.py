"""CL1047 static review. No imports from any reviewed program. Run from T5 with python -B -X utf8."""
import re, hashlib, itertools, json
from pathlib import Path
from decimal import Decimal
out=Path(__file__).resolve().parent.relative_to(Path.cwd())
d=out.parent/'DISPATCH_CL1047_CONTRACT_R3_FINAL_REVIEW_r2.md'
def read(p): return p.read_text(encoding='utf-8-sig').splitlines()
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def emit(key,expected,observed): print(key,' EXPECT=',expected,' OBS=',observed)
def require(k,e,x):
    emit(k,e,x)
    if e!=x: raise SystemExit('STOP '+k)
def claims(p):
    return [[s.replace(r'\|','|').strip() for s in re.split(r'(?<!\\)\|',l)] for l in read(p) if re.match(r'^C\d+ \|',l)]
def rel(s): return Path(s[3:])
def receipt(p,r):
    a=read(r)
    require(str(r),'RESULT: PASS',a[-1])
    require(str(p),sha(p),a[1].split()[-1])
receipt(d,d.with_name('CLAIMS_'+d.stem+'.txt'))
require('received','73452e324d49dea0b34f0b7ac9d195aea790777b990e9d6f1d48f44ef16b585f',sha(d))
allow=[rel(t.split('|')[2].strip()) for t in read(d) if t.startswith('READ ')]
def ok(p):
    return '..' not in p.parts and not p.is_absolute() and any(p==a or a in p.parents for a in allow) and not re.search('truth|sealed|confirmation|真值|封存',str(p),re.I)
def verify(k,t,f,*v):
    p=rel(f)
    if not ok(p): print('UNREAD',k,f);return False
    if t=='sha': require(k+' '+str(p),v[0],sha(p))
    elif t in ('ruling','line'):
        x=read(p)[int(v[0])-1]
        want=v[1][10:-1]
        emit(k+' '+str(p)+':'+v[0],want,x)
        if want not in x: raise SystemExit('STOP '+k)
    elif t=='output': require(k,int(v[1].split()[-1]),sum(bool(re.search(v[0][6:],l)) for l in read(p)))
    elif t=='value':
        x=read(p)[int(v[0])-1]
        match=re.findall(v[1],x)
        emit(k+' '+str(p)+':'+v[0],v[2],(match,x))
        require(k,Decimal(v[2].rstrip('%')),Decimal(match[0])*(Decimal(v[5]) if len(v)>5 else 1))
    return True
files={'DIS':d}
for row in claims(d):
    if not verify(*row): raise SystemExit('scope')
    files[row[0]]=rel(row[2])
m,r=files['C01'],files['C04']
receipt(m,files['C02'])
rr=r.with_name('CLAIMS_'+r.stem+'_2.txt')
receipt(r,rr)
for p in (m,r):
    original=claims(p)
    done=[verify(*row) for row in original]
    print('COVERAGE',p.name,len(done),sum(done),'unread',len(done)-sum(done))
    for i,l in enumerate(read(p),1):
        if l.startswith(chr(96)*3+'claims'): break
        if l.strip(): emit(p.name+':'+str(i),re.findall(r'\[(C\d+)\]',l),l)
names={q[0]:rel(q[2]) for q in claims(m)}
w=names['C19'].parent
for name in 'joint_main step1a items18 noise preflight receipts release seed_main wrappers common readings scoring arms item12'.split(): files[name]=w/(name+'.py')
for k,b in [('base','00'),('policy','15'),('PS','41'),('IS','43'),('AM','44'),('P','55'),('noiseReg','59'),('cost','70'),('pred','13'),('ndp','10'),('dense','11'),('nms','12')]: files[k]=names['C'+b]
files.update(M=m,R=r,A=files['C14'],NA=files['noiseReg'].with_name('NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md'),NB=files['noiseReg'].with_name('NOISE_CONTROLS_REGISTRATION_ADDENDUM_02_ERRATUM.md'),NC=Path('cl337_noise_addendum03/NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md'),actions=files['pred'].with_name('shared_actions.py'),RR=rr)
for nm in ['commit_gate.py','review_rules.py','README_v6.md']:
    fp=Path('cl958_reviewer_tools_v6/r3')/nm
    expected=next(l for l in read(Path('cl635_skills_release_active/ENVIRONMENT.md')) if l.startswith('- Reviewer tools v6'))
    require(nm,True,sha(fp) in expected)
for key in ('NA','NB','NC'): require(key+' A04:207',True,sha(files[key]) in read(files['A'])[206])
def line(k,i): return read(files[k])[i-1]
def evidence(k,goal,refs):
    for z in refs.split():
        f,ns=z.split(':')
        for a in ns.split(','):
            q=list(map(int,a.split('-')))
            for i in range(q[0],q[-1]+1): emit(k+' '+f+':'+str(i),goal,line(f,i))
evidence('S0','dispatch premises and raw rulings','C06:3,5 C07:5 C08:5,12,16,18 C09:45-49,71-77 C10:39-46 C13:35-43')
evidence('P','native path, score law and feature scope','base:10,20,22-25,29-34 pred:61-62,106-109 actions:3-12 ndp:89 dense:605 nms:1003 M:25-31,37-41,77 policy:92,103-111,124-128,147-154')
evidence('D','registered residual, tuning, endpoints, controls and exclusion sets','M:42-49,55-64,70-73,115,118-119 A:305-310,318-327,331-339,343,347-363,366-377,383,388-397,400,403-411,413-423,429-434,442-448,454-458,529,541 items18:187,228')
evidence('K','registered streams, alignment, CV, cost, projection and fallback','noiseReg:28-33,39-49,53-56,92 NA:15-22,43 A:207,209-214,321,557-559,564,572-574 P:22,45,60-65,74,96-105 M:71,74-75,83-86,88,91-92,101-104 PS:65-72,76,82,86-90,123,128,144-153 IS:25 AM:28-41,138 item12:71-95 common:13-19 C05:56,59,69-70,90 cost:2-5')
evidence('A1','main joint before noise and sufficient retained scalars','M:56-58,62,73,101,117 R:11,13 A:214,388-389,400,557 joint_main:25-29,53-54,66-68,175,185-187,207-217,231,234,256-261,275-276,284-290 arms:122-133 readings:171-182 step1a:149-156')
evidence('A2','K31 shape/count and valid native scores through post-access consumers','M:26,30-31,71,116,118 R:9,11-12 preflight:59,64-66,131-135 seed_main:144-150,169,173,224-225,232-233 wrappers:20,67-68 scoring:55-57 receipts:425-436 noise:285-287,355-359 items18:80')
evidence('A3','independent releases, pre-access scope and keyed identity','M:101-104,119 R:11-14 release:225-232,253 noise:35-37,153-154,333-334,379-380 A:210,220,234,557-559,564,574')
evidence('A4','display all registered descriptive quantities by amplitude with original U32 on final support','R:12-13 M:71,102-104 A:212,254,406-409 noiseReg:43-49,92 readings:388,406-424 noise:329,363-365,423-442')
evidence('A5','no local interpretation after integrity failure; distinguish known missing and ordinary source','M:73,104 R:12-13 A:216-234,262,280-282,394-395 step1a:140,159,162,173-183,195-196 readings:329-335,547-564')
evidence('A6','K31 literal and W-state priority','M:61,71,85-86 A:244,248,252,413-423,448 readings:29-33,82-86,255-256,522-530')
evidence('B','usable seed numbers, no unauthorized stage bypass','M:59,62,103-104 R:12-14 A:234,236,254,262-263,390-395,407,559,564 C10:40-46 C08:5,18 step1a:3-5,140,159,196 readings:409-410,508-509,547-548')
for i in (85,86):
    ref=line('A',244 if i==85 else 248)[5:].replace('14L','31L').replace('√14','√31')
    actual=re.sub(r'<!--.*?-->|</?pre>|\[C\d+\]','',line('M',i)).strip()
    emit('A6 literal '+str(i),ref.strip(),actual)
def nums(s): return [int(x) for x in re.findall(r'\d+',s)]
main,s0,dels,R,O=nums(line('cost',2).replace('S0','S'))
cap,L=nums(line('P',74).split('全为 ')[-1])[:2]
for k,v in [('main',s0+dels+R+O),('positive N2',s0+dels+R),('T3',2*R+2*(s0+dels+R)),('T4',6*R)]:
    emit(k,v,' / '.join(x for x in (line('cost',2),line('M',71),line('M',102)) if f'{v:,}' in x or str(v) in x))
    if k in ('T3','T4'):emit(k+' ratio',format(v/main,'.4f'),line('M',102))
for L in (32,33):
    a=sum(j%L<32 for j in range(cap*L))
    b=sum(j<448 for j in range(cap*L))
    emit('A2 L='+str(L),(cap*32,cap*32),('legacy N1,N1b',a,b,'legacy guard',a==448,b==448))
emit('A2 N1b U vectors',cap*R,14*R)
emit('A2 L=1 R rows',cap,14)
emit('A2 synthetic six equal sigmoid scores','first slot, valid native scores',('legacy sum',sum([0.5]*6),'accept',abs(3-1)<=1e-6))
emit('A1 main dependency','zero eps products',[s for i in (28,29) for s in re.findall("'(eps[^']+)'",line('joint_main',i))])
emit('A3 pre-read inventory','main 0, T3 12, T4 up to 18 blocks',line('release',232))
emit('A4 hypothetical one L>=32 window invalid',1121-1,'fixed 1121 if used as final')
emit('A5 one bad join','all retest sentences withheld',line('readings',557))
emit('A6 competing predicates d=10 delta=10 band=[3,9]','A first',dict(A=3>0 and 10>=10,C=3>0 and 9<10))
for n in (3,2,1,0):
    emit('B1 all releases otherwise ready; passers='+str(n),'no failed-seed access; two incoming for full transfer',dict(main=3,noise=n,curve=n,incoming=max(0,n-1),readings=n==3))
for seal,named,done,curve in [(False,False,False,True),(True,False,False,True),(True,True,True,True),(True,True,True,False)]:
    emit('B2 '+str((seal,named,done,curve)),'same-seed T3 success before T4; other gates presumed satisfied',dict(T3_ready=seal and named,T4_ready=seal and named and done and curve))
for k,p in files.items():print('SOURCE',k,str(p),sha(p))
print('END CL1047')
