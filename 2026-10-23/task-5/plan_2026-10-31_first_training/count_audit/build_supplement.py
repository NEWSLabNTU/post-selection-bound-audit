# -*- coding: utf-8 -*-
"""Adopted-identity supplement + hash-target table (ruling 10:22 items 1-2).
Run from plan_2026-10-31_first_training/count_audit:
  python3 extract_adopted.py adopted.json && python3 build_supplement.py"""
import json
A=json.load(open('adopted.json',encoding='utf-8'))['batches']
AUD=json.load(open('batch_count_audit.json',encoding='utf-8'))
F=[json.loads(l) for l in open('found_records.jsonl',encoding='utf-8')]
acc_h5={}
for r in F:
    if r['counts']['S'] is not None and r.get('h5_bytes'):
        acc_h5.setdefault(r['batch_id'][-4:],set()).add(r['h5_bytes'])
HASH=set('%04d'%n for n in list(range(2,6))+list(range(9,21)))
rows=[]; targets=[]; warn=[]
for t in AUD['batches']:
    b=t['batch_id'][-4:]; e=A[b]
    full=[p for p in e['roots'] if p.startswith('/')]
    if b=='0003':
        adopted=[p for p in full if p.endswith('-r2')]
        other=[p for p in full if not p.endswith('-r2')]
        assert adopted, '0003 r2 root missing'
        warn.append('0003：旧残留根 %s 仍存在，其 0.h5 与采纳 r2 文件字节数相同（25,450,915,281），哈希目标必须锁定 -r2 根'%other)
    else:
        names={p.rstrip('/').split('/')[-1] for p in full}
        assert len(names)<=1, (b,names)
        adopted=sorted(set(full))
    root=adopted[0]
    tok=[k for k,v in e['tokens'].items() if b!='0003' or any('COMMITTED' in x or 'receipt' in x or 'poll' in x for x in v)]
    if b=='0003': tok=['0036955e581146be8aafd24fdc754831']  # r2 receipt token (poll receipts + new_lines)
    refs=[]
    for r in e['receipt_refs']:
        if r.get('kind','').startswith('本地'): refs.append('本地回执副本 '+r['path'].split('/')[-1]+' SHA '+r['sha256_local'])
        elif r.get('sha256_server_recorded'): refs.append('轮询登记的服务器回执 SHA '+r['sha256_server_recorded']+'（内容未取回；任务 '+str(r.get('task_id'))+'）')
    refs=sorted(set(refs))[:1] or ['本地无回执文件引用；绑定值为验收行 h5_bytes']
    h5=prov=None
    if b in HASH:
        if b in ('0002','0003','0004','0005'):
            pairs=[p for p in e.get('pairs',[]) if p['h5'] in acc_h5[b] and p.get('prov')]
            if b=='0003': pairs=[p for p in pairs if p['root'].endswith('-r2')]
            hs={p['h5'] for p in pairs}; ps={p['prov'] for p in pairs}
            assert len(hs)==1 and len(ps)==1,(b,hs,ps)
            h5,prov=int(hs.pop()),int(ps.pop()); szsrc='轮询 products 快照（0.h5 等于验收行 h5_bytes 的那组，与 provenance 同快照成对）'
        else:
            h5=int(list(e['sizes']['0.h5'])[0]); prov=int(list(e['sizes']['provenance.jsonl'])[0]); szsrc='本地回执副本 product_checks.sizes'
        targets.append({'batch':b,'path':root+'/0.h5','bytes':h5,'size_source':szsrc})
        targets.append({'batch':b,'path':root+'/provenance.jsonl','bytes':prov,'size_source':szsrc})
    rows.append({'batch':b,'adopted_root':root,'token':tok,'receipt_ref':refs[0],'h5_bytes_final':h5,'prov_bytes_final':prov,'in_hash_set':b in HASH})
tot=sum(x['bytes'] for x in targets)
assert len(targets)==32, len(targets)
print('targets 32, total bytes',tot,'match_user:',tot==394948458016)
json.dump({'rows':rows,'hash_targets':targets,'total_bytes':tot,'warnings':warn},open('batch_identity_supplement.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
for w in warn: print('WARN',w)
for r in rows[:6]: print(r['batch'],r['adopted_root'].split('/')[-1],str(r['token'])[:45],r['receipt_ref'][:60])
