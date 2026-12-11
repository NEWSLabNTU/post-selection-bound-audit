"""mode_forward_v1 (r5) shared constants and helpers."""
import os,sys,json,csv,hashlib,time,importlib.util
from pathlib import Path
import numpy as np
sys.dont_write_bytecode=True
ROOT=Path('/root/autodl-tmp/mode_forward_v1')
BASE=Path('/root/autodl-tmp'); SRC=BASE/'data_size_learning_curve_v1'; HROOT=BASE/'h_run_v1'
MC=BASE/'mode_check_v1'; CR=BASE/'composition_run_v3'
SF_ROOT=BASE/'confirmation_assets_v1/projects/skillformer'; WF_ROOT=BASE/'selector_selection_conditioned_v1/direct_wayformer'
PY='/root/autodl-tmp/envs/confirmation/bin/python'
# Round 1 (mode_check_v1) frozen tables: tables_sha256.txt.
TABLE_SHA={'oracle_SF.csv':'ca82e7c8d6c34d86240e95b273a04e4fcfe0b0528608fc956c3a119fb5d72b45',
           'oracle_WF.csv':'ed9fa3af8f21b4e6ab36a549859154e544cef23bae5c26d2af65fd99ba9c0bad',
           'random_SF.csv':'8cf6239897b7dfc7c83362b438175f399895dcb6094b3312015c123cbb02ccc4',
           'random_WF.csv':'a491f59377a6f35b53bf22ba14c19dca2797238ef105069833689f7e9f581ac2'}
# Round 1 report section 6 (checkpoint hashes).
CKPT_SHA={'SF':'a5948d2b1c11780526e58a3696975779016c2ca33b4ed93bedf50b71f14ff4c9',
          'WF':'8b3cabd563d821c6b4b32e20c3c74b6c3415e4ec2ac71e1cd02ffeb0b02a01b0',
          'SF_vae_weights':'2006c18213da648f06d0cca11e6dda80844906ab33a054d2ca5b4129dc2f0d30',
          'SF_z_stats':'13edb8f53390f02a9aae2d5d3186dce0ef8666d9a6f501853ef5447d1fa7a2b9'}
ADAPTER_SHA='fe21c38fefcbe0ac15eb5cef21f75fc63764509d4adb6aa3b8be843a650bb2e8'
# Counts from round 1 report section 6. formal = S0 + oracle(G>0) + 3 random; verify = 10 windows x 2.
EXPECT={'SF':dict(K=18,W=474,R=59,active=474,formal=474+474+1422,verify=20),
        'WF':dict(K=19,W=459,R=58,active=457,formal=459+457+1377,verify=20)}
MODEL_SEED=20261006; GAIN_BATCH=8
READ_ROOTS=[HROOT,SRC,MC,CR,SF_ROOT,BASE/'selector_selection_conditioned_v1',BASE/'data_expansion_audit_v1',
            BASE/'selector_listwise_v1',BASE/'confirmation_experiment_v1',BASE/'selector_risk_veto_v1',
            BASE/'local_source_scope_audit_v3',BASE/'power_capacity_audit_v1']
FROZEN_FILES=['code/mf_common.py','code/forward.py','code/analysis.py','code/test_analysis.py','code/report.py',
              'code/snapshot.py','code/freeze.py','code/driver.sh','code/run.sh','code/env.sh',
              'reference/h_data.py','reference/hcommon.py','reference/adapters_H_vendor_copy.py','tests/test_output.txt']

def check(c,m):
    if not c: raise RuntimeError('CHECK FAILED: '+str(m))
def utc(): return time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(1<<20),b''): h.update(b)
    return h.hexdigest()
def write(rel,x,replace=False):
    p=ROOT/rel; check(str(p.resolve()).startswith(str(ROOT.resolve())+os.sep),'write outside run dir')
    if not replace: check(not p.exists(),'output already exists '+rel)
    p.parent.mkdir(parents=True,exist_ok=True); tmp=p.with_name(p.name+'.partial')
    tmp.write_text(json.dumps(x,ensure_ascii=False,indent=1,allow_nan=False),encoding='utf8'); tmp.replace(p)
def loadcopy(name):
    spec=importlib.util.spec_from_file_location(name,ROOT/'reference'/(name+'.py'))
    m=importlib.util.module_from_spec(spec); sys.modules[name]=m; spec.loader.exec_module(m); return m
def frozen():
    f=json.loads((ROOT/'FREEZE.json').read_text())
    for p,h in f['files'].items(): check(sha(ROOT/p)==h,'frozen file changed '+p)
    return f
def disk():
    s=os.statvfs(str(ROOT)); check(s.f_bavail*s.f_frsize>=1<<30,'disk below 1GB')
def disk_free_bytes():
    s=os.statvfs(str(ROOT)); return int(s.f_bavail*s.f_frsize)
def arraybits(a,b): return np.ascontiguousarray(a).tobytes()==np.ascontiguousarray(b).tobytes()
def floatbits(a,b): return np.float64(a).tobytes()==np.float64(b).tobytes()
def read_csv(p):
    with open(p,newline='',encoding='utf-8') as f: return list(csv.DictReader(f))
def load_tables(m):
    """Round-1 oracle and random tables, bound by tables_sha256.txt."""
    listed={}
    for line in (MC/'tables_sha256.txt').read_text().splitlines():
        if line.strip(): h,n=line.split(None,1); listed[n.strip()]=h
    for n in (f'oracle_{m}.csv',f'random_{m}.csv'):
        check(listed.get(n)==TABLE_SHA[n],'tables_sha256.txt entry changed '+n)
        check(sha(MC/'tables'/n)==TABLE_SHA[n],'round-1 table hash differs '+n)
    return read_csv(MC/'tables'/f'oracle_{m}.csv'),read_csv(MC/'tables'/f'random_{m}.csv')
