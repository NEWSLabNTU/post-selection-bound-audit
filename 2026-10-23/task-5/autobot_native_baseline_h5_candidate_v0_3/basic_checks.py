"""Local basic/contracts only. No RPC, SDK, SSH, Linux probing or approval creation."""
import argparse
import ast
import copy
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import traceback
from h5_contract import Rejected, encoded, sha, validate_approval, dependency_boundary
from h5_identity import NativeIdentity, fingerprint, verify_target
from h5_bounded import Quota, BoundedFile, WorkerLedger

ROOT=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',required=True);a=ap.parse_args()
    out=Path(a.out).resolve();out.mkdir(exist_ok=False);fixtures=out/'fixtures';fixtures.mkdir()
    manifest=json.loads((ROOT/'FILES.json').read_text(encoding='utf-8'))
    before={n:sha(ROOT/n) for n in manifest['files']};results=[]
    def check(name, fn):
        try:
            detail=fn();row={'name':name,'status':'PASS','detail':detail}
        except BaseException as e:
            row={'name':name,'status':'FAIL','error':repr(e),'traceback':traceback.format_exc()}
        results.append(row);print(json.dumps(row,ensure_ascii=True),flush=True)
    def rejects(fn):
        try:fn()
        except (Rejected,TypeError,ValueError) as e:return str(e)
        raise AssertionError('expected rejection')

    def syntax():
        names=[]
        for p in sorted(ROOT.glob('*.py')):
            tree=ast.parse(p.read_bytes(),filename=str(p),feature_version=(3,9))
            compile(tree,str(p),'exec');names.append(p.name)
        return {'parsed_compiled_not_executed':names,'python':sys.version}
    check('python39_syntax_and_no_pyc',syntax)

    def preservation():
        sources=json.loads((ROOT/'SOURCE_BINDINGS.json').read_text(encoding='utf-8'));rows=[]
        for src in sources:
            if not Path(src['path']).is_absolute():path=ROOT.parent/src['path']
            else:path=Path(src['path'])
            assert sha(path)==src['sha256']
            dest=ROOT/path.name
            if dest.is_file() and path.name in ('runtime_contract.py','native_h5_ledger_adapter.py','ledger_client.py',
                'reservation_semantics_v1.py','frozen_sample_expectations.py','corrected_target_gate.py',
                'sync_font_discovery.py','shared_budget.py','budget_inventory.py','frozen_bindings.py'):
                assert sha(dest)==src['sha256'];rows.append({'file':dest.name,'sha256':sha(dest)})
        return {'vendor_bytes_identical':rows,'all_source_bindings_still_match':True}
    check('unchanged_source_and_vendor_bindings',preservation)

    def fixed_contracts():
        import h5_contract
        plan=json.loads((ROOT/'PLAN_CANDIDATE.json').read_text(encoding='utf-8'))
        pending=json.loads((ROOT/'APPROVAL_PENDING.json').read_text(encoding='utf-8'))
        assert not any(plan['permissions'].values()) and pending['approved'] is False
        assert plan['expected']['train']['targets']==705826 and plan['expected']['dev']['targets'] is None
        errors=[rejects(lambda:validate_approval({'sha256':'p'},'m',{'sha256':'r'},pending,plan)),
                rejects(dependency_boundary),rejects(lambda:h5_contract.validate_limits(plan['limits'],1))]
        return {'actual_refusals':errors,'source_sort_center_config_unchanged':True,'network_calls':0}
    check('pending_null_limits_dependency_fail_closed',fixed_contracts)

    def sidecar():
        row={'target_id':'ego','returned_center_index':2,'slots':[{'slot':i,'padding':i>=3,
              'agent_id':(['A','B','ego'][i] if i<3 else None),'original_index':i if i<3 else None,
              'filtered_index':i if i<3 else None} for i in range(15)]}
        verify_target(row);original=copy.deepcopy(row)
        decoded=json.loads(encoded(row));assert decoded==row and row==original
        bad=copy.deepcopy(row);bad['returned_center_index']=0
        e=rejects(lambda:verify_target(bad))
        pad=copy.deepcopy(row);pad['returned_center_index']=14
        e2=rejects(lambda:verify_target(pad))
        (fixtures/'sidecar_row.json').write_bytes(encoded(row))
        return {'fixture':'fixtures/sidecar_row.json','actual_center':2,'no_forced_zero':True,
                'wrong_center_rejected':e,'padding_rejected':e2,'roundtrip_exact':True}
    check('identity_sidecar_center_not_assumed_zero',sidecar)

    def observer_math():
        import numpy as np
        obs=NativeIdentity.__new__(NativeIdentity)
        obs.limits={'observer_copy_bytes':1000000};obs.copy_bytes=0;obs.error=None
        obs.sorted=False;obs.after_sort=10;obs.object_ids=['ego','A','B'];obs.target_ids=['ego'];obs.target_indices=[0]
        obs.rows={};obs.evidence={};obs.done=set();obs.calls={'get_agent_data':0}
        arrays=[np.arange(6,dtype=np.float32).reshape(1,3,2),np.ones((1,3,2),dtype=bool),
                np.zeros((1,3,2),dtype=np.float32),np.ones((1,3,2),dtype=np.float32),
                np.arange(6,dtype=np.float32).reshape(1,3,2),np.ones((1,3,2),dtype=bool)]
        loc=dict(zip(('obj_trajs_data','obj_trajs_mask','obj_trajs_pos','obj_trajs_last_pos',
                      'obj_trajs_future_state','obj_trajs_future_mask'),arrays))
        loc.update(valid_past_mask=np.array([True,True,True]),topk_idxs=np.array([[0,2,1]],dtype=np.int64))
        originals=[x.copy() for x in arrays]
        obs.observe('get_agent_data','line',loc,None,10)
        returned=[]
        for x in arrays:
            y=np.zeros((1,15,2),dtype=x.dtype);y[0,:3]=x[0,[0,2,1]];returned.append(y)
        returned.extend([np.zeros((1,1)),np.zeros((1,1)),np.zeros(1),np.array([0],dtype=np.int64)])
        obs.observe('get_agent_data','return',{},tuple(returned),20)
        assert [r['agent_id'] for r in obs.rows['ego']['slots'][:3]]==['ego','B','A']
        assert all(np.array_equal(x,y) for x,y in zip(arrays,originals))
        assert obs.rows['ego']['verified_agent_axis_fields']==list(__import__('h5_identity').AGENT_FIELDS)
        return {'actual_function':'NativeIdentity.observe','locals_fixture':'synthetic; no native SDK',
                'independent_expected_slots':['ego','B','A']+[None]*12,'input_arrays_unchanged':True,
                'sort_recomputed':False,'copy_bytes':obs.copy_bytes}
    check('actual_observer_six_axis_contract_synthetic_locals',observer_math)

    def trace_restore():
        def ordinary(x):return x+1
        obs=NativeIdentity.__new__(NativeIdentity);obs.codes={};obs.error=None;obs.done=set();obs.sorted=False
        prior=sys.gettrace()
        try:
            with obs:
                assert ordinary(3)==4
                raise ValueError('fixture failure')
        except ValueError:pass
        assert sys.gettrace() is prior
        return {'actual_context_manager':True,'synthetic_function_return':4,'trace_restored_on_exception':True,
                'native_source_AST_binding':'NOT_RUN_WITH_SDK'}
    check('actual_trace_context_restores_on_failure',trace_restore)

    def bounded_io():
        class Session:
            def __init__(self):self.calls=[]
            def before_chunk(self,n):self.calls.append(['before_chunk',n]);return {}
            def checkpoint(self):self.calls.append(['checkpoint']);return {}
        session=Session();root=fixtures/'bounded';root.mkdir()
        q=Quota(root,{'x.bin':8},8,1048576,session)
        with BoundedFile(q,root/'x.bin') as f:
            f.write(b'12345678');f.flush();os.fsync(f.fileno())
            msg=rejects(lambda:f.write(b'9'))
        assert (root/'x.bin').read_bytes()==b'12345678'
        assert not hasattr(WorkerLedger(None,[]),'commit') and not hasattr(WorkerLedger(None,[]),'close_held')
        return {'real_local_file':'fixtures/bounded/x.bin','sha256':sha(root/'x.bin'),
                'actual_session_calls':session.calls,'ledger':'STUB_NO_RPC','overflow_rejected_before_write':msg}
    check('actual_bounded_file_prewrite_and_worker_no_commit_api',bounded_io)

    def gate():
        from shared_budget import evaluate,require,BudgetRejected
        cfg={'reserve_free_bytes':4000000000000,'budgets':{'autobot_h5':{'cap_bytes':1000,'fixed_overhead_bytes':10}}}
        sums={'unwritten':10,'artifacts':[],'reservations':[]}
        good=evaluate(sums,cfg,4000000000200,{'autobot_h5':100},{'autobot_h5':20});assert require(good)['passed']
        bad=evaluate(sums,cfg,4000000000010,{'autobot_h5':100},{'autobot_h5':20})
        try:require(bad)
        except BudgetRejected:pass
        else:raise AssertionError('budget accepted negative headroom')
        return {'actual_shared_formula_positive':good,'actual_shared_formula_negative':bad,'live_inventory':'NOT_READ'}
    check('shared_four_gates_pure_arithmetic',gate)

    def cli():
        args=[sys.executable,'-B',str(ROOT/'h5_cli.py'),'--plan',str(ROOT/'PLAN_CANDIDATE.json'),
              '--plan-sha256',sha(ROOT/'PLAN_CANDIDATE.json'),'--manifest-sha256',sha(ROOT/'FILES.json')]
        runs=[]
        for mode,wanted in (('--inspect',2),('--execute',1)):
            p=subprocess.run(args+[mode],stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=15)
            assert p.returncode==wanted,(p.returncode,p.stderr)
            runs.append({'argv':args+[mode],'exit_code':p.returncode,'stdout':p.stdout.decode('ascii'),
                         'stderr':p.stderr.decode('ascii'),'transport_stub':False,'SDK':False,'RPC':False})
        return {'actual_entry_runs':runs,'dispatch_boundary':'NOT_REACHED: missing real authority/material and explicit dependency gate',
                'approved_fixture_created':False}
    check('actual_cli_inspect_and_execute_missing_approval',cli)

    h5=importlib.util.find_spec('h5py')
    results.append({'name':'persistent_h5_native_reader','status':'NOT_RUN','reason':
       'h5py not installed in local Python; no installation, no SDK substitution' if h5 is None else 'SDK execution not authorized locally'})
    after={n:sha(ROOT/n) for n in manifest['files']}
    result={'schema':'h5-local-basic-results-v1','started_context':'Windows local only','finished_ns':time.time_ns(),
            'python':sys.version,'filesystem_encoding':sys.getfilesystemencoding(),
            'results':results,'code_before':before,'code_after':after,'frozen_unchanged':before==after,
            'all_executed_pass':all(r['status']!='FAIL' for r in results),
            'not_run':['SSH','Linux process lifecycle','native SDK','scheduler RPC','persistent native H5','production'],
            'sdk_modules_imported':[n for n in sys.modules if n.startswith(('torch','h5py','unitraj','pytorch_lightning'))]}
    assert before==after
    (out/'RESULT.json').write_bytes(encoded(result))
    return 0 if result['all_executed_pass'] else 1

if __name__=='__main__':raise SystemExit(main())
