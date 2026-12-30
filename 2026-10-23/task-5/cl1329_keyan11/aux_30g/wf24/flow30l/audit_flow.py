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
 "3295": [
  "cl958_reviewer_tools_v6/r3/commit_gate.py",
  "784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb"
 ],
 "3296": [
  "cl958_reviewer_tools_v6/r3/review_rules.py",
  "1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505"
 ],
 "3479": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/pages_j.js",
  "ce062d64553d196601fd1d8e482a0edc04ab4e174a18e28f71d366787d8c791d"
 ],
 "7012": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "7013": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "8283": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_A24_29M.md",
  "2215d352981dd56acc08794e5ec4203ce599861f6a221383a6ed15f87d016d27"
 ],
 "8284": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_A24_29M.txt",
  "48fbedf4fba0b85f6bf272e79822a31501813c034225a775cea36aa6e22ad7d4"
 ],
 "8706": [
  "cl1329_keyan11/aux_29l_site/site_nd_v2.py",
  "2bd922c8dde0dc2af86d9ff6d24bfb37742456415c5a72a24eb477cfa74b4eb0"
 ],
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
 "9075": [
  "cl1329_keyan11/aux_30g/HANDOFF_30G.md",
  "9454234e40fac493d634f1a6d3c6d9744c4ea6758cd9dd11de0276d9412c3f77"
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
 "9243": [
  "cl1329_keyan11/aux_30g/wf24/axis_format24.py",
  "e26d76daa925f529295488d72eb9b6bde08ebdefe8800bd63daac82831b395b8"
 ],
 "9244": [
  "cl1329_keyan11/aux_30g/wf24/records/axis_format24.txt",
  "42618eb544c0089a2e6e1054b495c5b6a7f5aa4a42b9887fc08b195b11e0d666"
 ],
 "9248": [
  "cl1329_keyan11/aux_30g/wf24/holders_w24.py",
  "cbe76d5fa8fa89ee004c4b6db6eea77c1b8bb39346b76da16f0d39558aa05157"
 ],
 "9249": [
  "cl1329_keyan11/aux_30g/wf24/records/holders_w24.txt",
  "f1585490e11a5e4fd48c91728fa5061d5d2f75157f5c5c155625aead99a83624"
 ],
 "9900": [
  "cl_mainline_coord_resume_20261226/takeover/FLOW_30L.md",
  "4f68d808712822068083207e943212fd908748fa18666577cc453619020dac99"
 ],
 "9901": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_FLOW_30L.txt",
  "551033bbd03dc977788f211898d04825860edbea4e8346c5f9c07fd00dd2ad47"
 ],
 "9902": [
  "cl1329_keyan11/aux_30g/wf24/flow30l/zero_flow.py",
  "4dd024c4d27b36735de327168311bf1cca0874177779c696023c0ea172648b5f"
 ],
 "9903": [
  "cl1329_keyan11/aux_30g/wf24/flow30l/records/zero_flow.txt",
  "d6154e27a2d911b2397a8aff4ba6ffd1d71116ad1a9f7d3bc81f7f3bbeefab14"
 ],
 "9904": [
  "cl1329_keyan11/aux_30g/wf24/flow30l/held_flow.py",
  "131550f46a8de0f4be2b8b807413437225fa565e61e6e7c5b7a67db176b09802"
 ],
 "9905": [
  "cl1329_keyan11/aux_30g/wf24/flow30l/records/held_flow.txt",
  "f09222c6f16a9b89aa0b11bbcc5a3e9f889226b7962c98defd5b7e87450de30f"
 ],
 "9906": [
  "cl1329_keyan11/aux_30g/wf24/flow30l/records/session_flow.json",
  "1aaf122d0c32a15a59896f628f2ca7031a72cddbef6779c1f14480a111d2b019"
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

import json,re
rec=json.loads('\n'.join(raw(9906)))
ck('self thread',rec['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',rec['turns'],['01a2c59d-ae04-7f81-9d73-8aaed50df5d9'])
ck('collector',rec['collector'],dict(before=ref['3479'][1],after=ref['3479'][1]))
p=rec['pages']
ck('oldest',p[-1]['more'],None)
ck('joins',all(x['more']==y['q']['itemCursor'] for x,y in zip(p,p[1:])),True)
ck('turn binding',all(x['tid']==rec['turns'][0] for x in p),True)
items=[it for page in p[::-1] for it in page['items'] if it['type'] in ('commandExecution','fileChange')]
ck('unique events',len(set(x['id'] for x in items)),len(items))
print('source',rec['source'],'pages',len(p),'scope 1 to',len(items))
rx=r'(?i)(?<![\w.-])(?:rm|unlink|del|erase|rmdir|rd|mv|ren|kill|format|scp|sftp|ssh|netsh|ssh_log\.py|sudo|curl|wget|rsync|robocopy|taskkill|wsl|Start-Job|Copy-Item|Set-Acl|Set-Item|Stop-Job|Clear-Item|Remove-ItemProperty|Remove-Item|Rename-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|Start-Process|Invoke-WebRequest|Invoke-RestMethod|Invoke-Command|git\s+(?:clean|reset|push|checkout|restore))(?![\w.-])'
opened=set()
rc=[]; other=[]; bad=[]; edits=cmds=0
for i,it in enumerate(items,1):
    if it['type']=='fileChange':
        for change in it['changes']:
            edits+=1
            name=Path(change['path'])
            kind=change['kind']['type']
            if kind!='add' or it['status']!='completed' or not (name.parent in (D,R) or any(name==T/path for path,_ in ref.values())):other.append((i,kind))
            print('patch',i,it['id'],kind,it['status'],name.relative_to(T))
            opened.add(name.name)
        continue
    cmds+=1
    cmd=it['command'].split(' -Command ',1)[-1]
    matches=re.findall(rx,cmd)
    if matches:bad.append((i,matches))
    if it['exitCode']!=0 or it['status']!='completed':rc.append([i,it['exitCode']])
    if 'Out-File' in cmd and ('-NoClobber' not in cmd or 'records/' not in cmd):other.append((i,'output'))
    hits=sorted(set(re.findall(r'[\w./-]+\.(?:txt|py|md|js|json|sh|tsv|diff)\b',cmd)))
    opened.update(Path(z).name for z in hits)
    print('cmd',i,it['id'],it['exitCode'],hits,matches)
print('scanner totals',cmds,'commands',edits,'additions','expected local only')
print('nonzero indices',rc)
ck('30L command errors',rc,[])
ck('destructive or external matches',bad,[])
ck('other patch or unguarded output',other,[])
print('unmapped tokens',sorted(opened-{Path(x[0]).name for x in ref.values()}-{'SKILL.md'}))
print('not covered: V8 and program internals, nested processes, post-capture tail; see manual supplement. No other sessions.')
out=['id\trole\tsource\tpath\tsha_or_ref']
def put(k,role,origin,path,h):
    out.append('\t'.join((str(k),role,origin,str(path),str(h))))



ck('capture size',(len(p),len(items),cmds,edits),(1,12,10,2))
ck('ends at collector','pages_j.js' in items[-1]['command'],True)
print('task event span',1,12,'all captured commands scanned')
for i,j in [[9903,9902],[9905,9904]]:
    lines=raw(i)
    h=ref[str(j)][1]
    ck('before '+str(i),lines[0],'before observed '+h+' expected '+h)
    ck('after '+str(i),lines[-2],'after observed '+h+' expected '+h)
    ck('archive exit '+str(i),lines[-1],'exit observed 0 expected 0')
    ck('invocations '+str(i),sum(('python -B -X utf8 '+Path(ref[str(j)][0]).name+' ') in it.get('command','') for it in items),1)
for k,(path,h) in ref.items():
    i=int(k)
    role='背景'
    for rr,nums in {"工具":[3479,9902,9904],"前提 R1":[7012,7013,9900,9901,9903,9905,8800,8801,9018,9019,9020,9021,9034,9048,9103,9104],"前提 R2":[9906]}.items():
        if i in nums:role=rr
    put(k,role,'public administration or named local program',path,h)
for it in items[:0]:
    if it['type']=='commandExecution':
        for label in sorted(set(re.findall(r'[\w./-]+\.(?:txt|py|md|js|json|sh|tsv|diff)\b',it['command']))):
            put('other','背景','prior local step, outside current statements',label,it['id'])
for line in raw(9903):
    if line.startswith('version '):
        _,n,h=line.split()
        put(n,'前提 R1','07 release','skills/'+n+'/SKILL.md',h)
for x,y in [('audit_flow.py','工具'),('records/audit_flow.txt','前提 R2'),('records/audit_flow.tsv','前提 R2')]:
    put('tail',y,'post-capture supplement',(D/x).relative_to(T),'original receipts reused')
put('local','工具','PowerShell, V8, Python and imported libraries','no station','FLOW_30L item 3 admin text only, existing receipts, no data or site')
q=R/'audit_flow.tsv'
with q.open('x',encoding='utf-8') as f:f.write('\n'.join(out)+'\n')
print('premises',len(out)-1,hashlib.sha256(q.read_bytes()).hexdigest())
print('After snapshot: collector hash, capture filing, scan, existing administrative references only. No real input.')
print('RESULT: PASS')
