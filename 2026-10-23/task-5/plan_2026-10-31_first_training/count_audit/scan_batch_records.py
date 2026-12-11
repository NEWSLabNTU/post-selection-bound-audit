# -*- coding: utf-8 -*-
"""Scan local records for per-batch S/A/H counts (approval 2026-11-02 09:49 item 1).
Collects every JSON object carrying batch_id train-s02-batch-00NN plus counts
(S_count/A_count or counts.S/A), including objects embedded as JSON strings in
'new_lines' arrays of poll files. Output: one JSON line per found record."""
import json, os, re, sys, hashlib
ROOT = '.'
DIRS = ['cl74_contract_revision','cl75_driver_v4','cl76_supplement_6_7','cl83_1_c2_tools','cl83_2_c2_tools','cl83_3_c2_tools','cl83_4_c2_tools','cl83_3_stage_b','cl83_4_stage_c','cl83_stage_b','cl83_4_preflight','cl83_driver_v4_1','cl87_c2_0003_readonly_check','cl88_c2r_tools','cl88_1_c2r_tools','cl90_c2r_0001_readonly_check','cl95_0001_residual_acceptance_prep','cl97_0001_accept_g1_g3','cl98_server_test_d0_tools/evidence/t0t1','cl63_serial_driver','task_D_v0_27_production_contract']
BID = re.compile(r'train-s02-batch-00\d\d')
MAXB = 40*1024*1024
out = open(sys.argv[1],'w',encoding='utf-8')
def counts_of(o):
    if not isinstance(o,dict): return None
    if 'S_count' in o and 'A_count' in o:
        return {'S':o.get('S_count'),'A':o.get('A_count'),'class_I':o.get('class_I_count'),'H':(o.get('H_count'))}
    c=o.get('counts')
    if isinstance(c,dict) and 'S' in c and 'A' in c:
        return {'S':c.get('S'),'A':c.get('A'),'class_I':c.get('class_I'),'H':None}
    return None
def emit(src,where,o,cn):
    row={'source':src,'where':where,'batch_id':o.get('batch_id'),'counts':cn}
    for k in ('status','status_label','ledger_state','verification_status','token','artifact_id','h5_sha256','provenance_sha256','h5_bytes','decided_at','event','schema','driver_version'):
        if k in o: row[k]=o[k]
    s=o.get('summary')
    if isinstance(s,dict): row['summary_status']=s.get('status_label'); row.setdefault('h5_bytes',s.get('h5_bytes'))
    v=o.get('verification')
    if isinstance(v,dict):
        h=v.get('H_vs_S')
        if isinstance(h,dict): row['H_count']=h.get('H_count'); row['H_check']=h.get('checker_status')
    out.write(json.dumps(row,ensure_ascii=False)+'\n')
def walk_obj(src,o,where='',depth=0):
    if depth>8: return
    if isinstance(o,dict):
        bid=o.get('batch_id')
        cn=counts_of(o) or counts_of(o.get('summary') if isinstance(o.get('summary'),dict) else None)
        if isinstance(bid,str) and BID.search(bid) and cn: emit(src,where,o,cn)
        for k,v in o.items():
            if k=='new_lines' and isinstance(v,list):
                for i,s in enumerate(v):
                    if isinstance(s,str) and 'S_count' in s:
                        try: walk_obj(src,json.loads(s),where+'/new_lines[%d]'%i,depth+1)
                        except Exception: pass
            else: walk_obj(src,v,where+'/'+str(k),depth+1)
    elif isinstance(o,list):
        for i,v in enumerate(o): walk_obj(src,v,where+'[%d]'%i,depth+1)
n=0
for d in DIRS:
    for base,_,files in os.walk(os.path.join(ROOT,d)):
        for fn in files:
            if not (fn.endswith('.json') or fn.endswith('.jsonl')): continue
            p=os.path.join(base,fn)
            try: sz=os.path.getsize(p)
            except OSError: continue
            if sz>MAXB: continue
            n+=1
            try: raw=open(p,encoding='utf-8',errors='replace').read()
            except OSError: continue
            if 'S_count' not in raw and '"class_I"' not in raw: continue
            if fn.endswith('.jsonl'):
                for i,line in enumerate(raw.splitlines()):
                    if 'S_count' in line or '"class_I"' in line:
                        try: walk_obj(p,json.loads(line),'/line%d'%i)
                        except Exception: pass
            else:
                try: walk_obj(p,json.loads(raw))
                except Exception: pass
print('files_seen',n)
out.close()
