"""Single planned offline acceptance; preserve the first unexpected failure."""
import hashlib,json,runpy,sys,traceback
from pathlib import Path
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R))
from offline_guard import install
install()
stage='source pins and syntax'
completed=[]
result={'passed':False,'network_authorized':False,'candidate_execution_authorized':False}
try:
    pins=json.loads((R/'ACCEPTANCE_PINS.json').read_bytes())
    for name,want in pins.items():
        raw=(R/name).read_bytes()
        if hashlib.sha256(raw).hexdigest()!=want:raise ValueError('source pin mismatch: '+name)
        if name.endswith('.py'):compile(raw,str(R/name),'exec')
    completed.append(stage)
    for stage in ('run_saved_ack_contract.py','continuation_controls.py'):
        runpy.run_path(str(R/stage),run_name='__main__')
        completed.append(stage)
    result['passed']=True
except BaseException as exc:
    result['failed_stage']=stage
    result['exception']=type(exc).__name__+': '+str(exc)
    traceback.print_exc()
finally:
    result['completed']=completed
    with (R/'records/ACCEPTANCE_RESULT.json').open('x',encoding='utf8') as f:json.dump(result,f,indent=2)
    print('S9_ACCEPTANCE',json.dumps(result),flush=True)
raise SystemExit(0 if result['passed'] else 1)
