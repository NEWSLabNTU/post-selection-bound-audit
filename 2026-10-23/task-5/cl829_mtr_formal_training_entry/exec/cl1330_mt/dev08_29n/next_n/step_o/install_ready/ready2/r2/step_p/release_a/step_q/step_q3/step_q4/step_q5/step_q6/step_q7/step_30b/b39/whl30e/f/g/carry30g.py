from pathlib import Path
from hashlib import sha256
import sys
files={"1134":["cl_mainline_coord_resume_20261226\\takeover\\P06_LOAD_30G.md","21f52463aa31090648cdbca35117aef094c2037437c631aa9472d7d623c85126"],"1135":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_LOAD_30G.txt","a7c6bca541e2d315f7a237dc0a3fc675b8d07d2e63dbb8a481b3daac67f085a9"],"1166":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\f\\g\\HANDOFF_ROLE_30G.md","732ca5fd0d5cd8cac9bbc8f196abe22c5ae89927cacb469122c0e61a9cd3dbf2"],"1167":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\f\\g\\CLAIMS_HANDOFF_ROLE_30G.txt","9dc2dfe0112ea18b762013c8cf460605bdacd2e009f684c10679022070a3114b"],"1169":["cl_mainline_coord_resume_20261226\\takeover\\records\\live_30g.txt","94604dc68ddba02f959f3ffe3b326a01b9590652c21cd80189ac3031b60a23ce"],"1170":["cl_mainline_coord_resume_20261226\\takeover\\records\\live_30g.py","99274f9f4bd8eabaa900095ad9d4cae72a09cd00f9d593746dd4cfd43a017b32"]}
def check(k,a,b):
    print(k,"observed=",a,"expected=",b,flush=True)
    if a!=b: raise SystemExit(1)
sha=lambda b:sha256(b).hexdigest()
check("start", sha(Path(__file__).read_bytes()), sys.argv[1])
for k,(name,pin) in files.items():
    path=Path(name)
    check(k+" present",path.is_file(),True)
    data=path.read_bytes()
    check(k,sha(data),pin)
    if k in ('1135','1167'):
        lines=data.decode('utf-8-sig').splitlines()
        check(k+' last',lines[-1],'RESULT: PASS')
        check(k+' filled',[s for s in lines if s.startswith("draft sha256 after fill:")],['draft sha256 after fill: '+files[str(int(k)-1)][1]])
check("end", sha(Path(__file__).read_bytes()), sys.argv[1])
