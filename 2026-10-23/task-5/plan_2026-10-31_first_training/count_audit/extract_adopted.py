# -*- coding: utf-8 -*-
"""Adopted-identity supplement for the batch count audit (ruling 2026-11-02 10:22 item 1).
Run from plan_2026-10-31_first_training/count_audit:  python3 extract_adopted.py adopted.json
Collects per batch: adopted output root, token, receipt reference (path + SHA), and
0.h5 / provenance.jsonl sizes, each with its source. Local files only."""
import json, os, re, sys, hashlib
T5='../..'
BID=re.compile(r'train-s02-batch-(00\d\d)')
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
out={}
def ent(b): return out.setdefault(b,{'roots':{},'tokens':{},'receipt_refs':[],'sizes':{},'notes':[]})
# --- 1) local BATCH_RECEIPT copies (0009-0020)
rdir=os.path.join(T5,'cl98_server_test_d0_tools/evidence/t0t1/attempt_01/files/receipts')
for fn in sorted(os.listdir(rdir)):
    m=re.match(r'BATCH_RECEIPT_(00\d\d)\.json$',fn)
    if not m: continue
    p=os.path.join(rdir,fn); d=json.load(open(p,encoding='utf-8'))
    b=m.group(1); e=ent(b)
    root=[s['path'] for s in d.get('steps',[]) if s.get('step')=='mkdir']
    if root: e['roots'].setdefault(root[0],[]).append('receipt_local:'+fn)
    e['tokens'].setdefault(d.get('token'),[]).append('receipt_local:'+fn)
    e['receipt_refs'].append({'kind':'本地回执副本（t0t1 取回）','path':'cl98_server_test_d0_tools/evidence/t0t1/attempt_01/files/receipts/'+fn,'sha256_local':sha(p)})
    for s in d.get('steps',[]):
        if s.get('step')=='product_checks':
            sz=s.get('result',{}).get('sizes',{})
            for k in ('0.h5','provenance.jsonl'):
                if k in sz: e['sizes'].setdefault(k,{}).setdefault(sz[k],[]).append('receipt_local:'+fn)
# --- 2) poll / readback result structures (C-2 and C-2R lines)
DIRS=['cl88_c2r_tools','cl88_1_c2r_tools','cl90_c2r_0001_readonly_check','cl95_0001_residual_acceptance_prep','cl83_4_stage_c','cl83_4_c2_tools','cl83_3_stage_b','cl83_stage_b','cl87_c2_0003_readonly_check']
def walk(o,src,depth=0):
    if depth>9: return
    if isinstance(o,dict):
        if 'receipts' in o and isinstance(o['receipts'],dict):
            for r in o['receipts'].values():
                if isinstance(r,dict) and r.get('batch_id'):
                    b=BID.search(r['batch_id']).group(1); e=ent(b)
                    e['tokens'].setdefault(r.get('token'),[]).append('poll_receipts:'+src)
                    e['receipt_refs'].append({'kind':'轮询引用的服务器回执文件（内容未取回）','task_id':r.get('reserve_task_id'),'sha256_server_recorded':r.get('sha256'),'src':src})
                    mp=r.get('mkdir_path') or r.get('output_root')
                    if mp: e['roots'].setdefault(mp,[]).append('poll_receipts:'+src)
        if 'products' in o and isinstance(o['products'],dict):
            for rootname,files in o['products'].items():
                m=BID.search(rootname)
                if m and isinstance(files,list):
                    e=ent(m.group(1))
                    e['roots'].setdefault('(名)'+rootname,[]).append('poll_products:'+src)
                    pair={f[0]:f[1] for f in files if isinstance(f,list) and len(f)==2 and f[0] in ('0.h5','provenance.jsonl')}
                    if pair:
                        e.setdefault('pairs',[]).append({'root':rootname,'h5':pair.get('0.h5'),'prov':pair.get('provenance.jsonl'),'src':src})
                        for k,v in pair.items():
                            e['sizes'].setdefault(k,{}).setdefault(v,[]).append('poll_products:'+rootname+':'+src)
        if 'run_tokens' in o and isinstance(o['run_tokens'],list):
            for r in o['run_tokens']:
                if isinstance(r,dict) and r.get('output_root'):
                    m=BID.search(r['output_root'])
                    if m:
                        e=ent(m.group(1))
                        e['roots'].setdefault(r['output_root'],[]).append('ledger:%s:%s'%(r.get('state'),src))
                        e['tokens'].setdefault(r.get('token'),[]).append('ledger:%s:%s'%(r.get('state'),src))
        for v in o.values(): walk(v,src,depth+1)
    elif isinstance(o,list):
        for v in o: walk(v,src,depth+1)
n=0
for d in DIRS:
    for base,_,files in os.walk(os.path.join(T5,d)):
        for fn in files:
            if not fn.endswith('.json'): continue
            p=os.path.join(base,fn)
            try:
                if os.path.getsize(p)>40*1024*1024: continue
                raw=open(p,encoding='utf-8',errors='replace').read()
            except OSError: continue
            if 'run_tokens' not in raw and '"products"' not in raw and '"receipts"' not in raw: continue
            try: walk(json.loads(raw),d+'/'+fn); n+=1
            except Exception: pass
# --- 3) acceptance-registered roots (0001/0006/0007/0008)
for p,kind in (('cl74_contract_revision/ACCEPTANCE_LEDGER.jsonl','验收台账'),('cl74_contract_revision/SUPPLEMENT_LEDGER.jsonl','补充台账')):
    for l in open(os.path.join(T5,p),encoding='utf-8'):
        try: r=json.loads(l)
        except Exception: continue
        if isinstance(r,dict) and r.get('batch_id') and r.get('output_root'):
            b=BID.search(r['batch_id']).group(1); e=ent(b)
            e['roots'].setdefault(r['output_root'],[]).append(kind+':'+p)
            e['tokens'].setdefault(r.get('token'),[]).append(kind+':'+p)
json.dump({'files_parsed':n,'batches':out},open(sys.argv[1],'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('files_parsed',n)
for b in sorted(out):
    e=out[b]
    print(b,'roots:',{k.split("/")[-1][:40]:len(v) for k,v in e['roots'].items()},'| h5 sizes:',list(e['sizes'].get('0.h5',{}).keys()),'| prov:',list(e['sizes'].get('provenance.jsonl',{}).keys()))
