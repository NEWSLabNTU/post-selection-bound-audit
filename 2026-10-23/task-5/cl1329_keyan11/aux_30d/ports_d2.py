from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name+' bound',hashlib.sha256(b).hexdigest()==h,True)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "8275": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/HANDOFF_AB_Q7_r2.md",
  "bd51a318a296693c18ec722f212ca0d41aaa164be004626c0046837d16ce5936"
 ],
 "8277": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/step_q7/HANDOFF_A04_29Q7.md",
  "9ea34013d067bc965d869410a2b979319653b461bc471524d47a8b84c97c6dd7"
 ],
 "8281": [
  "cl_mainline_coord_resume_20261226/takeover/AUX_NEXT_29Q7.md",
  "9db761439fcf47f4a6c25e135e0c031294374426a0d6af38b0020c03a0c6ea41"
 ],
 "8283": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_A24_29M.md",
  "2215d352981dd56acc08794e5ec4203ce599861f6a221383a6ed15f87d016d27"
 ],
 "8285": [
  "cl_mainline_coord_resume_20261226/takeover/records/AUX_QUEUE_29Q8.tsv",
  "c25c3b6e7e03df20e8e85a5a2bde90356fa680f32f3c0c34a2f99ed071441d7d"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])

import re
def clean(s):
    return re.sub(r'(?i)\b[a-f0-9]{24,}\b|(?:[A-Za-z]:[\\/]|/(?:home|mnt|root|opt|srv|var|tmp|scratch|data)/)\S+|(?:[a-z0-9_.\-]+[\\/]){3,}[\w./\\\-]+','<held>',s)
def cites(doc):
    return {int(v[0][1:]):[v[2].replace(chr(92),'/').removeprefix('T5/'),v[3]] for l in doc if ' | sha | ' in l and l.startswith('C') for v in [l.split(' | ')]}
def install(i,pair):
    ref[str(i)]=pair
    print('bind',i,pair[0],pair[1])
def desc(i,doc,show=lambda s:True):
    for n,l in enumerate(doc,1):
        if l.startswith(chr(96)*3+'claims'):break
        if l and show(l):print('note',i,n,clean(l))
    print('pointers',i,[(k,Path(p).name) for k,(p,h) in cites(doc).items() if p.endswith(('.md','.py','.tsv','.sh','.ps1'))])

refs={i:cites(raw(i)) for i in (8275,8277,8281,8283)}
for k in (7706,7707,7820,7821,7822,7823,7824,7825,7826):install(k,refs[8281][k])
for k in (5117,5119):install(k,refs[8283][k])
for k in (10,11,16,21,22,23,24,25,26,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,48,49):install(8500+k,refs[8277][k])
for k in (5,7,18,19,21,28):install(8600+k,refs[8275][k])
for a,b in [(8510,7826),(8605,7820),(8607,7824)]:
    ck('same handoff '+str(a),ref[str(a)]==ref[str(b)],True)
for k in (7706,7822):
    a=verified(k,k+1)
    desc(k,a,lambda l:any(x in l for x in ('A04','A24','A25','NDP','接入','原岗','same','order','prior','score','grant','usage','embedded')))
for k in (8549,8510,8628):
    for n,l in enumerate(raw(k),1):print('table',k,n,clean(l))
here=T/'cl1329_keyan11/aux_29m_a24'
print('existing authorized handoff names, no recursion or member read',here.is_dir())
if here.is_dir():
    for mask in ['HANDOFF*.md','CLAIMS_HANDOFF*.txt']:
        for p in here.glob(mask):print('known document',p.name)
print('RESULT: PASS')
