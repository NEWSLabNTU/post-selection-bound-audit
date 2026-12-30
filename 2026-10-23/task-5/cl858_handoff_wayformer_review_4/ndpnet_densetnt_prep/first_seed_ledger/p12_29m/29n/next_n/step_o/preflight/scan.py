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
for j in range(5):
    for raw in txt(D/f'records/cmd{j}.jsonl').splitlines():
        i,e,k,b=json.loads(raw)
        rows.append((i,e))
        scan(i,(prefix[k] if k>=0 else '')+b)
print('commands',len(rows),'expected 37','errors',[i for i,e in rows if e],'expected [21]')
assert rows==[(i,int(i==21)) for i in range(1,38)]
for x in ('records/zero.txt','records/audit_zero.txt','records/trace.txt','records/inventory.txt','records/pack.txt','records/audit_create.txt','records/check_hold.txt','records/verify.txt'):
    value=txt(D/x).splitlines()[-1]
    print(x,value,'expected RESULT: PASS')
    assert value=='RESULT: PASS'
def group(p,names):return [p/name for name in names.split()]
paths=group(O,'P12_ND_AND_ADMISSION_29O.md CLAIMS_P12_ND_AND_ADMISSION_29O.txt P12_AUDIT_29O.md CLAIMS_P12_AUDIT_29O.txt')
paths+=group(D,'zero.ps1 records/zero.txt PLAN.md trace.py records/trace.txt inventory.py records/inventory.txt SOFTWARE.tsv audit_zero.ps1 records/audit_zero.txt software.py pack.py records/pack.txt software.zip PLAN_LOCAL.md records/editor.json editor_diag.ps1 records/editor_diag.txt EDITOR_E.txt editor.diff audit_create.ps1 PLAN_CREATE.txt records/audit_create.txt issuer_candidate.py control.py hold.ps1 check_hold.ps1 verify.py PLAN_CHECK.txt records/check_hold.txt records/verify.txt WIRE.txt scan.py records/register.txt records/prefix.json records/cmd0.jsonl records/cmd1.jsonl records/cmd2.jsonl records/cmd3.jsonl records/cmd4.jsonl')
paths+=group(D.parent,'HANDOFF_KEEPER_29O.md CLAIMS_HANDOFF_KEEPER_29O.txt keeper_n.py assemble.py CHECKLIST.tsv ISSUER_INTERFACE.json')
for n,p in enumerate(paths,1200):
    print('C%d | sha | T5\\%s | %s'%(n,p.relative_to(T),digest(p)))
    if p.parent==D and p.suffix in ('.py','.ps1'):scan(p.name,txt(p))
for doc,ids in [(paths[0],[13,27,1800,4038,4818,4819,4824,4825,4848,5800,6196,6248,6249,6250,6252,6253,6283,6284,6304,6309,6310]),
                (paths[2],[3895,6336,6338]),(D.parent/'HANDOFF_KEEPER_29O.md',[709,710,711,810,909,1120])]:
    for i in ids:
        row,=[v for v in txt(doc).splitlines() if v.startswith('C%d | sha | '%i)]
        print(row)
print('Dynamic loads in SOFTWARE.tsv, terminal steps in register.txt')
print('RESULT: PASS')
