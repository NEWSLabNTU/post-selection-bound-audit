"""28K. PC administrative records, no follow-through of links or filesystem discovery."""
from pathlib import Path
import hashlib,sys,json,html,re
W=Path(__file__).resolve().parent
T=W.parents[1]
pins={
 "C3750": [
  "cl1332_mtr_nuplan_118/exec/APPLY_MTR_NUPLAN_DEV_SCORING_0607_20261225.md",
  ""
 ],
 "C3751": [
  "cl1332_mtr_nuplan_118/exec/CLAIMS_APPLY_MTR_NUPLAN_DEV_SCORING_0607_20261225.txt",
  ""
 ],
 "C3752": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/cl131/common.py",
  ""
 ],
 "C3753": [
  "cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md",
  ""
 ],
 "C3754": [
  "cl1332_mtr_nuplan_118/aux_nm_28j/records/route_j.txt",
  "16103c5088ed0adccc8d309a4ca51f498c8fe47a2bca8a8d325f4acbad9f9b76"
 ],
 "C3755": [
  "cl1332_mtr_nuplan_118/aux_28i/nm10_i.py",
  "0fb5976966db20030a2953913e57f3eb509f3f88ba02766249d66f6db61470b9"
 ],
 "C3756": [
  "cl1332_mtr_nuplan_118/aux_nm_28j_parent/nm10_parent.py",
  "f0cf5bb84d96e3e8475d1a4e34a4698f8a0531b07d9f1ccc7348ee58673fcebb"
 ],
 "C3746": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/mtr_binding.py",
  "e0e3b3c5b0de9e2d69e91504cee377ddc81750a9dee47be38aaa5f7b43698bde"
 ],
 "C3747": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/scoring.py",
  "0b5cd29df584a2491e69c55aa114da418c5a4c683398e1fcacc778013f9fd07e"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/roles_k.txt').open('x',encoding='utf-8') as out:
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

    def observe(k):
        f=T/pins[k][0]
        log(k,'pointed local path',pins[k][0],'available',f.is_file(),'no current hash assumed')
        if not f.is_file():return ''
        b=f.read_bytes()
        log(k,'source sha',sha(b))
        return b.decode('utf-8-sig')
    def keep(k,s,pat,ns=()):
        for i,v in enumerate(s.splitlines(),1):
            if v.startswith(chr(96)*3+'claims'):break
            if not (i in ns or re.search(pat,v,re.I)):continue
            if re.search(r'\.h5|\.pkl|[/\\](?:home|tmp|mnt|records|ssh_log)|封存|留出|held.?out|sealed|受限|日志文件|秘密',v,re.I):continue
            log(k,i,re.sub(r'[a-f0-9]{64}','[pin]',v,flags=re.I)[:980])
    claim=observe('C3751')
    if claim:
        eq('C3751 end',claim.splitlines()[-1],'RESULT: PASS')
        apply=observe('C3750')
        eq('C3751 filled',[x for x in claim.splitlines() if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+sha((T/pins['C3750'][0]).read_bytes())])
        keep('C3750',apply,r'签字|分工|权限|未用|许可|独立|受托|登记|标签|评分|专用|专属|真值|噪声|用途|负责人|^Action|次数|机会')
    common=observe('C3752')
    if common:
        keep('C3752',common,r'def check_split|purpose|granted|permitted|trustee|unlock|access_id|role|remaining|allow|release')
    v2=observe('C3753')
    m=read('C3746')
    if v2:
        plan=re.search(r"^PLAN_SHA = '([a-f0-9]{64})'",m,re.M)
        log('C3753 relation to C3746 PLAN_SHA observed',bool(plan and sha((T/pins['C3753'][0]).read_bytes())==plan[1]),'descriptive comparison only')
        keep('C3753',v2,r'noise|N1b|N2\b|trustee|scoring access|opening|label access|role|separate access|noise-only|dev access|quota|authorized access|truth read|unseal|access count|专属|受托|噪声|读取次数')
    keep('C3747',read('C3747'),r'loss_row|import.*loss|from .* import|METRICS',range(51,64))
    keep('C3754',read('C3754'),r"^(?:C3[4-9]|C4[0-5]) ")
    keep('C3755',read('C3755'),r'^class Permit|^class Delivery|^def review_nm10|^USES|PENDING_NOISE_PERMIT|PENDING_SCORE_RECEIPT|noise_only|BAD_06_SCOPE|^class Gate|^class Review')
    keep('C3756',read('C3756'),r'^    def (noise|ledger|readback|member|join|gate)|class Verdict|return result,|cause_needed|result = old.review_nm10')
    self_check()
    log('PC admin scope and described interfaces only. No operational calls.')
print("28K role and API references recorded")
