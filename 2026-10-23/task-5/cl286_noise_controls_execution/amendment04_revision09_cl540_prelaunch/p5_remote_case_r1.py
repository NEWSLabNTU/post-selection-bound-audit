"""One injected roles.cross exception, observed through production stage."""
from pathlib import Path
import hashlib,json,os,sys,traceback
import p2_fixture_bootstrap as B
T=B.T;ROOT=B.ROOT;BASELINE=None
class FailingRoles(B.F.MemoryRoles):
    def __init__(self,*a,**k):
        super().__init__(*a,**k)
        global BASELINE
        BASELINE=tuple(sys.path)
    def cross(self,*a,**k):
        B.observe('injected_cross',baseline=list(BASELINE),before=list(sys.path))
        sys.path.append(str(ROOT/'CL540_P5_INJECTED_PATH'))
        raise ValueError('CL540 P5 injected cross failure')
if __name__=='__main__':
    auth=(str(ROOT/'CODE_FREEZE_CL286_AMENDMENT_04.md'),B.F.digest(ROOT/'CODE_FREEZE_CL286_AMENDMENT_04.md'),str(ROOT/'fixture_bindings.json'),B.F.digest(ROOT/'fixture_bindings.json'))
    run=ROOT/'truth_run_01';receipts=[];error=None
    def journal(r):
        receipts.append(r.copy());return dict(role=r['role'],number=len(receipts),after_sha256='fixture')
    cfg=json.loads((ROOT/'amendment04/config.json').read_bytes())
    try:
        with T.RunSession(auth,cfg,'truth_run_01',False) as session:
            B.original_run(auth,run,journal,create_roles=FailingRoles,session=session)
    except BaseException as e:error=dict(type=type(e).__name__,message=str(e),traceback=traceback.format_exc())
    obs=[json.loads(l) for l in B.OBS.read_text().splitlines()]
    spawns=[r['role'] for r in obs if r['kind']=='before_spawn']
    result=dict(error=error,baseline=list(BASELINE),after=list(sys.path),spawns=spawns,receipts=receipts,stop_report=str(run/'STOP_REPORT_CL286.md'),stop_sha256=B.F.digest(run/'STOP_REPORT_CL286.md') if (run/'STOP_REPORT_CL286.md').exists() else None)
    with (ROOT/'P5_FIRST_RESULT.json').open('x',encoding='utf-8') as f:json.dump(result,f,indent=2)
    assert error and error['type']=='ValueError' and error['message']=='CL540 P5 injected cross failure',error
    assert T.load(run/'terminal.json')['status']=='failed'
    assert tuple(sys.path)==BASELINE
    assert spawns==['A1','A2','A3','B1','C1'] and len(receipts)==5
    assert 'CL540 P5 injected cross failure' in (run/'STOP_REPORT_CL286.md').read_text()
    assert not (run/'REPORT_CL286.md').exists() and not list(run.glob('cross_*.completed.json'))
    assert not [r for r in obs if r['kind'] in ('forbidden_open','hdf5_sentinel','truth_sentinel')]
    result.update(passed=True,production_stage_status='failed',checks=7)
    with (ROOT/'P5_PASSED.json').open('x',encoding='utf-8') as f:json.dump(result,f,indent=2)
    print('CL540_P5 '+json.dumps(result),flush=True)
