"""28K format. Resolve only inline token category at prepare:137; report fields on source boundary."""
from pathlib import Path
import sys,hashlib,re
W=Path(__file__).resolve().parent
T=W.parents[1]
pins={
 "C3766": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py",
  "45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"
 ],
 "C3765": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/ledger.py",
  "feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567"
 ],
 "C3768": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/history.py",
  "14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f"
 ],
 "C3747": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/scoring.py",
  "0b5cd29df584a2491e69c55aa114da418c5a4c683398e1fcacc778013f9fd07e"
 ],
 "C3780": [
  "cl1332_mtr_nuplan_118/aux_nm_28k/noise06_window.py",
  "d73c14a97dcb6d73dce1fd23f0e7c9c0ba7ad24ee699a9d296d658d637094495"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/keys_format.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,x,y):
        log(k,'observed',x,'expected',y)
        if x!=y:raise SystemExit(k)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    me()
    excerpt={'C3765':[(70,87)],'C3768':[(19,22),(80,84)],'C3747':[(39,49),(110,129)],'C3780':[(108,111),(119,129)]}
    for k,(name,pin) in pins.items():
        b=(T/name).read_bytes()
        eq(k+' '+name,sha(b),pin)
        lines=b.decode('utf-8-sig').splitlines()
        if k=='C3766':
            # Print no line content or location literal. This file is PC code.
            l=lines[136]
            log(k,137,'only matched keywords observed',re.findall(r'csv|t1_b1|cl_?152|cl_?168|(?:\b|_)168\b|delimiter|to_table|convert|export|tabular|write_rows|DictWriter|DictReader',l,re.I),
                'starts with export token',bool(re.match(r'^\s*export\s',l)),'contains GPU query format',bool(re.search(r'--format=csv',l)),'discovery only')
            continue
        for a,z in excerpt[k]:
            for j in range(a,z+1):
                if lines[j-1].strip():log(k,j,lines[j-1])
    me()
    log('Only selected code lines, no payloads or imports. No consumer schema assumed.')
print('28K format identity and order, static')
