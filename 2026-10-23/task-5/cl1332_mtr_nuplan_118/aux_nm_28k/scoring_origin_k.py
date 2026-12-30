"""28K. PC administrative records, no follow-through of links or filesystem discovery."""
from pathlib import Path
import hashlib,sys,json,html,re
W=Path(__file__).resolve().parent
T=W.parents[1]
pins={
 "C3734": [
  "cl_mainline_coord_resume_20261226/takeover/PREP_DEV0607_LAST_MILE_PC_20261228.md",
  "60bc493653d346bf954a473aff174759708fbbc5eb8bb0725b829d4ef9ce87c4"
 ],
 "C3735": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PREP_DEV0607_LAST_MILE_PC_20261228.txt",
  "35aece53aae8d777165b9fc1c7fd97615489e221b55d839df831c4f0039f245b"
 ],
 "C3736": [
  "cl1332_mtr_nuplan_118/exec/REPORT_MTR_NUPLAN_DEV_PREP_20261225.md",
  "29b6448e70a2f15e63d5b03917f9922bb6342a7e0ead32ac74fb9d10ea43b1b3"
 ],
 "C3737": [
  "cl829_mtr_formal_training_entry/exec/mtr_scoring_20261212/ACCEPTANCE_PLAN_SCORING.md",
  "c425496af41111d8c5a08c2ede6ce1ecf54abf6527943044ebfae8ec057aa468"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/scoring_origin_k.txt').open('x',encoding='utf-8') as out:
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

    def pair(d,c):
        r=read(c).splitlines()
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return read(d)
    def select(k,t,rx,lines=(),cap=470):
        for i,line in enumerate(t.splitlines(),1):
            if line.startswith(chr(96)*3+'claims'): break
            if not (i in lines or (rx and re.search(rx,line,re.I))):continue
            if re.search(r'封存|留出|拒件|旧拒|受限|私表|\\ssh_log|日志载荷|\.npy|\.pkl|[\\/]records[\\/]|^\s*C\d+\s*\|',line,re.I):continue
            if not line.strip():continue
            x=re.sub(r'([0-9a-f]{64})','[digest]',line,flags=re.I)
            x=re.sub(r'\x60[^\x60]*[\\/][^\x60]*\x60','[path]',x)
            log(k,'source line',i,x[:cap])

    select('C3734',pair('C3734','C3735'),r'四笔|本次|未发|原岗|委托|受托|专属|授权|许可|次数|同颗|只批|噪声|主账')
    prep=read('C3736')
    select('C3736',prep,r'评分|噪声|授权|权限|专属|受托|读取|保管|站端|批准|托管')
    select('C3737',read('C3737'),r'评分|噪声|授权|权限|受托|专属|读取|保管|批准|托管|真值|行数|作用|影响|一次')
    pins.update({"C3725":["cl_mainline_mtr_nuplan_dev_20261226/GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.md","c7a508bfb2102d0b1266a498b307ffac081aedd20feb4b35eb1c7eea1e80bfc8"],"C3723":["cl_mainline_coord_resume_20261226/takeover/RECEIPT_NUPLAN_DEV_PC_AND_START_EVIDENCE_20261226_r2.md","de2e90067bf43dc0d5e2a98608e608c39c4ec37ec8ec8c61d1986f57e4b4db40"]})
    # Only release/document provenance under the NM desk. No payload or file resolution.
    for k,b in [('C3736',prep),('C3725',read('C3725')),('C3723',read('C3723'))]:
        for i,line in enumerate(b.splitlines(),1):
            fields=line.split(' | ')
            if len(fields)<4 or fields[1]!='sha':continue
            p=fields[2].replace(chr(92),'/')
            if not p.startswith(('T5/cl1332_mtr_nuplan_118/','T5/cl829_mtr_formal_training_entry/exec/mtr_scoring_20261212/','T5/cl_mainline_mtr_nuplan_')):continue
            if re.search(r'log|heldout|private|/records/|/out/|sealed|label|protected|truth',p,re.I):continue
            if not re.search(r'\.py$|/(?:CLAIMS_)?(?:HANDOFF|APPLY|WALK|EVIDENCE|DISPATCH|PLAN_).*?(?:\.md|\.txt)$',p,re.I):continue
            log(k,'cited ordinary name only',i,fields[0],p,fields[3])
    self_check()
    log("No dereference. Extracts are administrative scope only.")
print("28K original scoring scope recorded")
