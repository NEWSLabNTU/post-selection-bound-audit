from pathlib import Path
import re,json,hashlib
D=Path(__file__).resolve().parent
T=D.parents[6]
O=T/'cl_mainline_coord_resume_20261226/takeover'
def txt(p):return p.read_text(encoding='utf-8-sig')
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def scan(k,c):
    verbs=re.findall(r'(?i)(?<![\w.-])(?:rm|rmdir|remove-item|clear-content|del|erase|move|move-item|mv|kill|taskkill|stop-process|ssh|scp|rsync|sudo|chown|chmod|unlink|rmtree|truncate|set-content|add-content|out-file|new-item|start-process|copy-item|push|tee-object)(?![\w.-])|writealltext|write_text|write_bytes|CreateDirectory|>>?',c)
    files=re.findall(r'[\w$./\\-]+\.(?:md|txt|py|ps1|tsv|sh|jsonl?|diff)\b|\$pins\[\d+\]',c,re.I)
    print('cmd',k,sorted(set(verbs)),'paths/tokens',sorted(set(files)))
prefix=json.loads(txt(D/'records/prefix.json'))
rows=[]
for j in range(4):
    for raw in txt(D/f'records/cmd{j}.jsonl').splitlines():
        i,e,k,b=json.loads(raw)
        rows.append((i,e))
        scan(i,(prefix if k else '')+b)
print('commands',len(rows),'expected 35','errors',[i for i,e in rows if e],'expected [25]')
assert rows==[(i,int(i==25)) for i in range(1,36)]
for x in ('records/zero.txt','records/e/run.txt','records/e/check.txt'):
    value=txt(D/x).splitlines()[-1]
    print(x,value,'expected RESULT: PASS')
    assert value=='RESULT: PASS'
def group(p,names):return [p/name for name in names.split()]
paths=group(O,'ENGINE_29O_CG_DIRECTION_AND_KEEPER.md CLAIMS_ENGINE_29O_CG_DIRECTION_AND_KEEPER.txt')
paths+=group(D,'zero.ps1 records/zero.txt PLAN_SCOPE.md PLAN.txt keeper_n.py assemble.py CHECKLIST.tsv ISSUER_INTERFACE.json check.py check_o.py run.ps1 records/run.txt records/check.txt diagnose.py records/diagnose.txt REPAIR_E.md change.diff PLAN_E.txt check_e.py run_e.ps1 records/e/run.txt records/e/check.txt audit_o.py records/register.txt records/prefix.json records/cmd0.jsonl records/cmd1.jsonl records/cmd2.jsonl records/cmd3.jsonl')
for n,p in enumerate(paths,1100):
    print('C%d | sha | T5\\%s | %s'%(n,p.relative_to(T),digest(p)))
    if p.parent==D and p.suffix in ('.py','.ps1'):scan(p.name,txt(p))
for doc,ids in [(paths[0],[13,27,1800,4038,5800,6148,6149,6196,6197,6246,6247,6248,6249,6250,6251]),
                (D.parent/'HANDOFF_NDP_NEXT_N.md',[209,212,709,710,711,810,909,910,911,929,930,931,932,933,934,935,938,939])]:
    for i in ids:
        row,=[v for v in txt(doc).splitlines() if v.startswith('C%d | sha | '%i)]
        print(row)
print('Dynamic imports and final packaging are listed in register.txt')
print('RESULT: PASS')
