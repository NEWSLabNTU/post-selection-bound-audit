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
F=module("ndframe","cl_mainline_coord_resume_20261226/takeover/records/nd_frame_29q5_12866_live.py","b042deb6b47693f6dc2bd57f9a9c117fb792d071099b62dcdd73f09dd4f5c858")
B=F.B
meta=checked("cl131_post_seed2_tools/phase_b/ssh_log/12866_10.4.42.241/meta.json","711cc31c1fa8b436c18d10f28eb623b0cdabfdb29de94145ce8b77947e9c822e")
out=checked("cl131_post_seed2_tools/phase_b/ssh_log/12866_10.4.42.241/stdout.txt","be7c35174facfe6a54e97608905f3082b322e3460e0ba165bb55cfd84808710b")
err=checked("cl131_post_seed2_tools/phase_b/ssh_log/12866_10.4.42.241/stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855")
scope="58d01c3386593274cf0e7520c1daf9f08d413215b4aceef161e13abeec00cdc4"
checked("cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/HANDOFF_P12_29Q5_r2.md",scope)
assert checked("cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/CLAIMS_HANDOFF_P12_29Q5_r2.txt","1303182744ac3755f488395bcc750d31f720cb064051137151663f6003f813cd").splitlines()[-1]==b"RESULT: PASS"
end=int(datetime.fromisoformat("2026-12-30T00:30:00+08:00").timestamp())*10**9
frame,summary=F.receive(number=12866,stdout=out,stderr=err,meta_raw=meta,wrapper_rc=0,stdout_pin="be7c35174facfe6a54e97608905f3082b322e3460e0ba165bb55cfd84808710b",meta_pin="711cc31c1fa8b436c18d10f28eb623b0cdabfdb29de94145ce8b77947e9c822e",end=end,scope_evidence=scope,limits={k:(None,None) for k in B.finite.ROLES})

import json
Q=module('issue','cl_mainline_coord_resume_20261226/takeover/records/nd_issue_q5_12866_live.py','fefc34f63562242858abf8cf6e98c805e47381b56e180b032759c2e1653b3aa2')
assert sha256(Path(B.__file__).read_bytes()).hexdigest()=='49a69a6997a6510f2b97de9d6b79e258b749fcc73b43cd7b689144a54b7d5181'
evidence=sha256(checked('cl_mainline_coord_resume_20261226/takeover/ND_SCOPE_29Q7.md','b6fd7a19c62a1907dc66bf99680482bcb2526cedee9689249b05e88ddea778fe')).hexdigest()
assert checked('cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_SCOPE_29Q7.txt','8530a4117b5500d4c098e38b74d740cef889477ea6c436649ef68e15eaeb90e6').splitlines()[-1]==b"RESULT: PASS"
dt=json.loads(checked('cl_mainline_coord_resume_20261226/takeover/records/dt_reservation_29q5.json','f9c458aa8874decdadc0b01a0d69866926988e39813492b5970a9ed04ab617d1'))
assert B._base[-1][0]==dt['ref'] and sum(r[3] for r in B._base)==208<<20 and sum(r[4] for r in B._base)==704
admit=int(datetime.fromisoformat("2026-12-29T23:42:00+08:00").timestamp())*10**9
plan,quote=Q.open_plan(B,frame,attempt="P12_ND_29Q06",admitted_ns=admit,evidence=evidence,additional=())
assert quote==B.reservation(plan) and quote['cpu']==23 and quote['resources']['tasks']==8
print(json.dumps(quote,sort_keys=True,separators=(',',':')))
