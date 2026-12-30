"""Lexical locators limited to NM public engineering text, no raw records or private assets."""
import contextlib,sys,hashlib,traceback,re
from pathlib import Path
W=Path(__file__).resolve().parent
T=W.parents[1]
files=[
 "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/REPORT_CL1017_27_NOISE_S06_END_20261213.md",
 "cl1332_mtr_nuplan_118/exec/REPORT_MTR_NUPLAN07_LEDGERS_118_20261224_r2.md",
 "cl1332_mtr_nuplan_118/exec/REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md",
 "cl1332_mtr_nuplan_118/DISPATCH_MTR_NUPLAN_118_20261222.md",
 "cl1332_mtr_nuplan_118/exec/REPORT_MTR_NUPLAN_DEV_PREP_20261225.md",
 "cl1332_mtr_nuplan_118/exec/PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.md",
 "cl829_mtr_formal_training_entry/exec/mtr_noise_20261212/ACCEPTANCE_PLAN_NOISE.md",
 "cl829_mtr_formal_training_entry/exec/mtr_noise_20261212/tools/make_noise_jobs.py",
 "cl829_mtr_formal_training_entry/exec/mtr_scoring_20261212/ACCEPTANCE_PLAN_SCORING.md",
 "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/REPORT_CL1017_27_K4_CERT_ZERO_GATES_S06_20261213.md",
 "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/DELIVERY_CL1017_27_31_S06_PACKAGES_AND_CHAINS_20261212_r2.md",
 "cl1332_mtr_nuplan_118/run_dev08_118_pc01/REPORT_DEV08_I01_r2.md",
 "cl1332_mtr_nuplan_118/run_dev08_118_pc01/REPORT_DEV08_T01_P01_B01.md",
 "cl1332_mtr_nuplan_118/exec/EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md"
]
dirs=[
 "cl829_mtr_formal_training_entry/exec/mtr_noise_20261212",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212",
 "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212",
 "cl829_mtr_formal_training_entry/exec/cl1330_nuplan_pc_20261222",
 "cl1332_mtr_nuplan_118/exec/score_gates",
 "cl1332_mtr_nuplan_118/run_dev08_118_pc01",
 "cl829_mtr_formal_training_entry/exec/mtr_noise_20261212/tools",
 "cl829_mtr_formal_training_entry/exec/mtr_scoring_20261212",
 "cl829_mtr_formal_training_entry/exec/mtr_noise_20261212/remote",
 "cl1332_mtr_nuplan_118",
 "cl1332_mtr_nuplan_118/exec",
 "cl829_mtr_formal_training_entry/exec"
]
sha=lambda b:hashlib.sha256(b).hexdigest()
def eq(k,x,y):
    print(k,"observed",x,"expected",y,flush=True)
    if x!=y:raise ValueError(k)
def main():
    eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    pins=["d4e5f719f1a5683b4a8a01cae62cc8ffa30d4d489f5fc50a5f12d301a0ae127a","5072027865c0d9db633a54d9e28a41c7666e60ac113148dc33ebc798af8cbd14","2c0e4bda4698c4ddd7edc39032ace166f3711eb41dfd667d0bd4668489a7a0e7"]
    for j,rel in enumerate(files):
        p=T/rel
        b=p.read_bytes()
        print('PUBLIC',j,p.name,sha(b))
        if j<len(pins):eq('original '+str(j),sha(b),pins[j])
        keys=[]
        for i,l in enumerate(b.decode('utf-8-sig').splitlines(),1):
            if '~~~claims' in l.replace(chr(96),'~') or '~~~access' in l.replace(chr(96),'~'):break
            if not l.strip() or l.startswith(('|','~~~',chr(96)*3,'C0','SUPERSEDED-OK','[C')):continue
            match=re.search(r'噪|noise|扰动|重测|正幅|幅度|复测|加扰|扰动|perturb|抖动|jitter|移位',l,re.I)
            if match:keys.append(i)
            if not (match or (j==0 and i<74) or (j==1 and i in (10,13,14,17,19,116,117,120,127,131)) or (j==2 and i in (10,12,13,19,38,86,87,91)) or (j==7 and re.search(r'seed|2026100|def |s06|s07|s08|S06|S07|S08',l)) or (j==6 and i<20)):continue
            if re.search('留出|私表|受限|封存|holdout|heldout|sealed|private|控制值|均值|分位|分布|拒件',l,re.I):continue
            if re.search(r'\b(?:rmse|ADE|FDE|RMSE|AUC|p95|stddev|P_diff|loss|p50)\b',l,re.I):continue
            s=re.sub(r'\[C\d+\]','',l)
            s=re.sub(r'(?i)([a-f0-9]{8,})|(?:[A-Z]:|T5)?[\\/][^\s，。；、（）]+|'+chr(96)+r'[^'+chr(96)+r']*'+chr(96),'…',s)
            s=re.sub(r'[A-Za-z0-9_.-]+\.(?:json|tar|txt|npy|npz|gz|csv|bin|parquet|ckpt|tsv)(?:\.\w+)?','…',s)
            s=re.sub(r'(?<![a-zA-Z\d])(?:\d+\.\d+(?:[eE][+-]?\d+)?|[0-9]{3,}(?:,\d+)*|[0-9]+%)(?![a-zA-Z])','…',s)
            s=re.sub(r'\s+',' ',s).strip()
            if s:print(' L'+str(i),s[:230])
        print('topic lines',keys[:50], 'name alone is not acceptance')
    print('Non-recursive administrative name locator. Expected only public document / program names matching the specified topics.')
    for d in dirs:
        names=[p.name for p in sorted((T/d).iterdir(),key=lambda p:p.name) if p.suffix in ('.md','.py') and re.search('noise|retest|perturb|robust|噪|jitter',p.name,re.I) and not re.search('reject|stop|archive|privat|held|seal|protect|old|_ho|womd|testdata',p.name,re.I)]
        print('DIR',d,'topic names',names)
    eq('post',sha(Path(__file__).read_bytes()),sys.argv[1])
if __name__=='__main__':
    with (W/'records/locator_nm.txt').open('x',encoding='utf8') as f,contextlib.redirect_stdout(f),contextlib.redirect_stderr(f):
        try:main()
        except Exception:traceback.print_exc();sys.exit(1)
