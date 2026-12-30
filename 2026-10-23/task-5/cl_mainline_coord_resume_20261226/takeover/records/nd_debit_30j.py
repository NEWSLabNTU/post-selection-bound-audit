from pathlib import Path
from hashlib import sha256
from types import ModuleType
from datetime import datetime
import time
def checked(path,pin):
    b=Path(path).read_bytes()
    assert sha256(b).hexdigest()==pin
    return b
def module(name,path,pin):
    m=ModuleType(name)
    m.__file__=str(Path(path).resolve(strict=True))
    exec(compile(checked(path,pin),m.__file__,"exec"),m.__dict__)
    return m
F=module("ndframe","cl_mainline_coord_resume_20261226/takeover/records/nd_frame_30a.py","6fa97e6e44591fa37b17b44c7eb2dcc46f3b0e88683bdd298de0e421960f7e63")
B=F.B
meta=checked("cl131_post_seed2_tools/phase_b/ssh_log/12873_10.4.42.241/meta.json","be56e31ab72217de3f774bb56e64ce7416c9833fd8553da9540e1ed178f6134f")
out=checked("cl131_post_seed2_tools/phase_b/ssh_log/12873_10.4.42.241/stdout.txt","7be1fcc96666ae9bce58a4b9e54d1eb1951afff23111a887cfd2971b35143fbd")
err=checked("cl131_post_seed2_tools/phase_b/ssh_log/12873_10.4.42.241/stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855")
scope="58d01c3386593274cf0e7520c1daf9f08d413215b4aceef161e13abeec00cdc4"
checked("cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/HANDOFF_P12_29Q5_r2.md",scope)
assert checked("cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/CLAIMS_HANDOFF_P12_29Q5_r2.txt","1303182744ac3755f488395bcc750d31f720cb064051137151663f6003f813cd").splitlines()[-1]==b"RESULT: PASS"
end=int(datetime.fromisoformat("2026-12-30T16:30:00+08:00").timestamp())*10**9
frame,summary=F.receive(number=12873,stdout=out,stderr=err,meta_raw=meta,wrapper_rc=0,stdout_pin="7be1fcc96666ae9bce58a4b9e54d1eb1951afff23111a887cfd2971b35143fbd",meta_pin="be56e31ab72217de3f774bb56e64ce7416c9833fd8553da9540e1ed178f6134f",end=end,scope_evidence=scope,limits={k:(None,None) for k in B.finite.ROLES})

