# -*- coding: utf-8 -*-
"""Build the mechanical per-batch count audit from found_records.jsonl (approval 09:49 item 1)."""
import json, hashlib, os
TIER = [  # (priority, label, predicate on source path)
    (1,'T1 本地验收台账/验收 JSON', lambda s:'ACCEPTANCE_LEDGER' in s or 'SUPPLEMENT_LEDGER' in s or '/acceptance/ACCEPTANCE_' in s),
    (2,'T2 服务器回执副本（t0t1 取回）', lambda s:'BATCH_RECEIPT_00' in s),
    (3,'T3 运行轮询中的回执摘要行（未读原始验收文件）', lambda s:True),
]
rows=[json.loads(l) for l in open('found_records.jsonl',encoding='utf-8')]
per={}
for r in rows:
    if r['counts']['S'] is None: continue
    per.setdefault(r['batch_id'],[]).append(r)
sha_cache={}
def fsha(p):
    p=os.path.join("..","..",p)
    if p not in sha_cache: sha_cache[p]=hashlib.sha256(open(p,'rb').read()).hexdigest()
    return sha_cache[p]
table=[]; tS=tA=tI=0; h5b_920=0
for bid in sorted(per):
    rs=per[bid]
    tuples={(r['counts']['S'],r['counts']['A'],r['counts'].get('class_I') or 0) for r in rs}
    assert len(tuples)==1, (bid,tuples)
    S,A,I=tuples.pop()
    best=None
    for pr,label,pred in TIER:
        c=[r for r in rs if pred(r['source'])]
        if c: best=(pr,label,c[0]); break
    pr,label,rec=best
    n=int(bid[-4:])
    hc={r.get('H_count') for r in rs if r.get('H_count') is not None}
    h5s={r.get('h5_sha256') for r in rs if r.get('h5_sha256')}
    h5b={r.get('h5_bytes') for r in rs if r.get('h5_bytes')}
    if 9<=n<=20 and h5b: h5b_920+=max(h5b)
    table.append({'batch_id':bid,'S':S,'A':A,'H_recorded':(sorted(hc)[0] if hc else None),'H_rule':'H=S（v0.74）','class_I':I,
        'tier':label,'source':rec['source'],'source_sha256':fsha(rec['source']),
        'h5_sha256_local':(sorted(h5s)[0] if h5s else None),'h5_bytes':(max(h5b) if h5b else None),
        'n_records':len(rs)})
    tS+=S; tA+=A; tI+=I
res={'sum_S':tS,'sum_A':tA,'sum_class_I':tI,'N_claim':705832,'N_match':tS==705832,
     'steps_128':-(-tS//128),'tail_128':tS%128,'sum_h5_bytes_0009_0020':h5b_920,
     'classI_batches':[t['batch_id'][-4:] for t in table if t['class_I']],
     'batches':table}
json.dump(res,open('batch_count_audit.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(tS,tA,tI,res['steps_128'],res['tail_128'],res['classI_batches'],h5b_920)
print('no_local_h5_sha:',[t['batch_id'][-4:] for t in table if not t['h5_sha256_local']])
