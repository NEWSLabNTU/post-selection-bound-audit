"""Only join declarations inside the queue and job cards. No path traversal."""
from pathlib import Path,PurePosixPath
import hashlib,json,sys
W=Path(__file__).resolve().parent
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
def sha(x):return hashlib.sha256(x).hexdigest()
with (W/'records/parents_j.txt').open('x',encoding='utf-8') as out:
    def log(*a):print(*a,file=out,flush=True)
    def eq(k,x,y):
        log(k,'observed',x,'expected',y)
        if x!=y:raise SystemExit(k)
    def pin():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    pin()
    jobs={}
    for key,(p,h) in P.items():
        b=(W.parents[1]/p).read_bytes()
        eq(key,sha(b),h)
        jobs[h]=json.loads(b)
    q=jobs.pop(P['C29'][1])
    task={t['name']:t for t in q['tasks']}
    log('queue schema',q.get('schema'),'seed type',type(q.get('seed')).__name__,'long seed',q.get('seed')==20261006,'job seed equals queue',all(j['seed']==q.get('seed') for j in jobs.values()))
    for t in task.values():
        for lane,v in t['on'].items():
            h=v.get('job_sha256')
            if h in jobs:
                j=jobs[h]
                core=sha(json.dumps({k:w for k,w in j.items() if k!='release'},sort_keys=True,separators=(',',':')).encode())
                log('variant',next(k for k,(_,s) in P.items() if s==h),'core match',core==v['job_core_sha256'],'release same',j['release']==v['release'],'real mode',j.get('mode')=='real','uuid maps lane',q['cards'][lane]==j['gpu_uuid'],'seed integer',j.get('seed')==20261006)
            c=v.get('cmd',[])
            if len(c)>3 and str(c[2]).endswith(('judge_noise_prod.py','readback_ledger.py')):
                log('cpu',PurePosixPath(c[2]).name,'python prefix',q['python']==c[:1],'command bound',c[2] in q['files'],'needs kinds',[task[x]['kind'] for x in v['needs']],'parents on', [list(task[x]['on']) for x in v['needs']],'alternatives',len(c[4].split(',')) if c[2].endswith('readback_ledger.py') else c[3])
    pin()
print('Ordinary declaration parent types and core identities only')