import json
Q=module('issue','cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/fixed/nd_issue_30i.py','223f2123a5596ace830610ccf940777128703b76dbff296252603d7a86e1582e')
assert sha256(Path(B.__file__).read_bytes()).hexdigest()=='ccb10f5ca53fec7345b070935053a89600dcab5fdcaa7b345bd4789e5b65eb0e'
evidence=sha256(checked('cl_mainline_coord_resume_20261226/takeover/ND_SCOPE_29Q7.md','b6fd7a19c62a1907dc66bf99680482bcb2526cedee9689249b05e88ddea778fe')).hexdigest()
assert checked('cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_SCOPE_29Q7.txt','8530a4117b5500d4c098e38b74d740cef889477ea6c436649ef68e15eaeb90e6').splitlines()[-1]==b"RESULT: PASS"
assert sum(r[1]-r[2] for r in B._base)==12<<30 and sum(r[3] for r in B._base)==208<<20 and sum(r[4] for r in B._base)==704
admit=1798608376774082700
plan,quote=Q.open_plan(B,frame,attempt="P12_ND_29Q09",admitted_ns=admit,evidence=evidence,additional=())
assert quote==B.reservation(plan) and quote['cpu']==23 and quote['resources']['tasks']==8
import os
p=module('held_pack','cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/candidate_30J/pack09.py','37640ee3da9f3c4b34a7e8176f1574f0f7011882769b425d461919bec9f5b936')
j=p.bridge()
j.bind09(Path('cl_mainline_coord_resume_20261226/takeover/records/P12_ND_29Q09_30J_register.json').resolve(strict=True),'dad093104bd8de833fb6ca8fcb8019697b17320be3f9ac7516551f28ae4e7c4d',12873)
registered=j.registered30()
j.desk30(F,Q,frame,existing=(plan,quote))
assert Q.same(registered,quote)
pins={"ol96":["cl131_post_seed2_tools/phase_b/ssh_log/12896_10.4.42.241/stdout.txt","d0f4b786752367625f4e6a5cc70bc94478279f9d36681f0e3a8b07710cbffaa0"],"ml96":["cl131_post_seed2_tools/phase_b/ssh_log/12896_10.4.42.241/meta.json","612e031dd247dc828e5278c547778060483dfccfcb4bc48fd2f630e239448d5b"],"zl96":["cl131_post_seed2_tools/phase_b/ssh_log/12896_10.4.42.241/stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],"rl96":["cl131_post_seed2_tools/phase_b/ssh_log/12896_10.4.42.241/request.txt","a5387dd05edcc4d08d909689e92a6bda80e48f2234367ea6aa44f6808e4f5134"],"ol93":["cl131_post_seed2_tools/phase_b/ssh_log/12893_10.4.42.241/stdout.txt","a3c262f23e33d1ab088166165bd158721193ba1441769e326ed1f527a358b60e"],"ol94":["cl131_post_seed2_tools/phase_b/ssh_log/12894_10.4.42.241/stdout.txt","b81e73a62efb6a87a20d84e9d8415386a3f153baa1c01ca694bc490a5c514036"],"ol91":["cl131_post_seed2_tools/phase_b/ssh_log/12891_10.4.42.241/stdout.txt","134b124cf2e1a3073a98be56233cd3c392fa58f75b35a4a88db603f9d21a9838"],"ol92":["cl131_post_seed2_tools/phase_b/ssh_log/12892_10.4.42.241/stdout.txt","b7956efb9b976e8dfd5d71e836fe1ab9d09f7a35aa714114387c6b7c196dd40f"],"ndco":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/HANDOFF_ND_COST_30C.md","d4703201043136feca6f7d0eb432f2f6c69b53b7d2220cad08ec430d90b14acd"],"ndcc":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/CLAIMS_HANDOFF_ND_COST_30C.txt","ec05012a797143c84278919be30d8b4556bcef225294969e4abfb8f8398c81af"],"k11hc":["cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/CLAIMS_REVIEW_C.txt","ba3f63c2a9aedeae773cb8cd0f570f96caa02975373b2c6b6825cb0505da2a30"],"ND_AUTHORITY_30J":["cl_mainline_coord_resume_20261226/takeover/ND_AUTHORITY_30J.md","07303e4b77534dfd5a95673fdd59a47b0b8987d0f991552262552934bfb8f317"],"cND_AUTHORITY_30J":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_AUTHORITY_30J.txt","640e2aa7cfbe64263f2df8edc6849897c61ac2e5b33e5bfe4b3b614fd49fb41b"],"nr9file":["cl_mainline_coord_resume_20261226/takeover/records/P12_ND_29Q09_30J_register.json","dad093104bd8de833fb6ca8fcb8019697b17320be3f9ac7516551f28ae4e7c4d"],"ndreg09t":["cl_mainline_coord_resume_20261226/takeover/records/nd_register_30j.txt","b690b57b2df4f9a30ce778891715f528c1d6fdb0910cfeb506e214d670b1c7b5"],"nj9":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/candidate_30J/join09.py","63356c8dd39e22cd383430c3aada922950fbf3543553b5638c10565756f94eaa"],"ng9":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/candidate_30J/foreground09.py","7aba9759f721d0f8561d0dd10040db6e3a5be2c83b1035204d4f35bd4dcca8df"],"nn9":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/candidate_30J/dispatch09.ps1","4d225d795302bbb32fa48c3663b5c58c4c8ce9e11f231a952cb053869429765f"],"np9":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/candidate_30J/pack09.py","37640ee3da9f3c4b34a7e8176f1574f0f7011882769b425d461919bec9f5b936"],"ni9":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/candidate_30J/image09.json","fe60dfe6225779f201ffd5b141af7ac3deaed369d84ee8cf58fee585b3c1d0cb"],"n9man":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/candidate_30J/manifest.txt","4cb5153e43edd84e46f50bac19ae6ad2df83e0852e90cea704d3be14beda1030"],"is9":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/records/hold09.txt","4a7092035e73830357c5c2ad788c13db93f2589cdcfdf8ebc6e1f7a8ac89c5c2"],"pu9":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/records/projection09.txt","b4f84b9d086316b2b1d57ab9e45cffd611f0be4302daa632971a15d15f66eb43"],"liveJt":["cl_mainline_coord_resume_20261226/takeover/records/live_30j.txt","66a99a5aed9a610d115d5a492df836ae925d80ed7146b5282ed7ec287af7db2c"],"ndret7":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/HANDOFF_ND_RETURN07.md","296fbdc7d0832cd783b7680637720d96a17dede82ba211913ac208561bc1a083"],"ndret7c":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/CLAIMS_HANDOFF_ND_RETURN07.txt","637d53edcf82a90d171e3c90356855b6580d9d15ba90c915f9c3e8f9c83332e6"],"OBSERVE_P12_ND_30J":["cl_mainline_coord_resume_20261226/takeover/OBSERVE_P12_ND_30J.md","6d4dad21557d52d4e3a4a59c0029b21faef2b3ed43668547044baf56aa1feeed"],"cOBSERVE_P12_ND_30J":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_OBSERVE_P12_ND_30J.txt","26b223363ae8821dbed12c9becde5357ddfdd04c69b8dbf8a3e25805b9c18e85"],"c9":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/custody09.py","77c2f7d95cb70dfa34f89bde2437078ad0b9c39f70ff967c87d7b8999fd6a8ae"],"ev9":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/records/build30j.txt","b7af34fb0797242f34e80016eafe5b44cd319983b26e005c97a272091c1d9ce8"],"nord9":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/candidate_30J/ordinary09.json","b4f34a29c98af5eee15eb6ec04ed623fe79e903ebc7624b5f2be309be9af3aae"],"rev9":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/candidate_30J/revision.diff","8c273e1756812dabf741e50ebd88d1755705555ca6fed0c143062f6a38c92608"],"phase9":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/candidate_30J/phase.py","ee5188afe54e7ef6982c80ae625a5ed2a4e1b9a758cfee58da8f564b0dbc3ee0"],"side9":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/candidate_30J/side4.py","8e6467fae9e401381710938c1106e9376f9a81e0385e3b33ad82200c8adfd356"],"dtpost":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_30a/HANDOFF_DENSE_30A1_r2.md","6b174d9a59e9e5dbf6bf3f01ce45bede36167955446d6c481a4493c1c7e33ed1"],"dtpostc":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_30a/CLAIMS_HANDOFF_DENSE_30A1_r2.txt","15680e04c11669233baf954c933c5a13a6c81378d97db897e0785847afba32ba"],"ejj0":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_P12_30J.md","a257ed4d18f8840cf4d08363462703473a68862818e36b3ae8d891d0f53c8561"],"ejj1":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_P12_30J.txt","c76bf566d02bd6649e0e76eeb19150a0764e58de86563a8dfa04f501a5954381"],"k113j0":["cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/j09/CONFIRM_J.md","76127508fc0c0856d340b851087c8d78809261caa6a2124c3f6b82ad3c54af7a"],"k113j1":["cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/j09/CLAIMS_CONFIRM_J.txt","de9a6ad8e5c1e3899f24c5aebba6ac212e33c9dacae544632beebf6310d121b0"],"nh9":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/HANDOFF_30J.md","b9247029d9d0986a1e933b4a926f438369db1a8743a48354a27ca38d45d5d2f4"],"nc9":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/CLAIMS_HANDOFF_30J.txt","d1e7d0f644d9224996c5e250294049273a164bcbc93a1e4639d3f86718da5771"],"loc8":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/records/locate08i_offset.txt","3b4c0fbf38302f5da54e401c8a3a245b49e22f7f6af08dfc3fb6431e5c176a4c"],"ol95":["cl131_post_seed2_tools/phase_b/ssh_log/12895_10.4.42.241/stdout.txt","63b86dad7f53469e8809493a1a415cf14f644b01af01a673cd2b29a57e313d3c"],"check95t":["cl_mainline_coord_resume_20261226/takeover/records/p09_limits_30j.txt","9fc789ce8014158038f562c65501674f920f765c3b73604b8e3617a0104fb700"]}
raw={k:checked(f,pin) for k,(f,pin) in pins.items()}
for k in ('k11hc','ndcc','cND_AUTHORITY_30J','nc9','k113j1','ejj1','cOBSERVE_P12_ND_30J'):
    assert raw[k].splitlines()[-1]==b'RESULT: PASS'
