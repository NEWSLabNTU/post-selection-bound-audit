"""29O P12 and P06 local engineering. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[4]
pins={
 "C8400": [
  "cl_mainline_coord_resume_20261226/takeover/P06_CURRENT_BASE_AND_P12_MEASURE_29O.md",
  "6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec"
 ],
 "C8401": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt",
  "0ccc85c664d1dc2d7e015de6fd09761acc96002d77b2e475bb6f784cb190b318"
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
 "C4622": [
  "cl_mainline_coord_resume_20261226/takeover/P06_VOLUME_ORDER_29J.md",
  "ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb"
 ],
 "C5042": [
  "cl_mainline_coord_resume_20261226/takeover/P06_P09_ORIGIN_29K.md",
  "1c499e9671f60f26cbda58f5e810cf26cc6a15fb1a7e8a86b7d69baaf863976d"
 ],
 "C5597": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/HANDOFF_P06_DEPLOY_29L.md",
  "ab8b4210379643924121ef1a2f80d3d091f3c1d3d9030a8fdb6f4fc96d68877c"
 ],
 "C5800": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json",
  "4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"
 ],
 "C5820": [
  "cl131_post_seed2_tools/SHA256SUMS_CL131_A.txt",
  "ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd"
 ],
 "C5827": [
  "cl1332_mtr_nuplan_118/exec/EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md",
  "10ea32c60c2455005ba1a52440c0550e9c0d087d931376eaa0dce82253a16bc2"
 ],
 "C5832": [
  "cl_mainline_coord_resume_20261226/takeover/records/bind131_29n.txt",
  "6c828e0d7c9e88219346b580fa2b7c5a0d67f778a973c27958a77e5ff02d128c"
 ],
 "C5833": [
  "cl_mainline_mtr_nuplan_dev_20261226/GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.md",
  "c7a508bfb2102d0b1266a498b307ffac081aedd20feb4b35eb1c7eea1e80bfc8"
 ],
 "C5878": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_BIND_AND_PREP_29N.md",
  "74f6c68806aef20d0b156072a22fe2eb3b953e4fc5bde1fd975dc8b6c3727287"
 ],
 "C5934": [
  "cl_mainline_coord_resume_20261226/takeover/p06_later_29n/envpath/HANDOFF_P06_ENVPATH_29N.md",
  "bbc0111f9cd1f70fddc39396815ae9e37851908bc764ecc55b6e269e84904fcf"
 ],
 "C6137": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/HANDOFF_RUNTIME.md",
  "783912e2d5ac3926ae669cbcd544d015a16981f6af331976b061c116280513d9"
 ],
 "C6139": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/capacity_29n.sh",
  "1b524cce5f8703ef36f9a1a318ebb16c85717a8501a210a6cf2529172c40f4ad"
 ],
 "C6170": [
  "cl_mainline_coord_resume_20261226/takeover/P12_RESOURCE_ONLY_29N.md",
  "2071d874f195c060079bcf968af81732d5cd87908cab5a02e0c1c2bd2add8541"
 ],
 "C6191": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12835_10.4.42.241/stdout.txt",
  "d4832d31a484d80a480f61d3b6fe9831a39e1dae7fb6490dc7f4aa76be41a9d7"
 ],
 "C6196": [
  "cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md",
  "60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945"
 ],
 "C6210": [
  "cl_mainline_coord_resume_20261226/takeover/P06_08_P09_NEXT_29N.md",
  "e0514c4260ee8b36bb33e63d172bc46a84f79bec64a8b999d41c189597fb1ad6"
 ],
 "C6294": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/joint_budget.py",
  "7f87b933d6c139f914f0629bb45fc169b5e85a3bb798af59acafbfcb563838a6"
 ],
 "C6301": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/HANDOFF_DENSE_29N.md",
  "73714deff258d36a7833680250272305875fee3ec3b519ea023bc1b0a0c6b7ce"
 ],
 "C6304": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/CALLS_29O.txt",
  "36431f8aba244718a8ada56c9699f48663f2a6617ff7088f9a8defecea793959"
 ],
 "C6305": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/launch_dense.py",
  "a287e5c5b417d07b9e758d0fc94e8e1e447aa9bd1d90e88de1aeedea50a4d440"
 ],
 "C6309": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/HANDOFF_29O.md",
  "e9439793c4b294e3d5443de28a8f14d11136f5ac52ee20b5613920ab17203136"
 ],
 "C6324": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/records/ORIGIN_REQUEST_N.json",
  "4422a5ffb94d330c87db37c6b27b754137d9d9d28e7b6f8b623cd3a6b4d430b8"
 ],
 "C6325": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/records/accept_soft_n.txt",
  "f47ef5d5fd0d92ed002060c75397eeafd12c51e33e4d1161e64957af31de73f2"
 ],
 "C6328": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/HANDOFF_P06_SOFT_N.md",
  "ae59dc5afc3c4878f59e8a9e9380883c8e6c628cdee64e0d7ec38a8f3d9e9920"
 ],
 "C6329": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/CLAIMS_HANDOFF_P06_SOFT_N.txt",
  "239b84ddcbd5ce6d6bdf52154c9598f71f6d830e17e3a329ecf6f95a1a6ff088"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
(W/'records').mkdir(exist_ok=True)
with (W/'records/premises_o.txt').open('x',encoding='utf-8') as out:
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
    q=pair('C8400','C8401')
    b=[r.split(' | ') for r in q if ' | sha | ' in r]
    eq('unique order bindings',len({r[0] for r in b}),len(b))
    for k,kind,name,h in b:
        eq(k+' declared',pins[k],[name.replace(chr(92),'/')[3:],h])
        raw(k)
    pair('C6328','C6329')
    eq('prior sample is historical',pins['C6191'][0].split('/')[-1],'stdout.txt')
    me()
    log('RESULT: PASS')
