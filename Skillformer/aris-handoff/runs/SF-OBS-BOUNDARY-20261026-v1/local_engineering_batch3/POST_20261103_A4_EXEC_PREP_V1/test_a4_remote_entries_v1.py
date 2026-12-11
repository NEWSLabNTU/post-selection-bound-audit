"""Counterfactual synthetic preflight only; never run training or GPU queries."""
import copy,hashlib,importlib.util,json,subprocess,sys,uuid,io,contextlib
from pathlib import Path
from datetime import datetime,timedelta,timezone
from unittest.mock import patch
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[4];TOOLS=ROOT/'aris-handoff/tools'
sys.path[:0]=[str(HERE),str(TOOLS)]
import a4_remote_stage_v1 as stage_entry
import a4_gpu_idle_probe_v1 as probe
from test_calibration_fixtures_v1 import CalibrationFixture
from test_formal_a4_calibration_plan_gate_v1 import valid_plan
from formal_data_boundary_v3 import canonical
from formal_data_boundary_v5 import CODE_FILES
from formal_training_boundary_v4 import TRAINING_FILES
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,x):p.write_bytes(canonical(x));return {'path':str(p),'sha256':sha(p)}
def main():
    out=ROOT/'test-evidence'/('A4E1_'+uuid.uuid4().hex[:8]);out.mkdir();results=[]
    for stage in ('codec-1','raw','output_only'):
        root=out/stage;root.mkdir();f=CalibrationFixture(root)
        if stage!='codec-1':f.s6(stage)
        else:f.request['training']['epochs']=400
        f.request['code_sha256']={n:sha(TOOLS/n) for n in CODE_FILES}
        f.request['training_code_sha256']={n:sha(TOOLS/n) for n in TRAINING_FILES}
        f.request['calibration_code_sha256']={'formal_calibration_run_v3.py':sha(TOOLS/'formal_calibration_run_v3.py')}
        f.auth.update(tool_sha256=f.request['code_sha256'],training_tool_sha256=f.request['training_code_sha256'],calibration_tool_sha256=f.request['calibration_code_sha256'])
        completion=write(root/'completion.json',dict(schema='skillformer_training_completion_v3',status='ACCEPTED_BY_PARENT_SUPERVISOR',parent_supervision='SUCCESS',child_exit_code=0,checkpoint_sha256='b'*64))
        if stage!='codec-1':f.request['codec']={'sha256':'b'*64,'completion_path':completion['path'],'completion_sha256':completion['sha256']}
        entries,extras=f.entries();controls={k:{'path':str(v[0]),'sha256':v[1]} for k,v in {**entries,**extras}.items()}
        plan=valid_plan();plan['stages'][0]['training']['epochs']=400
        for x in plan['stages'][1:]:x['training']['updates']=20;x['training']['codec_reference_sha256']='b'*64
        plan['u_rule']['updates']=20
        for role,parts in f.request['data_artifacts'].items():
            for kind,item in parts.items():plan['data_scope'][role+'_'+kind+'_manifest_sha256']=item['sha256']
        pp=write(root/'synthetic_plan.json',plan)
        spec=dict(schema='skillformer_a4_remote_action_v1',status='READY_FOR_SEPARATE_USER_APPROVAL',stage=stage,not_confirmatory=True,module_root=str(TOOLS),module_sha256=stage_entry.REVIEWED,plan=pp,controls=controls,output_dir=str(f.output),per_task_user_execution_authorized=False,paired_provisional_updates=20,stage2_update_budget_cap=200,codec_completion=completion,reuse_conditions=[dict(condition=i,evidence_locations=['SYNTHETIC EVIDENCE ONLY']) for i in range(1,6)])
        cases=[('positive',lambda x:None,0),('not_frozen',lambda x:x.update(plan=write(root/'unfrozen_plan.json',dict(plan,k_freeze=dict(plan['k_freeze'],status='UNMET',actual_K_frozen=False)))),2),('missing_five',lambda x:x.update(reuse_conditions=[]),2)]
        for name,change,expected in cases:
            s=copy.deepcopy(spec);change(s);pin=write(root/(name+'_spec.json'),s)
            r=subprocess.run([sys.executable,'-I','-B',str(HERE/'a4_remote_stage_v1.py'),stage,'--spec',pin['path'],'--spec-sha256',pin['sha256'],'--preflight-only'],capture_output=True,timeout=30)
            (root/(name+'.out')).write_bytes(r.stdout);(root/(name+'.err')).write_bytes(r.stderr)
            assert r.returncode==expected,(stage,name,r.stderr);results.append([stage,name,expected])
        assert not f.output.exists()
        # Actual checked-in draft must fail, with no invented K values.
        draft=HERE/(stage+'_ACTION_NOT_AUTHORIZED_V1.json')
        r=subprocess.run([sys.executable,'-I','-B',str(HERE/'a4_remote_stage_v1.py'),stage,'--spec',str(draft),'--spec-sha256',sha(draft),'--preflight-only'],capture_output=True,timeout=30)
        assert r.returncode==2;results.append([stage,'real_draft_not_executable',2])
    approval=write(out/'synthetic_gpu_approval.json',dict(gpu_status_read_authorized=True,training_authorized=False,user_approval_verbatim='SYNTHETIC ONLY',expires_at=(datetime.now(timezone.utc)+timedelta(minutes=10)).isoformat()))
    for name,answers,expected in [('idle',[b'12\n',b''],0),('process',[b'12\n',b'12345\n'],3),('memory',[b'1024\n',b''],3),('malformed',[b'unknown\n',b''],2),('timeout',None,2)]:
        calls=[]
        class Fake:
            returncode=0
            killed=False
            def __init__(self,argv,**kw):
                assert tuple(argv)==probe.COMMANDS[len(calls)] and kw['shell'] is False
                self.i=len(calls);calls.append(argv)
            def communicate(self,timeout):
                assert timeout==10
                if answers is None and not self.killed:raise subprocess.TimeoutExpired('synthetic-nvidia-smi',10)
                return (b'',b'') if self.killed else (answers[self.i],b'')
            def kill(self):self.killed=True
        stdout,stderr=io.StringIO(),io.StringIO()
        with patch.object(probe.subprocess,'Popen',Fake),contextlib.redirect_stdout(stdout),contextlib.redirect_stderr(stderr):
            code=probe.main(['--approval',approval['path'],'--approval-sha256',approval['sha256']])
        assert code==expected and len(calls)==(1 if answers is None else 2),(name,code)
        (out/(name+'_gpu.out')).write_text(stdout.getvalue());(out/(name+'_gpu.err')).write_text(stderr.getvalue())
        results.append(['gpu-idle',name,code])
    write(out/'TEST_RESULT.json',dict(status='PASS_LOCAL_PREFLIGHT_AND_SYNTHETIC_ONLY',cases=results,training_started=False,real_gpu_query=False,server_connected=False,real_policy_modified=False))
    print(out)
if __name__=='__main__':main()
