"""28K. PC administrative records, no follow-through of links or filesystem discovery."""
from pathlib import Path
import hashlib,sys,json,html,re
W=Path(__file__).resolve().parent
T=W.parents[1]
pins={
 "C3765": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/ledger.py",
  "feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567"
 ],
 "C3768": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/history.py",
  ""
 ],
 "C3742": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/access_io.py",
  "bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"
 ],
 "C3743": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/scoring_entries.py",
  "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
 ],
 "C3753": [
  "cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md",
  "291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/action_k.txt').open('x',encoding='utf-8') as out:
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

    f=T/pins['C3768'][0]
    log("own history.py definition named by C3765:13",f.is_file(),"optional location only")
    if f.is_file():
        import ast
        b=f.read_bytes()
        log('C3768 source sha',sha(b))
        s=b.decode('utf-8-sig')
        for node in ast.parse(s).body:
            if getattr(node,'name','') in ['Action','actions_for'] or (isinstance(node,(ast.Assign,ast.AnnAssign)) and re.match(r'^(K|SLOTS|Action)\b',s.splitlines()[node.lineno-1])):
                for i in range(node.lineno,node.end_lineno+1):log('C3768',i,s.splitlines()[i-1])
    for k,ns in [('C3765',(13,18,23,35,36,37,40,50,63,96,97,98)),('C3742',(14,37,38,42,51,52,53,54,110,111,142)),('C3743',(57,91,116,124,128)),('C3753',(54,))]:
        txt=read(k).splitlines()
        for i in ns: log(k,i,txt[i-1])
    self_check()
    log("Only code definitions and signed identities, not actual usage.")
print("28K action semantics captured")
