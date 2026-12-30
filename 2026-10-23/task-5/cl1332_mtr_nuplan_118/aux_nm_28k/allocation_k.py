"""28K. PC administrative records, no follow-through of links or filesystem discovery."""
from pathlib import Path
import hashlib,sys,json,html,re
W=Path(__file__).resolve().parent
T=W.parents[1]
pins={
 "C3757": [
  "cl783_mtr_design_r10/DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md",
  "e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a"
 ],
 "C3758": [
  "cl783_mtr_design_r10/SIGNATURE_2026-11-30_0228_MTR_DESIGN_R10_r7.md",
  "8846944c4459a832d5f825225d82b2e6d8ffa95006074f9d93e11da92492b8b5"
 ],
 "C3753": [
  "cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md",
  "291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d"
 ],
 "C3750": [
  "cl1332_mtr_nuplan_118/exec/APPLY_MTR_NUPLAN_DEV_SCORING_0607_20261225.md",
  "66124535465b07008b756a505c72d20472b79a1ad79f4db2cc7c42ee20f64771"
 ],
 "C3759": [
  "cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/signatures_v2/SIGNATURE_A_NUPLAN.md",
  ""
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/allocation_k.txt').open('x',encoding='utf-8') as out:
    def log(*a):print(*a,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def read(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b.decode('utf-8-sig')
    def self_check():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    self_check()

    def narrow(k,s,rx,ns=(),limit=1000):
        for i,x in enumerate(s.splitlines(),1):
            if x.startswith(chr(96)*3+'claims'):break
            if not (i in ns or re.search(rx,x,re.I)):continue
            if re.search(r'\.pkl|\.h5|[\\/](home|tmp|ssh_log|records)|留出目录|受限|封存文件|私表',x,re.I):continue
            log(k,i,re.sub(r'[a-f0-9]{64}','[pin]',x,flags=re.I)[:limit])
    t=read('C3753')
    a=read('C3750')
    narrow('C3750',a,r'逐次签|每个用途|转负责人|主账|交统筹',range(30,38))
    narrow('C3753',t,r'^ONLY_28K$',(89,126,167,177,179,228,230,240,242,246,257))
    r10=read('C3757')
    narrow('C3757',r10,r'受托|专用角色|专属|噪声|标签访问|开标签|访问次数|读取次数|噪音|登记次数|独立进程|十五次|15 次|计次|truth.read|noise[- ](only|reader|score)|reader role|trustee|accesses|label access|N1b|N2\b|解锁')
    narrow('C3758',read('C3758'),r'签署|放行|读取|实验|不批|授权|范围|registration|access|sign')
    f=T/pins['C3759'][0]
    log("C3759 administrative signature named in C3750:183 observed file",f.is_file(),"no independent digest assumed")
    if f.is_file():
        b=f.read_bytes()
        log("C3759 source sha",sha(b))
        z=b.decode('utf-8-sig')
        log("C3759 names candidate digest",pins['C3753'][1] in z,"source relationship only")
        narrow('C3759',z,r'签署|授权|signs|binds|access|approved|includes|noise|applies|permission|reader|release|delegate|purpose')
    self_check()
    log('Only signed-scope language. No workload, attempt or access balance inferred.')
print('28K allocation and signature scope captured')
