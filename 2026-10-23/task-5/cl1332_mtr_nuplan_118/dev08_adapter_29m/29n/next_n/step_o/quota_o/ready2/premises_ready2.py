"""29O P12 and P06 local engineering. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[6]
pins={
 "C8700": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_PREP_LIVE_LINKS_29O.md",
  "71dab0e3cdd06edab71606e4262862c4d4160c4b21691e436d59461e08fde57d"
 ],
 "C8701": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_PREP_LIVE_LINKS_29O.txt",
  "3f67eee2372fb98f68883a1a0f93dbfbdde4d4eb7a7a9d0591bcbea83defd637"
 ],
 "C13": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "C27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "C4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "C5800": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json",
  "4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"
 ],
 "C6245": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/CLAIMS_HANDOFF_WF_CG_DEV_29N.txt",
  "4630df4ad35ec7815301ba1f71376a069b357eb4cf8813f90230753b2d70e40d"
 ],
 "C6391": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_CG_real_29o.json",
  "39c4ba35b2fdbea4eebca9f6c3c01a8ccd07cca00f8f484b446da900884b0760"
 ],
 "C6392": [
  "cl_mainline_coord_resume_20261226/takeover/CG_DEV_PREP_AFTER_DECISION_29O.md",
  "bb1cd75d1f713700acc92fcbd15bbfad0d10fc0116d24a8a607e86f068305833"
 ],
 "C6482": [
  "cl_mainline_coord_resume_20261226/takeover/P09_JOIN_P12_ADMISSION_29O.md",
  "941485d5b9cf1d1cd0bb1289a1d9fdc15f8cce89b130094b708f9514cb365005"
 ],
 "C5827": [
  "cl1332_mtr_nuplan_118/exec/EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md",
  "10ea32c60c2455005ba1a52440c0550e9c0d087d931376eaa0dce82253a16bc2"
 ],
 "C5833": [
  "cl_mainline_mtr_nuplan_dev_20261226/GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.md",
  "c7a508bfb2102d0b1266a498b307ffac081aedd20feb4b35eb1c7eea1e80bfc8"
 ],
 "C6328": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/HANDOFF_P06_SOFT_N.md",
  "ae59dc5afc3c4878f59e8a9e9380883c8e6c628cdee64e0d7ec38a8f3d9e9920"
 ],
 "C6330": [
  "cl_mainline_coord_resume_20261226/takeover/P06_CURRENT_BASE_AND_P12_MEASURE_29O.md",
  "6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec"
 ],
 "C6513": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/HANDOFF_P06_CURRENT_O.md",
  "1dcb2c4179fa45a53b1272d05285b70f7b6f935891866165edf74023d1e86897"
 ],
 "C6514": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/CLAIMS_HANDOFF_P06_CURRENT_O.txt",
  "75d3eddd7d0faced731c1554070e871651f74c90123bd023e45a043a655585f3"
 ],
 "C6515": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/entry_current_o.py",
  "f8c8973f9afe8faec12ff7d533d5be9a10896caf95890e1a42763a81dd75f9e3"
 ],
 "C6516": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/records/accept_current_o.txt",
  "ced43b9c950a7f334c70b45a1c34d8feabdca4b9d8aa9d291c13a6adf388a4df"
 ],
 "C6533": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/HANDOFF_INSTALL_CONTACT_08.md",
  "5ae507c954d9df5a593f7c656bfc7df71bfc06714ed604a747898857d74f423f"
 ],
 "C6534": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/CLAIMS_HANDOFF_INSTALL_CONTACT_08.txt",
  "287615d554000dca8331e73ab8a0b8e82d49ad2724b54b0ad3b8d8e6e2dcba16"
 ],
 "C6576": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/HANDOFF_QUOTA_O.md",
  "4ab1c7ed5b9ef71bf105f1671d161e000d73976750daf3d46a449b436967730e"
 ],
 "C6577": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/CLAIMS_HANDOFF_QUOTA_O.txt",
  "ed240286f16c164022e9dc513fc933cf3b62e090f5d38d03e33cf2dce6cc73bc"
 ],
 "C6366": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/capacity_29o.sh",
  "fca4b4cbc9bbb9cfe54214fb7a9622b45c7c819ae0666e5a83c18c38220782a8"
 ],
 "C6443": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/resource_o.py",
  "14e0de458f360777209b7bf3ce658a53340f03d34896bc9d131cbbce6c340b40"
 ],
 "C8606": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/fd_effective.py",
  "e5567608c119ead13c3cf6eee6cd12f108ab92d9271264b3f92e2493299845d7"
 ],
 "C3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
(W/'records').mkdir(exist_ok=True)
with (W/'records/premises_ready2.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    me()
    pair("C8700","C8701")
    for k in pins:
        if k not in ("C8700","C8701"):raw(k)
    for i in (6513,6533,6576):pair("C"+str(i),"C"+str(i+1))
    for k,h in [('C1800','32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd'),
                ('C6513','1dcb2c4179fa45a53b1272d05285b70f7b6f935891866165edf74023d1e86897'),
                ('C6533','5ae507c954d9df5a593f7c656bfc7df71bfc06714ed604a747898857d74f423f'),
                ('C6576','4ab1c7ed5b9ef71bf105f1671d161e000d73976750daf3d46a449b436967730e')]:
        eq('direct '+k,pins[k][1],h)
    for k in ('C1800','C6533'):
        for i,t in enumerate(lines(k),1):
            if t.startswith('```claims'):break
            log(k,i,t)
    me()
    log('RESULT: PASS')
