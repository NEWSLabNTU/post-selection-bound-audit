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
F=module("ndframe","cl_mainline_coord_resume_20261226/takeover/records/nd_frame_29q5.py","89ae06581636fdd046d6827da81a153c2abb91b8164c58dd9c20dc2c8f8d3fc7")
B=F.B
meta=checked("cl131_post_seed2_tools/phase_b/ssh_log/12866_10.4.42.241/meta.json","711cc31c1fa8b436c18d10f28eb623b0cdabfdb29de94145ce8b77947e9c822e")
out=checked("cl131_post_seed2_tools/phase_b/ssh_log/12866_10.4.42.241/stdout.txt","be7c35174facfe6a54e97608905f3082b322e3460e0ba165bb55cfd84808710b")
err=checked("cl131_post_seed2_tools/phase_b/ssh_log/12866_10.4.42.241/stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855")
scope="58d01c3386593274cf0e7520c1daf9f08d413215b4aceef161e13abeec00cdc4"
checked("cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/HANDOFF_P12_29Q5_r2.md",scope)
assert checked("cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/CLAIMS_HANDOFF_P12_29Q5_r2.txt","1303182744ac3755f488395bcc750d31f720cb064051137151663f6003f813cd").splitlines()[-1]==b"RESULT: PASS"
end=int(datetime.fromisoformat("2026-12-30T00:30:00+08:00").timestamp())*10**9
frame,summary=F.receive(number=12866,stdout=out,stderr=err,meta_raw=meta,wrapper_rc=0,stdout_pin="be7c35174facfe6a54e97608905f3082b322e3460e0ba165bb55cfd84808710b",meta_pin="711cc31c1fa8b436c18d10f28eb623b0cdabfdb29de94145ce8b77947e9c822e",end=end,scope_evidence=scope,limits={k:(None,None) for k in B.finite.ROLES})
print(summary)
print("memory margin before additional",summary["usable_bytes"]-sum(r[1]-r[2] for r in B._base)-B.TREE-8*B.G)
print("No debit or launch")
