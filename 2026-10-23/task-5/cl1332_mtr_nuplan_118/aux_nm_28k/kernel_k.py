"""28K. PC administrative records, no follow-through of links or filesystem discovery."""
from pathlib import Path
import hashlib,sys,json,html,re
W=Path(__file__).resolve().parent
T=W.parents[1]
pins={
 "C3763": [
  "cl829_mtr_formal_training_entry/exec/mtr_noise_20261212/pkg/noise_rows.py",
  "2c032be31edcaffa6e386410259c72f14bc9f76b9d5771ace5a989d0b3fa9475"
 ],
 "C3764": [
  "cl829_mtr_formal_training_entry/exec/mtr_noise_20261212/pkg/ledger_4090_r3.py",
  "b98bcae8e26bd6cac6a4e3076601a4f3018590922f564bde8ed3f058c2f87865"
 ],
 "C3765": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/ledger.py",
  ""
 ],
 "C3766": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py",
  "45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"
 ],
 "C3767": [
  "cl_mainline_coord_resume_20261226/takeover/FOUR_DECISIONS_28I_r3.md",
  "6a09a4ffc3f0ab538f15eee76a248e2fd56d1e0f1ea447ad52e64c9e50532d77"
 ],
 "C3747": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/scoring.py",
  "0b5cd29df584a2491e69c55aa114da418c5a4c683398e1fcacc778013f9fd07e"
 ],
 "C3744": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/registered_scores.py",
  "74459d6e5716784bdb3c448908eecfb132f72e04295888a5fe9cebfccee887f9"
 ],
 "C3743": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/scoring_entries.py",
  "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
 ],
 "C3760": [
  "cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md",
  "405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/kernel_k.txt').open('x',encoding='utf-8') as out:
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

    import importlib.util
    log("PC synthetic runner numpy discoverable",importlib.util.find_spec('numpy') is not None,"engine choice only")
    def extract(k,s,pat,lines=()):
        for i,v in enumerate(s.splitlines(),1):
            if v.startswith(chr(96)*3+'claims'):break
            if i not in lines and not (pat and re.search(pat,v,re.I)):continue
            if not v.strip() or re.search(r'\.h5|[\\/](home|tmp|mnt|records|ssh_log)|受限路径|留出|[a-f0-9]{52}',v,re.I):continue
            log(k,i,v[:790])
    extract('C3760',read('C3760'),None,[257,261,262,264,265,272,276,278,280,327])
    extract('C3767',read('C3767'),None,[11])
    extract('C3763',read('C3763'),None,(13,39,40,46,47,49,52,55,61,62,63,64,65,76,77,78,81))
    extract('C3764',read('C3764'),None,(32,90,91,97,280))
    f=T/pins['C3765'][0]
    log('C3765 metadata dependency candidate',f.is_file(),'no local installation inferred')
    if f.is_file():
        b=f.read_bytes()
        log('C3765 source sha',sha(b))
        extract('C3765',b.decode('utf-8-sig'),r'^def |^class |slot|cand_id|a_type|kind|i_index|o_slot|kept|prob|top1|\.shape|^    def |traj|S0')
    extract("C3766",read('C3766'),r'cl131|check_split|role|unlock|purpose')
    extract('C3747',read('C3747'),None,[15,16,17,39,52,57,60,61,64,70,73,74,75,76])
    extract('C3744',read('C3744'),None,[7,11,12,13,15,17,20,21,25,27,31,32,45,46,58,73])
    extract('C3743',read('C3743'),r'^def run|require\(mode|purpose =|check_preconditions|ledger_from|open_access|commit\(|score_window')
    self_check()
    log("Only text of approved PC programs and original scope provisions. No import of entry or registered loader.")
print('28K fixed active interfaces located')
