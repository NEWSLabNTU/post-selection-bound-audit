from pathlib import Path
import re,json,hashlib
D=Path(__file__).resolve().parent
T=D.parents[5]
L=D.parents[2]
O=T/'cl_mainline_coord_resume_20261226/takeover'
H=D.parent/'runtime_n/HANDOFF_RUNTIME_N.md'
J=T/'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime'
Q=O/'P12_BUDGET_29N.md'
A=O/'PRIMARY_SIGN_AND_ENGINE_29N.md'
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
        scan(i,('' if k<0 else prefix[k])+b)
print('commands',len(rows),'expected 56','errors',[i for i,e in rows if e],'expected []')
assert rows==[(i,0) for i in range(1,57)]
req=json.loads(txt(D/'REQUEST_NDP_BATCH_29N.json'))
for name,h in req['software'].items():
    v=digest(D/name)
    print('software',name,'observed',v,'expected',h)
    assert v==h
print('request',req['issued'],len(req['roles']),len(set(req['roles'])),'expected False 9 9')
assert req['issued'] is False and len(set(req['roles']))==len(req['roles'])==9
def group(p,names):return [p/name for name in names.split()]
paths=[Q,O/'CLAIMS_P12_BUDGET_29N.txt']+group(D,'zero.ps1 records/zero.txt budget_zero.ps1 records/budget_zero.txt PLAN_SCOPE.md PLAN_BUDGET.md engine.py start_n.py owner_bridge.py demand.py run_budget.py sources_budget.py verify_budget.py run.ps1 records/run.txt records/sources_budget.txt records/verify_budget.txt REQUEST_NDP_BATCH_29N.json audit_n.py records/register.txt records/prefix.json records/cmd0.jsonl records/cmd1.jsonl records/cmd2.jsonl records/cmd3.jsonl records/cmd4.jsonl')
paths+=group(L/'cl1118_inputs','DELIVERY_NDP08_LEDGER_FINAL_20261214.md verify.py bundle.py')
paths+=group(L/'cl1169_export','DELIVERY_CL1169_CL1170_NDPNET_DERIVED_20261214.md run.py emit.py independent.py summary.py records/metrics.txt')
paths +=[L/'readback_ledger.py',L.parent/'post_checkpoint_executor/work/predict_ledger_r4.py',J/'joint_budget.py',T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/dense_m.py',T/'cl1329_keyan11/b2_1226/b2_item4b_01.py']
for n,p in enumerate(paths,901):
    print('C%d | sha | T5\\%s | %s'%(n,p.relative_to(T),digest(p)))
    if p.parent==D and p.suffix in ('.py','.ps1'):scan(p.name,txt(p))
for doc,ids in [(Q,[13,27,1800,4038,5012,5800,6054,6071,6137,6138,6140,6148,6149,6169,6172,6173,6174,6179,6194,6195]),
                (A,[5806,5978,6087,6088,6136,6141]),
                (H,[105,116,117,118,209,212,215,223,709,710,711,746,772,776,777,810,5960,5922]),
                (D.parent/'ready_n/HANDOFF_NDP_29N_READY.md',[6012,6013,6017,5920,766,768,771])]:
    for i in ids:
        row,=[v for v in txt(doc).splitlines() if v.startswith('C%d | sha | '%i)]
        print(row)
print('Dynamic imports and final packaging are listed in register.txt')
print('RESULT: PASS')