for k in ('ol93','ol94'):
    assert json.loads(raw[k])['state']=='RUNNING'
snapshot=json.loads(raw['ol96'])
m=json.loads(raw['ml96'])
assert m['rc']==0 and m['n']==12896 and m['host']=='10.4.42.241' and not raw['zl96']
assert m['stdout_sha256']==pins['ol96'][1] and m['request_sha256']==sha256(raw['rl96'].replace(b'\r\n',b'\n')).hexdigest()
u=snapshot['frame']
home=u['home']
assert 23 in u['affinity'] and u['sample']['pid_headroom']>=8 and u['sample']['quota_microcores']>=1000000
assert home['device']==json.loads(out)['frame']['home']['device'] and home['inode']==json.loads(out)['frame']['home']['inode']
# This is a second scheduling estimate, not a change to the original nomination.
# Usable is a simultaneous net sample including the three running trees. Separate future issues are not authorized from this debit.
# Leave the original 8 GiB for fluctuation, retain the full 32 GiB booking (incl. allocator and RSS margin).
# No attribution of any change of available memory to specific jobs.
for prev,cur in [('ol91','ol93'),('ol92','ol94')]:
 a,b=map(lambda k:json.loads(raw[k]),[prev,cur])
 assert b['worker']['peak_rss_bytes']==a['worker']['peak_rss_bytes']
 assert b['worker']['cpu_ticks']>a['worker']['cpu_ticks']
