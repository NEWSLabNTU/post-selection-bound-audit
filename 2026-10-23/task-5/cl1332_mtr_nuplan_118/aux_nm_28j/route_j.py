"""Project public package declarations only. No job output, list, log or referenced file."""
from pathlib import Path, PurePosixPath
import sys,hashlib,json
W=Path(__file__).resolve().parent
T=W.parents[1]
P={
 "C29": [
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/QUEUE_S06.json",
  "9ba3e3a4f0cf1809156181268af8a4956982ac10383c17a822ad9225abe2be95"
 ],
 "C34": [
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/jobs/prod_noise_n2_zero_s06_gpu1.json",
  "f5e6a72198b27bc54787821ecbb8650948e761e5aab92ffa3bb2719df61999dc"
 ],
 "C35": [
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/jobs/prod_noise_n2_zero_s06_gpu0.json",
  "0ca9a9dd123da246d419a0e7080b292682261e6b4496e0dac7379d345c6f7209"
 ],
 "C36": [
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/jobs/prod_noise_n1_zero_s06_gpu1.json",
  "033925b05a221474a246cdf409d729093e5e5707777a5c29e56c7f509c636c5a"
 ],
 "C37": [
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/jobs/prod_noise_n1_zero_s06_gpu0.json",
  "a1f14978f2fe0492e59b183ad1e0142602ce29cf8dec49037cb139e21260ba80"
 ],
 "C38": [
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/jobs/prod_noise_n2_01m_s06_gpu1.json",
  "9ffc3d5cad20e04afd5d2602f48302d9e90fc882f5d1140e88ea791785563bf7"
 ],
 "C39": [
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/jobs/prod_noise_n2_01m_s06_gpu0.json",
  "5f56d72ddab8b1a6c288f7f3aeaf48f13bb48536081da9ad68c7aa4e93e5222e"
 ],
 "C40": [
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/jobs/prod_noise_n1_01m_s06_gpu1.json",
  "4412011e404a11268aebb59b26d23af21dc774f48e20540507213d4703de9eb5"
 ],
 "C41": [
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/jobs/prod_noise_n1_01m_s06_gpu0.json",
  "13e5b9e7ff41bd9c99d088b181824b7507f39379bb2c7d82ad24eaef739483fd"
 ],
 "C42": [
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/jobs/prod_noise_n1b_01m_s06_gpu1.json",
  "822199e598d32239c187645f50e41d9b3e6fc925ec1a971cda0215768de0bbd2"
 ],
 "C43": [
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/jobs/prod_noise_n1b_01m_s06_gpu0.json",
  "111c60b393b71e44b058a4941faa18b7633bdef4d030da5fa1c86a13f177a7f3"
 ],
 "C44": [
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/jobs/prod_noise_n2_001m_s06_gpu1.json",
  "029a3bc597a668ec4e10f1e0a155450c4ae0e5af2f3c8566393a3ac38396a9db"
 ],
 "C45": [
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/jobs/prod_noise_n2_001m_s06_gpu0.json",
  "57100a5b2b48192f45aafca7e59c7bcbe1ca8fe90e267f68f6b4396b0b3ad66f"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/route_j.txt').open('x',encoding='utf-8') as out:
    def log(*a):print(*a,file=out,flush=True)
    def eq(k,x,y):
        log(k,'observed',x,'expected',y)
        if x!=y:raise SystemExit(k)
    def pin():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    pin()
    J={}
    for k,(p,h) in P.items():
        b=(T/p).read_bytes()
        eq(k,sha(b),h)
        J[k]=json.loads(b)
    q=J.pop('C29')
    log('Queue keys',sorted(q))
    log('job keys',sorted(J['C34']))
    for k,j in J.items():
        v={a:j.get(a) for a in ('method','amplitude_index','zero','kind','purpose','batch','selection','order','packing','strict') if a!='selection' or j.get(a)=='all'}
        log(k,v,'release present',bool(j.get('release')))
    ids={h:k for k,(p,h) in P.items()}
    tokens={}
    def tag(x):
        if x is None:return 'none'
        if type(x) is str:
            if x in ids:return ids[x]
            if x in ('V','R','-B','-u'):return x
            if x.endswith('.py'):return PurePosixPath(x).name
            if ',' in x and all(y in ids for y in x.split(',')):return ','.join(ids[y] for y in x.split(','))
        return tokens.setdefault(str(x),'#'+str(len(tokens)+1))
    for t in q.get('tasks',[]):
        for lane,v in t.get('on',{}).items():
            cmd=v.get('cmd',[])
            if v.get('job_sha256') in ids or any(str(x).endswith(('judge_noise_prod.py','readback_ledger.py')) for x in cmd):
                log('task',tag(t.get('name')),t.get('kind'),lane,'variant keys',sorted(v),'needs',list(map(tag,v.get('needs',[]))),'job',tag(v.get('job_sha256')),'cmd',list(map(tag,cmd)))
                h=v.get('job_sha256')
                if h in ids and ids[h] in J:
                    j=J[ids[h]]
                    log('binding',ids[h],'name matches task',j.get('name')==t.get('name'),'out',tag(j.get('out')),'job file bound',q.get('files',{}).get(v.get('job'))==h,'program',tag(v.get('program')),'program pin',q.get('files',{}).get(v.get('program')),'list',tag(j.get('windows_jsonl')),'list pin',tag(j.get('windows_jsonl_sha256')))
    for name,h in q.get('files',{}).items():
        if name.endswith(('readback_ledger.py','judge_noise_prod.py','noise_rows.py','compare_ledgers.py')):log('tool',tag(name),h)
    pin()
print('Ordinary queue and job schema only')
