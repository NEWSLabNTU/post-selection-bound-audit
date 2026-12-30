"""28K. PC administrative records, no follow-through of links or filesystem discovery."""
from pathlib import Path
import hashlib,sys,json,html,re
W=Path(__file__).resolve().parent
T=W.parents[1]
pins={
 "C3740": [
  "cl1332_mtr_nuplan_118/exec/WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md",
  "bdfd614325522acca5300bdc8be1ea93abcac7d07d0c540bebce20d20dbf740e"
 ],
 "C3741": [
  "cl1332_mtr_nuplan_118/exec/EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md",
  "10ea32c60c2455005ba1a52440c0550e9c0d087d931376eaa0dce82253a16bc2"
 ],
 "C3742": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/access_io.py",
  "bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"
 ],
 "C3743": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/scoring_entries.py",
  "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
 ],
 "C3744": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/registered_scores.py",
  "74459d6e5716784bdb3c448908eecfb132f72e04295888a5fe9cebfccee887f9"
 ],
 "C3745": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/preconditions.py",
  "f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60"
 ],
 "C3746": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/mtr_binding.py",
  "e0e3b3c5b0de9e2d69e91504cee377ddc81750a9dee47be38aaa5f7b43698bde"
 ],
 "C3747": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/scoring.py",
  "0b5cd29df584a2491e69c55aa114da418c5a4c683398e1fcacc778013f9fd07e"
 ],
 "C3748": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md",
  "223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365"
 ],
 "C3749": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/CLAIMS_HANDOFF_DEV0607_PC26.txt",
  "0f8cad226b756bea421188d90f215e1ea1e3b95aa47574f06a746b55cba7bafc"
 ],
 "C3731": [
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/DELIVERY_CL1017_27_31_S06_PACKAGES_AND_CHAINS_20261212_r2.md",
  "d56c68d50aaf59abc8fd3abc9d44e0cde00c907d7b2efe9833be35edcfccecdd"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/program_k.txt').open('x',encoding='utf-8') as out:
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

    select('C3748',pair('C3748','C3749'),r'受托|专属|分工|噪声|次数|读取权|实名|专用|限次|独占|重来')
    for k in ['C3740','C3741']:
        select(k,read(k),r'受托|专属|独立|每次|次数|只有|指定|许可|批准|已用|机会|授权|签字|噪声|标签|角色|只读|主评分|主账|未读|独占|工程|用途|四笔|目的|旧批|重读|另批|同次|仅限')
    select("C3731",read('C3731'),r'N1|N2|零幅|非零|正幅|评分|标签|噪声|批准|科研|共用|真值')
    for i in range(3742,3748):
        k='C'+str(i)
        t=read(k)
        log(k,'public code, non-executing function and scope selectors; noise tokens observed',len(re.findall('noise',t,re.I)),'no target count')
        for num,line in enumerate(t.splitlines(),1):
            if not re.search(r'^def |^class |^    def |(?:noise|purpose|grantee|role|trustee|visit|remaining|counter|^ALLOWED|^USES|once|permitted|principal|log_id|noise_score|noise_impact|用途|噪声|受托)',line,re.I):continue
            if re.search(r'[/\\]|[a-f0-9]{32}|\.npz|\.h5|[0-9]{1,3}\.[0-9]{1,3}\.',line,re.I) and not line.lstrip().startswith('def '): continue
            log(k,num,line[:180])
    self_check()
    log("Source only. No importing registered entry points and no data or operational logs.")
print('28K scoring entry declarations recorded')
