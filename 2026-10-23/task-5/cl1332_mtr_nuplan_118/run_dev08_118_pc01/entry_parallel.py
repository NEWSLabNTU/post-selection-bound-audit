"""PC only. Check prior administrative acceptance and unused name immediately before one approved issue."""
import hashlib,os,sys,traceback
from contextlib import redirect_stdout,redirect_stderr
from pathlib import Path
from datetime import datetime
W=Path(__file__).resolve().parent
T=W.parents[1]
logs=T/'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records'
req={
 "I01": [
  "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/requests/DEV08_I01.sh",
  "86574aaf6fb2a915a1b5a79be20f73da2a6362a16c0f75147bac28f1af9bd7f5"
 ],
 "T01": [
  "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/requests/DEV08_T01.sh",
  "9dda320ca2f04ff1d3f96b76ca0bd4942108463de78caed6a6cc216e52626a83"
 ],
 "P01": [
  "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/requests/DEV08_P01.sh",
  "a8022e615785c02daff3efe60409300196f7892c89feb1d41210122a081cb6f9"
 ],
 "B01": [
  "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/requests/DEV08_B01.sh",
  "416f95fafb14413e494add24b0c2c035f56b27bdbd8f8e1ae8b2423ee8b50c38"
 ]
}
fixed={
 "cl_mainline_coord_resume_20261226/takeover/ORDER_118_DEV08_PARALLEL_20261228_r3.md": "705269b257511745cc39e7171c6f179e26632a3fb3e57e7cffe828437da61e9c",
 "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_118_DEV08_PARALLEL_20261228_r3.txt": "f0a051f6eb5e8071993dc9fdd1f92917ceedc6749ef509913cd05f2e25ded6bd",
 "cl1332_mtr_nuplan_118/run_dev08_118_pc01/records/step0_parallel.txt": "bd80b3d48d9dd9431bcdaa0e318a75d9fb44478a0e10559579d478ee732bdc7a",
 "cl_mainline_coord_resume_20261226/takeover/ORDER_118_DEV08_FOLLOW_20261228_r3.md": "48a677c4241000873adad2972344f6c483b442bcb5b713dd886dc03ca94216eb",
 "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_118_DEV08_FOLLOW_20261228_r3.txt": "360fe2d56fe898d1996827e1b10ccc12a3b0d048581eed851065f783f0cf1bf4",
 "cl1332_mtr_nuplan_118/run_dev08_118_pc01/records/step0_follow.txt": "79dfa6ae74e1be43f38996b61ab2d901a1ed4e8883eb79e792270be3789f8e4d",
 "cl1332_mtr_nuplan_118/run_dev08_118_pc01/receive08.py": "f2cc307c70d73cec9b97ad8caa8aba5b750d6920a0dc58dd189c93af642ac174",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/tools/run118.py": "93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6",
 "cl820_labdrive_loader/exec/transport.py": "4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3",
 "cl776_server118_survey/exec/records/known_hosts_118_ed25519": "af585a1cdaf3b98cfc8cd2eba35fdcb27fd9161725763d5a09834f2ec3426ddb",
 "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/gate08.py": "100d5bbf330a4f12f8ca0d9edba2267556cf0572561b7111993517dec4607fd0"
}
def eq(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b or type(a)!=type(b):raise ValueError(k)
def pin(path,expect):
    b=path.read_bytes()
    eq(path,hashlib.sha256(b).hexdigest(),expect)
    return b
def verify(stage,history):
    print('PC entry',datetime.now().astimezone().isoformat())
    for p,h in fixed.items():pin(T/p,h)
    previous=['I01']
    eq('prior pairs',len(history),2*len(previous))
    for n,st in enumerate(previous):
        log,receive=history[2*n:2*n+2]
        pin(logs/('dev08_118_'+st+'.txt'),log)
        got=pin(W/'records'/('receive_'+st+'.txt'),receive).decode().splitlines()
        eq('prior exit '+st,got[-1],'RECEIVED '+st+' rc=0 log='+log)
    path,h=req[stage]
    pin(T/path,h)
    target=logs/('dev08_118_'+stage+'.txt')
    eq('records',target.parent.is_dir(),True)
    eq('already used '+target.name,os.path.lexists(target),False)
    print('PC READY',stage,'no site action from this check')
stage=sys.argv[1]
if stage not in ('T01','P01','B01'):raise ValueError('stage')
with (W/'records'/('parallel_entry_'+stage+'.txt')).open('x',encoding='utf8') as out,redirect_stdout(out),redirect_stderr(out):
    try:verify(stage,sys.argv[2:])
    except Exception:
        traceback.print_exc()
        sys.exit(1)
