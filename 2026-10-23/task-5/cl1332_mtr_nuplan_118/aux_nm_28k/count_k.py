"""28K. PC administrative records, no follow-through of links or filesystem discovery."""
from pathlib import Path
import hashlib,sys,json,html,re
W=Path(__file__).resolve().parent
T=W.parents[1]
pins={
 "C3760": [
  "cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md",
  "405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e"
 ],
 "C3761": [
  "cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md",
  "b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79"
 ],
 "C3762": [
  "cl337_noise_addendum03/NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md",
  "ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504"
 ],
 "C3753": [
  "cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md",
  "291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/count_k.txt').open('x',encoding='utf-8') as out:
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

    v=read('C3753').splitlines()
    for i in [126,127,397]:
        log('C3753',i,v[i-1])
    # Only the identified administrative clauses on dev access and perturbation batch identity.
    for k,line in [('C3760',436),('C3761',439),('C3762',440)]:
        eq(k+' bound by V2',v[line-1].split(' | ')[2:4],pins[k])
        doc=read(k)
        for i,x in enumerate(doc.splitlines(),1):
            if x.startswith(chr(96)*3+'claims'):break
            if re.search(r'\.h5|[\\/](home|tmp|mnt|records|ssh_log)|\b(?:heldout|sealed|WOMD)\b|封存|留出|专用盘|日志路径|受限|私有路径|原始数值',x,re.I):continue
            if not re.search(r'十五|15\s*次|每.*(?:访问|解锁)|第五次|一次.*(?:读取|访问|真值|标签)|每(?:个|颗|次|项|一)?(?:种子|幅|实验|用途|角色).*(?:次|解锁|授权)|开标签|访问|授权|解锁|受托|专属|专用角色|保管|独立进程|权限|读取次数|次数上限|角色|noise[-_ ](?:control|score|read|access)|trustee|opening|access(es)?\b|0\.0?1\s*(?:m|米)|真值.*读|打分.*(分开|单独|同一|程序|噪声|专用)|N1b.*(?:前缀|同次)|标签.*(?:读|开|碰|日志|审计)',x,re.I):continue
            log(k,i,re.sub(r'[0-9a-f]{64}','[pin]',x,flags=re.I)[:830])
    self_check()
    log("Source clauses for purposes and counts only. No launch, no quota balance inspected.")
print("28K registered access clauses captured")