assert b'five and partial desk observed MATCH expected MATCH' in raw['is9']
assert b'independent reviewer30 and actual receipts observed MATCH expected MATCH' in raw['is9']
assert b'unused observed=True expected=True' in raw['is9']
assert {x.split()[0]:x.split()[1] for x in raw['n9man'].decode('utf-8-sig').splitlines() if x.strip()}=={Path(pins[k][0]).name:pins[k][1] for k in ['nn9','np9','ng9','ni9','nj9']}
assert all(pins[k][1].encode() in raw['k113j0'] for k in ['nn9','np9','ng9','ni9','nj9'])
additional_growth_gib={'not_yet_started_other_allocations':0}
free=u['sample']['usable_bytes']
tail=free-((32+8+sum(additional_growth_gib.values()))<<30)
floorbytes=(400+64)<<20
floornodes=1088+128
assert min(tail,home['free_bytes']-floorbytes,home['free_inodes']-floornodes)>=0
rows={}
assert raw['is9'].splitlines()[-1]==b'RESULT: PASS'
for ln in raw['is9'].decode().splitlines():
    z=ln.split()
    if z and z[0] in ('other_control','other_private'):
        assert z[0] not in rows and z[1:9:2]==['gross_bytes','reflected_bytes','gross_nodes','reflected_nodes']
        rows[z[0]]=tuple(map(int,z[2:9:2]))
assert rows=={'other_control':(10063872,0,139,0),'other_private':(65536,0,5,0)}
assert sum(x[0]-x[1] for x in rows.values())==10129408 and sum(x[2]-x[3] for x in rows.values())==144
decision=Q.choose(B,plan,quote,rows=rows,directory_and_metadata_bytes=1<<20,max_decimal_digits=4300,owner_costs_checked=True,deployment_bound=True,observer_bound=True)
root=Path(__file__).resolve().parent
rec=root/'P12_ND_29Q09_30J_debit.json'
termsout=root/'P12_ND_29Q09_30J_terms.json'
def save(path,obj):
    data=json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
    with path.open('xb') as h:
        assert h.write(data)==len(data)
        h.flush()
        os.fsync(h.fileno())
    assert path.read_bytes()==data
    print(path.name,len(data),sha256(data).hexdigest(),flush=True)
assert not rec.exists() and not termsout.exists()
current=time.time_ns()
assert quote['admitted_ns']<=current<end and 0<=current-u['sample']['end_ns']<3600*10**9
save(rec,dict(attempt=plan.attempt,valid_from_ns=current,valid_until_ns=end,registration=j.box(registered),once=1,confirmed_charge=rows,secondary_available=free,extra_growth_estimate_gib=additional_growth_gib,secondary_remainder=tail,running_future_growth='not independently measured; shared headroom, no new parallel bookings here',system_gib=8,external_quota='unknown',pins={k:v[1] for k,v in pins.items()}))
echo=j.decode(json.loads(rec.read_bytes())['registration'])
terms,budget=j.debit_echo(F,Q,plan,decision,echo,registered)
Q.check_terms(quote,terms)
doc=dict(terms=terms,quote=registered,valid_from_ns=current,valid_until_ns=end,floor_bytes=floorbytes,floor_nodes=floornodes)
assert set(doc)|{'grant_bytes','observer','paths'}==p.SECTIONS['desk']
assert Q.same(j.decode(j.box(doc)),doc)
save(termsout,j.box(doc))
print('Single desk debit. No remote execution. Current schedule',free,tail,'CPU',quote['cpu'],'end',end)
