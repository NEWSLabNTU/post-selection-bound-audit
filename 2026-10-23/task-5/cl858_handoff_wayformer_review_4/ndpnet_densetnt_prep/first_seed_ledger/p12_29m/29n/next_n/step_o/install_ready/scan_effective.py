from pathlib import Path
import re,json,hashlib
D=Path(__file__).resolve().parent
T=D.parents[7]
O=T/'cl_mainline_coord_resume_20261226/takeover'
def txt(p):return p.read_text(encoding='utf-8-sig')
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def scan(k,c):
    verbs=re.findall(r'(?i)(?<![\w.-])(?:rm|rmdir|remove-item|clear-content|del|erase|move|move-item|mv|kill|taskkill|stop-process|ssh|scp|rsync|sudo|chown|chmod|unlink|rmtree|truncate|set-content|add-content|out-file|new-item|start-process|copy-item|push|tee-object)(?![\w.-])|writealltext|write_text|write_bytes|CreateDirectory|>>?',c)
    files=re.findall(r'[\w$./\\-]+\.(?:md|txt|py|ps1|tsv|sh|jsonl?|diff)\b|\$pins\[\d+\]',c,re.I)
    print('cmd',k,sorted(set(verbs)),'paths/tokens',sorted(set(files)))
prefix=json.loads(txt(D/'records/prefix.json'))
rows=[]
for j in range(6):
    for raw in txt(D/f'records/cmd{j}.jsonl').splitlines():
        i,e,k,b=json.loads(raw)
        if i==48:
            line,=[v for v in txt(D/'records/annexGate.txt').splitlines() if v.startswith('v6 exit observed=')]
            print('PowerShell outer exit',e,'raw original gate',line)
            e=int(line.split('=')[1].split()[0])
        rows.append((i,e))
        scan(i,(prefix[k] if k>=0 else '')+b)
print('commands',len(rows),'expected 63','errors',[i for i,e in rows if e],'expected [16,48]')
assert rows==[(i,int(i in (16,48))) for i in range(1,64)]
for name in 'zero compose e/verify_e prepare check_order check_ob annex_zero amend annex_r2Draft annex_r2Gate review_r2'.split():
    end=txt(D/('records/'+name+'.txt')).splitlines()[-1]
    print(name,end,'expected RESULT: PASS')
    assert end=='RESULT: PASS'
paths=[O/'P12_PRIVATE_ANNEX_REVIEW_29O.md',O/'CLAIMS_P12_PRIVATE_ANNEX_REVIEW_29O.txt']+[D/n for n in 'zero.ps1 records/zero.txt PLAN.txt compose.py remote.py.in records/compose.txt PLAN_PINS.txt verify_wire.py records/verify_wire.txt diagnose.py records/diagnose.txt REPAIR_E.txt wire.diff PLAN_E.txt verify_e.py records/e/verify_e.txt prepare.ps1 records/prepare.txt PLAN_OBSERVER.txt observer.py check_ob.py records/check_ob.txt check_order.py records/check_order.txt PLAN_CONTACT.txt annex.ps1 records/annexDraft.txt records/annexGate.txt gate_reason.ps1 annex_zero.ps1 records/annex_zero.txt PLAN_R2.txt R2_PINS.txt issuer_r2.py dispatch_r2.ps1 amend.py records/software.diff records/amend.txt annex_r2.ps1 records/annex_r2Draft.txt records/annex_r2Gate.txt review_r2.ps1 records/review_r2.txt scan_contact.py records/register.txt records/prefix.json records/cmd0.jsonl records/cmd1.jsonl records/cmd2.jsonl records/cmd3.jsonl records/cmd4.jsonl records/cmd5.jsonl'.split()]
for n,p in enumerate(paths,1300):
    print('C%d | sha | T5\\%s | %s'%(n,p.relative_to(T),digest(p)))
for f in 'zero.ps1 records/zero.txt PLAN.txt compose.py remote.py.in records/compose.txt PLAN_PINS.txt verify_wire.py records/verify_wire.txt diagnose.py records/diagnose.txt REPAIR_E.txt wire.diff PLAN_E.txt verify_e.py records/e/verify_e.txt prepare.ps1 records/prepare.txt PLAN_OBSERVER.txt observer.py check_ob.py records/check_ob.txt check_order.py records/check_order.txt PLAN_CONTACT.txt annex.ps1 records/annexDraft.txt records/annexGate.txt gate_reason.ps1 annex_zero.ps1 records/annex_zero.txt PLAN_R2.txt R2_PINS.txt issuer_r2.py dispatch_r2.ps1 amend.py records/software.diff records/amend.txt annex_r2.ps1 records/annex_r2Draft.txt records/annex_r2Gate.txt review_r2.ps1 records/review_r2.txt scan_contact.py records/register.txt records/prefix.json records/cmd0.jsonl records/cmd1.jsonl records/cmd2.jsonl records/cmd3.jsonl records/cmd4.jsonl records/cmd5.jsonl invoke.ps1 local.py dispatch.ps1 order.py attach.py contact.py local_bound.py issuer_order.py dispatch_live.ps1'.split():
    if f.endswith(('.py','.ps1','.in')):scan(f,txt(D/f))
for doc,ids in [(paths[0],[13,27,1800,4038,5800,6340,6341,6435,6436,6457,6484,6485,6494,6495,6511,6512,6526]),
   (O/'PACKAGE_CONTACT_29O.md',[6333,6367,6425,6426,6429,6430,6431,6432]),
   (D.parent/'preflight/HANDOFF_NDP_PREFLIGHT_29O.md',[1217,1227,1246,3895,4819,6304,909])]:
    for i in ids:
        row,=[v for v in txt(doc).splitlines() if v.startswith('C%d | sha | '%i)]
        print(row)
print('RESULT: PASS')
for n,f in enumerate('records/scan.txt scan_diagnostic.py records/scan_diagnostic.txt SCAN_E.txt scan.diff scan_effective.py'.split(),1355):
    p=D/f
    print('C%d | sha | T5\\%s | %s'%(n,p.relative_to(T),digest(p)))
    if f.endswith('.py'):scan(f,txt(p))
print('RESULT: PASS')
