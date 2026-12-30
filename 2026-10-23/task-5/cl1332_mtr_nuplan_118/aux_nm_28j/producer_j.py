"""New producer edges from an administrative package handoff and original page, not their targets."""
from pathlib import Path
import hashlib,sys,re
W=Path(__file__).resolve().parent
T=W.parents[1]
def sha(b):return hashlib.sha256(b).hexdigest()
def allow(x):
    return (x.startswith(('cl829_mtr_formal_training_entry/exec/','cl1332_mtr_nuplan_118/exec/'))
            and re.fullmatch(r'[A-Za-z0-9_./-]+',x) and not re.search(r'(?i)cl1330_mt|heldout|holdout|protect|private|refus|denied|unsafe|reject|sealed|truth|/records/|locked|/out/|/log|ssh_|womd|keytable|archive|attempt',x))
with (W/'records/producer_j.txt').open('x',encoding='utf-8') as f:
    def log(*a):print(*a,file=f,flush=True)
    def pin():
        h=sha(Path(__file__).read_bytes())
        log("self observed",h,"expected",sys.argv[1])
        if h!=sys.argv[1]:raise SystemExit('self')
    pin()
    for key,rel in [('package','cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/DELIVERY_CL1017_27_31_S06_PACKAGES_AND_CHAINS_20261212_r2.md'),('page','cl1332_mtr_nuplan_118/exec/PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.md')]:
        raw=(T/rel).read_bytes()
        log('index',key,rel,sha(raw))
        for j,line in enumerate(raw.decode('utf-8-sig').splitlines(),1):
            m=re.match(r'^(C\d+) \| (?:sha|exec) \| T5\\(.+?\.(?:py|sh)) \| ([a-f0-9]{64})$',line)
            if m and allow(m[2].replace(chr(92),'/')):
                log('program',key,j,m[1],m[2].replace(chr(92),'/'),m[3])
            if line.startswith(('C','N')) and ' | ' in line:continue
            tags=re.findall(r'(?i)N1b|N1|N2|CL1017|噪声|专用|启动|只做|另批|部署|读回|业主|正式账|证书账|零幅|正幅|订单|放行|签收|演练|仅限|未发|未获|核对|接收|收件|预备|候选|全量|申请|生产|尚未|另行|限制|不做|不含|控制',line)
            refs=re.findall(r'\bC[0-9]+\b',line)
            names=[i for i in re.findall(r'[\w.-]+[.](?:py|sh)\b',line) if re.fullmatch('[a-zA-Z0-9_.-]+',i)]
            if tags or names:log('locations only',key,j,','.join(tags),','.join(names),','.join(refs))
    log('No run, original job output, embedded script destination, old refusal or result examined.')
    pin()
print('Producer index links only')
