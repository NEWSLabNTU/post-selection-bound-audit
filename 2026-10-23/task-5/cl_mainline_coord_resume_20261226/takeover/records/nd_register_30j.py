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
plan,quote=Q.open_plan(B,frame,attempt="P12_ND_29Q09",admitted_ns=admit,evidence=evidence,additional=())
assert quote==B.reservation(plan) and quote['cpu']==23 and quote['resources']['tasks']==8
import os
for k,(p,g) in {"ND_AUTHORITY_30J":["cl_mainline_coord_resume_20261226/takeover/ND_AUTHORITY_30J.md","07303e4b77534dfd5a95673fdd59a47b0b8987d0f991552262552934bfb8f317"],"cND_AUTHORITY_30J":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_AUTHORITY_30J.txt","640e2aa7cfbe64263f2df8edc6849897c61ac2e5b33e5bfe4b3b614fd49fb41b"],"ND_RUN_30I":["cl_mainline_coord_resume_20261226/takeover/ND_RUN_30I.md","e24b7bd8c66f10de0bd0894f9c21e6ff8acfc459dc051b5d9117cabd88a6e49f"],"cND_RUN_30I":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_RUN_30I.txt","b83811c92c56992eefcfe92eaf4dc9e88924c4e3baeca2f10a3f9896eda58cbe"],"ndret7":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/HANDOFF_ND_RETURN07.md","296fbdc7d0832cd783b7680637720d96a17dede82ba211913ac208561bc1a083"],"ndret7c":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/CLAIMS_HANDOFF_ND_RETURN07.txt","637d53edcf82a90d171e3c90356855b6580d9d15ba90c915f9c3e8f9c83332e6"],"nr8file":["cl_mainline_coord_resume_20261226/takeover/records/P12_ND_29Q08_30I_register.json","eb476cceaef3e07bef3e3fa29eda1f454899d83b0859f3800db949c15d036db7"],"ng8":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/foreground08i.py","aad8cd5ecced526d6f610e38f28064673427a5c258afb6bd64384d956e5da932"],"ol90":["cl131_post_seed2_tools/phase_b/ssh_log/12890_10.4.42.241/stdout.txt","9c868a1456f9e6792a11a00f1aa7d662579e3239fddf1339e848a6a5e9a59cc1"],"ml90":["cl131_post_seed2_tools/phase_b/ssh_log/12890_10.4.42.241/meta.json","29c5a13081a7f2dae2fc6a57103d03ffa369522f73227ef1e55932fd613c4a3d"],"ol95":["cl131_post_seed2_tools/phase_b/ssh_log/12895_10.4.42.241/stdout.txt","63b86dad7f53469e8809493a1a415cf14f644b01af01a673cd2b29a57e313d3c"],"ml95":["cl131_post_seed2_tools/phase_b/ssh_log/12895_10.4.42.241/meta.json","8ad92c27745c14676f869cb87f0373e3cbeb9f53c15de3ecdf49283f2e26b293"],"liveJt":["cl_mainline_coord_resume_20261226/takeover/records/live_30j.txt","66a99a5aed9a610d115d5a492df836ae925d80ed7146b5282ed7ec287af7db2c"]}.items():
    b=checked(p,g)
    if k in ('cND_AUTHORITY_30J','ndret7c','cND_RUN_30I'): assert b.splitlines()[-1]==b'RESULT: PASS'
    if k=='ndret7': assert b'deny_forbidden' in b and b'P12_ND_29Q07' in b
    if k=='ol90': assert 'frame' in json.loads(b)
    if k=='ml90': assert json.loads(b)['rc']==0
reg=Path(__file__).resolve().parent/'P12_ND_29Q09_30J_register.json'
data=json.dumps(quote,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
with reg.open('xb') as f:
    assert f.write(data)==len(data)
    f.flush()
    os.fsync(f.fileno())
assert reg.read_bytes()==data
print('Allocation projection only. Existing baseline 12873. Require current availability before live debit.')
print(plan.attempt, admit, quote['admitted_ns'], quote['expires_ns'],len(data),sha256(data).hexdigest())
