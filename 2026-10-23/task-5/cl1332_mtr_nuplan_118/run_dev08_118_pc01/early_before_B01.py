"""PC only. B01 eligibility after I01 rank and the relevant T01 CARD, per EARLY_COMPUTE."""
from pathlib import Path
from datetime import datetime
import sys, json, re, os, hashlib, traceback
from contextlib import redirect_stdout,redirect_stderr
W=Path(__file__).resolve().parent
T=W.parents[1]
pins={
 "cl_mainline_coord_resume_20261226/takeover/ORDER_DEV08_EARLY_COMPUTE_20261228.md": "2441dc4837d532f14a02aacb6786ee0b143e5efb3b3cf978c3443f63a3c0dad3",
 "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_DEV08_EARLY_COMPUTE_20261228.txt": "f13c2874f6d24f2471129a63a075ac8b31eee0cbbe5df1a8e02a457c50e61b2f",
 "cl1332_mtr_nuplan_118/run_dev08_118_pc01/records/step0_early.txt": "7120a4607c0d3492f0c93f4d375f5b65664952bc76c715308d2818aada6752c8",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/tools/run118.py": "93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6",
 "cl820_labdrive_loader/exec/transport.py": "4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3",
 "cl776_server118_survey/exec/records/known_hosts_118_ed25519": "af585a1cdaf3b98cfc8cd2eba35fdcb27fd9161725763d5a09834f2ec3426ddb",
 "cl_mainline_coord_resume_20261226/takeover/parallel08_pc01/parallel_entry.py": "7270dcf35c2d4704e5ca8c1895b3658b04ca6385490e68d2031785cece5f7dfc",
 "cl_mainline_coord_resume_20261226/takeover/parallel08_pc01/EARLY_B01.sh": "4805d87660cbe5ff155ef6fc7b007f4324d232a2321c93f78d03c391df404a34"
}
def eq(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b or type(a)!=type(b):raise ValueError(k)
def records(path,expected):
    lines=path.read_bytes().split(b'\n')[:-1]
    eq(path.name,lines[2].decode(),'SCRIPT_SHA256 '+expected)
    return [(row.split(b' ',1)[0].decode(),json.loads(row.split(b' ',1)[1])) for row in lines[5:] if b' {' in row]
def main():
    print('PC',datetime.now().astimezone().isoformat())
    for p,h in pins.items():eq(p,hashlib.sha256((T/p).read_bytes()).hexdigest(),h)
    i=records(T/'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_118_I01.txt','86574aaf6fb2a915a1b5a79be20f73da2a6362a16c0f75147bac28f1af9bd7f5')
    eq('no I01 failure',any(n=='STOP' or (n in ('EXIT','END_08') and d['rc']) for n,d in i),False)
    eq('exit before rank digest',[(evt,d.get('step'),d.get('rc')) for evt,d in i if evt=='RANK' or d.get('step')=='rank'],
       [('BEGIN','rank',None),('EXIT','rank',0),('RANK',None,None)])
    r,=[d for evt,d in i if evt=='RANK']
    print('I01 RANK',r)
    eq('mismatch,order,windows,actions',[r['mismatch'],r['order'],r['counts']['S0'],sum(r['counts'].values())],[0,0,2915,2563170])
    eq('rank digest',bool(re.fullmatch('[0-9a-f]{64}',r['sha'])),True)
    index,=[d['sha'] for evt,d in i if evt=='INDEXED' and d['role']=='formal']
    eq('formal',index,'cbf95aeb7f077289c711ac6d39c41cd71e3d46015b3206e5447878c0f60688eb')
    t=records(T/'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_118_T01.txt','8df0b99522818d21c0790f348def71c1c66f71a744a79ddce3ee6e3854527617')
    card,=[d for n,d in t if n=='CARD']
    eq('T01 demand',card['required'],4608)
    *ident,free=[a.strip() for a in card['reading'].split(',')]
    eq('first card',ident,['1','GPU-911e7491-9515-5b40-860a-2a3e24c60be8','NVIDIA GeForce RTX 4090'])
    done=any(n=='EXIT' and d.get('step')=='t3' for n,d in t)
    print('T01 worker exit observed',done,'initial card',card,'both 13824 MiB, B01 checks its own current 9216 MiB')
    eq('B01 already issued',os.path.lexists(T/'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_118_B01.txt'),False)
    print('B01 READY' if done or int(free)>=13824 else 'HOLD B01 for available memory')
with (W/'records/early_before_B01.txt').open('x',encoding='utf8') as out,redirect_stdout(out),redirect_stderr(out):
    try:main()
    except Exception:
        traceback.print_exc()
        sys.exit(1)
