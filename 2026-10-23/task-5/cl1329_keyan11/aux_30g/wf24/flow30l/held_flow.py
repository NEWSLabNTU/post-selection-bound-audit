from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[3]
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
 "8800": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/step_30g/a24_live/HANDOFF_AB_A24_ROOTS_241_r2.md",
  "49021091a05d290fd6014620166488f78410745cc088c0c3b058205c4973ba85"
 ],
 "8801": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/step_30g/a24_live/CLAIMS_HANDOFF_AB_A24_ROOTS_241_r2.txt",
  "deb3155462196b119d799ec722179080ff9e8e4fc77b917e32437ca7dc37ef8e"
 ],
 "9018": [
  "cl1329_keyan11/aux_29l_site/records/HANDOFF_ND01.md",
  "1f8107ecc3b963399d1abdc319ce4eb4d8e6db0e67a46c28e186e357b443e96d"
 ],
 "9019": [
  "cl1329_keyan11/aux_29l_site/records/CLAIMS_HANDOFF_ND01.txt",
  "3392b579dd096a50c6cc60a591fbc7ac1ca4c38794a65e27835b6424d3fbec10"
 ],
 "9020": [
  "cl1329_keyan11/aux_29l_site/HANDOFF_AB01_29M.md",
  "73b64c5bfc107c5ea7b4e69a5152be2b12e1754aa21d749a6552b148e4ff19b8"
 ],
 "9021": [
  "cl1329_keyan11/aux_29l_site/CLAIMS_HANDOFF_AB01_29M.txt",
  "c84992ebdca9c3ce34e3809fa8ef857c5e7749089cb1830d1fedd38fda4f1006"
 ],
 "9034": [
  "cl1329_keyan11/aux_30g/records/authority_g.txt",
  "1f2d7f45970be38416fd6388ba6b226c149bcf36b73b30c87ab7f62456359fa8"
 ],
 "9040": [
  "cl_mainline_coord_resume_20261226/takeover/W06_A24_SCOPE_30K.md",
  "de6a79293f3f1634d5f86fba0830c895df00d1ebcc802978dd4d9b43c19b2286"
 ],
 "9041": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_W06_A24_SCOPE_30K.txt",
  "a678119637d77796246dbcb543d766fb2cdc8c61f7ab816d9350a48ef04d8bb9"
 ],
 "9048": [
  "cl1329_keyan11/aux_30g/records/edges_g.txt",
  "fd3a5f0af8572d9dc2cdee748b04549614b3721b305614a482ac736a05185d7c"
 ],
 "9103": [
  "cl_mainline_coord_resume_20261226/takeover/A24_AB_STAGE_30L.md",
  "7ebdf384b4fffeea7be6618c5637ee37ddae34c6ad34c2313efdcfece8aa4f64"
 ],
 "9104": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_A24_AB_STAGE_30L.txt",
  "cdfc9128eb64ee6b6c310b6a381ede6672c3485b52ec8eab2eec4e14aaccbccb"
 ],
 "9242": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/step_30g/a24_live/AUTHORITY_AB_A24_30G_FORMAT.md",
  "d7d86a416e83b30ee883f8a4df95947a9477dadd5460634fad142f70a49f70b4"
 ],
 "9244": [
  "cl1329_keyan11/aux_30g/wf24/records/axis_format24.txt",
  "42618eb544c0089a2e6e1054b495c5b6a7f5aa4a42b9887fc08b195b11e0d666"
 ],
 "9900": [
  "cl_mainline_coord_resume_20261226/takeover/FLOW_30L.md",
  "4f68d808712822068083207e943212fd908748fa18666577cc453619020dac99"
 ],
 "9901": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_FLOW_30L.txt",
  "551033bbd03dc977788f211898d04825860edbea4e8346c5f9c07fd00dd2ad47"
 ],
 "9903": [
  "cl1329_keyan11/aux_30g/wf24/flow30l/records/zero_flow.txt",
  "d6154e27a2d911b2397a8aff4ba6ffd1d71116ad1a9f7d3bc81f7f3bbeefab14"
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

def local(i,p):
    ck('named '+p.name,p.is_file(),True)
    install(i,[p.relative_to(T).as_posix(),hashlib.sha256(p.read_bytes()).hexdigest()])
def line(i,n,l):print('line',i,n,clean(l)[:390])
def view(i,pattern='',start=1,stop=5000):
    for n,l in enumerate(raw(i),1):
        if n>=start and n<=stop and l.strip() and re.search(pattern,l):line(i,n,l)


d=verified(9900,9901)
ck('original step',raw(9903)[-1],'exit observed 0 expected 0')
for n in (9040,9041,8800,8801,9103,9104):
    ck('item 3 admin '+str(n),cites(d)[n]==ref[str(n)],True)
def excerpt(i,n,l):
    if re.search(r'12808|共同轴|原轴|original-common-axis|受托保管|科研十一|轴原|轴的|轴承诺|上游轴|axis|本岗.*轴',l,re.I):
        print('source',i,n,re.sub(r'\S*[/\\]\S*','<held>',clean(l))[:510])
for i in (8800,9103):
    doc=verified(i,i+1)
    for n,l in enumerate(doc,1):
        if l.startswith(chr(96)*3+'claims'):break
        excerpt(i,n,l)
for i in (9018,9020):
    t=verified(i,i+1)
    for n in ((22,26) if i==9018 else (20,24)):
        l=t[n-1]
        print('reference',i,n,re.sub(r'\S*[/\\]\S*','<held>',clean(l))[:310])
for i in [9034,9048,9244]:
    lines=raw(i)
    ck('archived exit '+str(i),lines[-1],'exit observed 0 expected 0')
    for n,l in enumerate(lines,1):
        if re.search('^note 9242 11 |^line 8706 29[4-7] |^note 90(18 22|20 20) ',l):
            print('existing',i,n,re.sub(r'\S*[/\\]\S*','<held>',clean(l))[:270])
print('Administrative handoffs only. No inspection of receipts in the protected domain, control roots, inputs, logs or remote state.')
print('RESULT: PASS')
