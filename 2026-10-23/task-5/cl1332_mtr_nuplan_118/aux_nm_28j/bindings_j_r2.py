"""Administrative links, never dereference the signed listing or a run."""
from pathlib import Path
import re,json,hashlib,sys
W=Path(__file__).resolve().parent
P={
 "catalogue": [
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/DELIVERY_CL1017_27_31_S06_PACKAGES_AND_CHAINS_20261212_r2.md",
  "d56c68d50aaf59abc8fd3abc9d44e0cde00c907d7b2efe9833be35edcfccecdd"
 ],
 "up8": [
  "cl1332_mtr_nuplan_118/exec/CLAIMS_REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.txt",
  "b81863d2a71a084084035e2b2abe292c39f9a06c11a76607d68ef7c33a1bb9b8"
 ],
 "build": [
  "cl829_mtr_formal_training_entry/exec/mtr_dev_input_20261212/DELIVERY_CL1017_20_DEV_INPUT_20261212.md",
  "cad55aac5b562b58c556d9511e1d203d6f31f3332a1fab269042aa7a28c5d2ab"
 ],
 "page": [
  "cl1332_mtr_nuplan_118/exec/PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.md",
  "32cc40eafc56e1730499f85e952154b02aed57f2464b72d15c81a9530b8bd5e4"
 ],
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
with (W/'records/bindings_j_r2.txt').open('x',encoding='utf-8') as out:
    def log(*a):print(*a,file=out,flush=True)
    def eq(k,x,y):
        log(k,'observed',x,'expected',y)
        if x!=y:raise SystemExit(k)
    def pin():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    pin()
    S={}
    for key,(p,h) in P.items():
        b=(W.parents[1]/p).read_bytes()
        eq(key,sha(b),h)
        S[key]=b.decode('utf-8-sig').splitlines()
    c11=S['build'][62].split(' | ')
    eq('build claim',c11[:2],['C11','sha'])
    target=c11[3]
    q=json.loads('\n'.join(S['C29']))
    rb=[v['cmd'] for t in q['tasks'] for v in t.get('on',{}).values() if len(v.get('cmd',[]))==10 and v['cmd'][2].endswith('/readback_ledger.py')]
    v=[v['cmd'] for t in q['tasks'] for v in t.get('on',{}).values() if len(v.get('cmd',[]))==9 and v['cmd'][2].endswith('/judge_noise_prod.py')]
    for c in rb:
        log('06 readback external single or dual',len(c[4].split(',')),'formal reference of', [g[3] for g in v if g[4]==c[3]],'listing equals C11 observed',c[6]==target,'expected if linked',True)
    for k in P:
        if k.startswith('C') and k!='C29':
            j=json.loads('\n'.join(S[k]))
            log(k,'listing equals C11 observed',j.get('windows_jsonl_sha256')==target,'expected if linked',True)
    for key in ('page','up8','catalogue'):
        for i,s in enumerate(S[key],1):
            if re.search(r'(?i)held|private|protect|lock|sealed|truth|secret|reject|refus|\.log|ssh_log|/out/|封存|留出|标签|受限|拒',s):continue
            tags=re.findall(r'(?i)(?:ledger_4090|readback_ledger|judge_noise|chain118|start_prod|launch_prod|chain_prod|queue_s08)[a-z0-9_.-]*\.(?:sh|py|json)\b',s)
            if tags:log(key,'line',i,'producer references',tags,'ids',re.findall(r'\bC[0-9]+\b',s))
            if key=='up8' and (i in (48,49) or i in (4,5)):
                log(key,'administrative receipt line',i,s.split(' ',2)[:2],'match marker','MATCH' in s)
    log('Conditional comparisons of programme references only. No release, job execution or actual view inferred.')
    pin()
print('List references and designated program names')
