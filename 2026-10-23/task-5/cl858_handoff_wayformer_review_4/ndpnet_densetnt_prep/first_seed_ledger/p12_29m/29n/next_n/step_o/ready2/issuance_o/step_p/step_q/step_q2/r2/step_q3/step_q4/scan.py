from pathlib import Path
from hashlib import sha256
import re,json
D=Path(__file__).resolve().parent
T=D.parents[14]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def scan(k,s):
    verbs=re.findall(r'(?i)(?<![\w.-])(?:rm|rmdir|remove-item|clear-content|del|erase|move|move-item|mv|kill|taskkill|stop-process|ssh|scp|rsync|sudo|chown|chmod|unlink|rmtree|truncate|set-content|add-content|out-file|new-item|start-process|copy-item|push|tee-object)(?![\w.-])|writealltext|write_text|write_bytes|CreateDirectory|>>?',s)
    files=re.findall(r'[\w$./\\-]+\.(?:md|txt|py|ps1|tsv|sh|jsonl?|diff)\b',s,re.I)
    print(k,sorted(set(verbs)),sorted(set(files)))
def read(p):return p.read_text(encoding='utf-8-sig').splitlines()
rows=[]
for j in range(9):
    for row in read(D/f'records/cmd{j}.jsonl'):
        i,e,c=json.loads(row)
        rows.append((i,e))
        scan(i,c)
print('observed',rows,'expected only 21 nonzero exit 1')
assert rows==[(i,int(i==21)) for i in range(1,35)]
paths=[A/'JOIN_AND_ISSUE_29Q4_r2.md',A/'CLAIMS_JOIN_AND_ISSUE_29Q4_r2.txt']+[(D/n).resolve() for n in 'PLAN_Q4.txt zero4.py records/zero4.txt side4.py build4.py records/build4.txt side_only.sh side_expected.json owner4.py check4.py CHECK_SCOPE.txt check4_bill.py records/check4_bill.txt diag4.py records/diag4.txt FIXTURE_E.txt check4_e.py records/fixture.diff records/check4_e.txt CALL4.txt check_calls.py COUNT_SCOPE.txt check_calls_all.py records/check_calls_all.txt ../phase.py ../sw01_r2/RECEIPT_SUPPORT8_R2.md ../sw01_r2/CLAIMS_RECEIPT_SUPPORT8_R2.txt records/register.txt scan.py'.split()]+[D/f'records/cmd{j}.jsonl' for j in range(9)]
for i,p in enumerate(paths,8000):
    if p.suffix in ('.py','.ps1','.sh'):scan(p.name,p.read_text(encoding='utf8'))
    print('C%d | sha | T5\\%s | %s'%(i,p.relative_to(T),sha256(p.read_bytes()).hexdigest()))
for i in [4,7,20,25]:
    print(paths[i].name,read(paths[i])[-1],'expected RESULT: PASS')
    assert read(paths[i])[-1]=='RESULT: PASS'
for line in read(paths[4]):
    if re.match(r'^C(761[689]|7620|7544|7595|1575|1606|7310|7406|7308|6714|7012|7013) \| sha \| ',line):print(line)
print('RESULT: PASS')
