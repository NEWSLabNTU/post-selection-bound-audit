"""28K format. Static review of the exact named N10 PC Python sources only."""
from pathlib import Path
import ast,hashlib,re,sys,json
W=Path(__file__).resolve().parent
T=W.parents[1]
pins={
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
 "C3755": [
  "cl1332_mtr_nuplan_118/aux_28i/nm10_i.py",
  "0fb5976966db20030a2953913e57f3eb509f3f88ba02766249d66f6db61470b9"
 ],
 "C3756": [
  "cl1332_mtr_nuplan_118/aux_nm_28j_parent/nm10_parent.py",
  "f0cf5bb84d96e3e8475d1a4e34a4698f8a0531b07d9f1ccc7348ee58673fcebb"
 ],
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
  "feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567"
 ],
 "C3766": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py",
  "45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"
 ],
 "C3768": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/history.py",
  "14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f"
 ],
 "C3780": [
  "cl1332_mtr_nuplan_118/aux_nm_28k/noise06_window.py",
  "d73c14a97dcb6d73dce1fd23f0e7c9c0ba7ad24ee699a9d296d658d637094495"
 ]
}
note=["cl_mainline_coord_resume_20261226/takeover/records/nmk_interface_28k.json","c1c007a4144f15a0fec8fbe81904771d50f9dc849eef66888dff07c75133a2ed"]
def sha(x):return hashlib.sha256(x).hexdigest()
with (W/'records/trace_format.txt').open('x',encoding='utf-8') as of:
    def log(*args):print(*args,file=of,flush=True)
    def eq(name,a,b):
        log(name,'observed',a,'expected',b)
        if a!=b:raise SystemExit(name)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    me()
    n=(T/note[0]).read_bytes()
    eq('C4002',sha(n),note[1])
    log('C4002 this assignment only',json.loads(n.decode('utf-8-sig'))['note'])
    # Discovery, not a pass/fail assertion of the existence of a consumer.
    token=re.compile(r'csv|t1_b1|cl_?152|cl_?168|(?:\b|_)168\b|delimiter|to_table|convert|export|tabular|write_rows|DictWriter|DictReader',re.I)
    suppress=re.compile(r'(?:[a-f0-9]{50}|(?:/home|/mnt|/tmp|\.h5|ssh_log|\.pem|private|heldout|留出))',re.I)
    detail={'C3744':[(11,46),(89,137)], 'C3747':[(15,17),(52,76),(139,153),(156,174)],
            'C3765':[(35,37)],'C3768':[(55,77)]}
    structure=re.compile(r'(?i)(?:\bACTIONS\.jsonl|\bWINDOWS\.jsonl|\bscorefiles\b|\.collect\(|\.commit\(|\bdef (?:canonical|action_rows|window_best|read_action\w*|read_score\w*|score_window)|\.windows\s*=|window_order|\.sort\(|canonical\(|\bG_del_mm\b|\bG_fill_mm\b)')
    for k,(name,expected) in pins.items():
        code=(T/name).read_bytes()
        eq(k+' '+name,sha(code),expected)
        lines=code.decode('utf-8-sig').splitlines()
        tree=ast.parse(code,filename=name)
        log(k,'definitions',[(p.name,p.lineno) for p in ast.walk(tree) if isinstance(p,(ast.ClassDef,ast.FunctionDef))])
        log(k,'import names',[(p.lineno,p.module,[a.name for a in p.names]) if isinstance(p,ast.ImportFrom)
              else (p.lineno,[a.name for a in p.names]) for p in ast.walk(tree) if isinstance(p,(ast.ImportFrom,ast.Import))])
        hits=[i for i,l in enumerate(lines,1) if token.search(l)]
        log(k,'format or converter lexical locations observed',hits,'discovery only')
        for i,line in enumerate(lines,1):
            if not line.strip():continue
            if i not in hits and not structure.search(line) and not any(a<=i<=b for a,b in detail.get(k,())):continue
            if suppress.search(line):
                log(k,i,'line omitted by administrative filter')
            else:
                log(k,i,line[:400])
    me()
    log('Source count',len(pins),'direct ordinary PC files. No imports executed, directories listed, fixtures, ledgers, logs or other domains opened.')
print('N10 format source scope only')
