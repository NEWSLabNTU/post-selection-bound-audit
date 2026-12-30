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
Q=module('issue','cl_mainline_coord_resume_20261226/takeover/records/nd_issue_30a.py','4a78ec0124c73617a598a951d1c4fcca99b006bfdfcea9f14fbb12616d95a6c7')
assert sha256(Path(B.__file__).read_bytes()).hexdigest()=='ccb10f5ca53fec7345b070935053a89600dcab5fdcaa7b345bd4789e5b65eb0e'
evidence=sha256(checked('cl_mainline_coord_resume_20261226/takeover/ND_SCOPE_29Q7.md','b6fd7a19c62a1907dc66bf99680482bcb2526cedee9689249b05e88ddea778fe')).hexdigest()
assert checked('cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_SCOPE_29Q7.txt','8530a4117b5500d4c098e38b74d740cef889477ea6c436649ef68e15eaeb90e6').splitlines()[-1]==b"RESULT: PASS"
assert sum(r[1]-r[2] for r in B._base)==12<<30 and sum(r[3] for r in B._base)==208<<20 and sum(r[4] for r in B._base)==704
admit=time.time_ns()
plan,quote=Q.open_plan(B,frame,attempt="P12_ND_29Q10",admitted_ns=admit,evidence=evidence,additional=())
assert quote==B.reservation(plan) and quote['cpu']==23 and quote['resources']['tasks']==8
import os
for k,(p,g) in {"ND_AUTHORITY_30L":["cl_mainline_coord_resume_20261226/takeover/ND_AUTHORITY_30L.md","ba134d1f07f98330bf3d739b09aa883acff8ee6dd24e4024a9b919fa662cf941"],"cND_AUTHORITY_30L":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_AUTHORITY_30L.txt","d1f21a2821f7b436e7b95da2a41f84de5004483acbf9abde4d8c064723182107"],"ND_RUN_30J":["cl_mainline_coord_resume_20261226/takeover/ND_RUN_30J.md","d725fdc2c815bbce48fa59b922e893ce4327c99b712d7c4a8e4e032ce9caf4c4"],"cND_RUN_30J":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_RUN_30J.txt","cc7be3e96be4906fce8bdc3b508c03e3fb43255b97c87ad016ac5d5db7fdb280"],"nstop9":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/HANDOFF_ND_ADMIN09K.md","9b43c41abcacab87b1fc453e78d8d7c7421318672dbca8307c02542f09d82771"],"nstop9c":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/CLAIMS_HANDOFF_ND_ADMIN09K.txt","8ed0543d377b6978cc4f67259a0dd9914f026e53bf1184f9f37cc0e92ea13a57"],"nr9file":["cl_mainline_coord_resume_20261226/takeover/records/P12_ND_29Q09_30J_register.json","dad093104bd8de833fb6ca8fcb8019697b17320be3f9ac7516551f28ae4e7c4d"],"ng9":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/candidate_30J/foreground09.py","7aba9759f721d0f8561d0dd10040db6e3a5be2c83b1035204d4f35bd4dcca8df"],"ol96":["cl131_post_seed2_tools/phase_b/ssh_log/12896_10.4.42.241/stdout.txt","d0f4b786752367625f4e6a5cc70bc94478279f9d36681f0e3a8b07710cbffaa0"],"ml96":["cl131_post_seed2_tools/phase_b/ssh_log/12896_10.4.42.241/meta.json","612e031dd247dc828e5278c547778060483dfccfcb4bc48fd2f630e239448d5b"],"ol95":["cl131_post_seed2_tools/phase_b/ssh_log/12895_10.4.42.241/stdout.txt","63b86dad7f53469e8809493a1a415cf14f644b01af01a673cd2b29a57e313d3c"],"ml95":["cl131_post_seed2_tools/phase_b/ssh_log/12895_10.4.42.241/meta.json","8ad92c27745c14676f869cb87f0373e3cbeb9f53c15de3ecdf49283f2e26b293"],"liveKt":["cl_mainline_coord_resume_20261226/takeover/records/live_30k.txt","e417d21bc508816db811992b8f0ed9c330822c9516c71ee95f530720e054da5d"]}.items():
    b=checked(p,g)
    if k in ('cND_AUTHORITY_30L','nstop9c','cND_RUN_30J'): assert b.splitlines()[-1]==b'RESULT: PASS'
    if k=='nstop9': assert b'deny_imports' in b and b'13:49:33' in b
    if k=='ol96': assert 'frame' in json.loads(b)
    if k=='ml96': assert json.loads(b)['rc']==0
reg=Path(__file__).resolve().parent/'P12_ND_29Q10_30L_register.json'
data=json.dumps(quote,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
with reg.open('xb') as f:
    assert f.write(data)==len(data)
    f.flush()
    os.fsync(f.fileno())
assert reg.read_bytes()==data
print('Allocation projection only. Existing baseline 12873. Require current availability before live debit.')
print(plan.attempt, admit, quote['admitted_ns'], quote['expires_ns'],len(data),sha256(data).hexdigest())
