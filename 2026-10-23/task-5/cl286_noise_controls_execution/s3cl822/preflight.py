from pathlib import Path
import datetime, json, sys
import p14_small_native_cl562 as driver
from check import verify_b,verify_c
D=Path(__file__).resolve().parent
def main():
    a,plan=driver.gate(D/'APPROVAL.json',starting=True)
    case=Path(plan['local_roots']['F2'])/'task'
    sys.path.insert(0,str(D/'p14_small_payload_cl562/candidate'))
    import cl286_controller as C
    stamp=datetime.datetime.now().strftime('%Y%m%dT%H%M%S')+'-'+'9'*19
    for reconnect in [False, True]:
        dest=C.bounded_evidence(case,'truth_run_01',stamp,False,reconnect)
        print(json.dumps(dict(phase='resume' if reconnect else 'first',task=str(case),task_length=len(str(case)),generated=str(dest),expected='path returned; no ValueError',observed='returned',under_task=dest.is_relative_to(case))),flush=True)
        assert dest.is_relative_to(case)
    fault=dict(changed_bytes=1,original_sha256='a'*64,disk_sha256='b'*64,role='A1',exitcode=1,delivered=True)
    verify_c(fault,'b'*64,'a'*64); verify_b(['A1'],'A1','stopped',1,1,False,False,True)
    for prop,call in [('F2b duplicate A1',lambda:verify_b(['A1','A1'],'A1','stopped',1,1,False,False,True)),('F2c zero changed bytes',lambda:verify_c(dict(fault,changed_bytes=0),'b'*64,'a'*64))]:
        try:call()
        except ValueError as exc:print(json.dumps(dict(test=prop,expected='rejection',observed=str(exc))),flush=True)
        else:raise AssertionError(prop+' accepted')
if __name__=='__main__':main()
