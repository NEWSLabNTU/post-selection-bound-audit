"""LOCAL SYNTHETIC instrumentation. Invokes actual CLI main; no sockets/SDK/H5.

Replaces server preflight, RPC transport, old-token live proof, accounting I/O,
and outer C/E execution boundaries only. D validation/forecast/quiescence,
E sizing/request derivation, C validation-record/resolver, D gate checking run.
"""
import contextlib
import json
import pickle
import sqlite3
import sys
import traceback
from pathlib import Path
from unittest.mock import patch
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'code'))
import production_cli as cli
import recovery_glue as rec
import bound_io as bio
import e_writer_adapter as ea
import rpc_accounting
from budget_forecast import Forecast


def main():
    config=Path(sys.argv[1]); argv=sys.argv[2:]
    test=json.loads(config.read_text(encoding='utf-8')); db=Path(test['database'])
    trace=[]; case=test['case']; root=config.parent
    def status(plan):
        with sqlite3.connect(db) as c:
            s=json.loads(c.execute('select value from status').fetchone()[0])
            s['reservations']=[json.loads(v[0]) for v in c.execute('select value from reservations order by rowid')]
        return s
    def commit(row):
        with sqlite3.connect(db) as c:c.execute('insert into reservations(value) values (?)',(json.dumps(row),))
    def log(op,request):
        trace.append({'operation':op,'request':request,'call_number':len(trace)+1})
    def products(plan,request,index_root):
        sys.path.insert(0,plan['native_C']['code_root'])
        import index_publisher as pub
        import index_payloads as ip
        index_root.mkdir()
        ids=bio.load_bound(request['batch']['identities'])
        names=['SYNTHETIC_SCENE_'+str(i) for i in range(len(ids))]
        values={
            'scene_manifest.json':json.dumps({'batch_id':request['batch_id'],'scenes':[
                {'recording_id':rid,'actual_anchor_timestamp_us':ts} for rid,ts in ids]}).encode(),
            'production_manifest.json':json.dumps({'batch_id':request['batch_id'],'plan_sha256':request['plan_sha256']}).encode(),
            'conversion_binding.json':b'{"synthetic":true}',
            'dataset_summary.pkl':pickle.dumps({n:{'synthetic':True} for n in names}),
            'dataset_mapping.pkl':pickle.dumps({n:'SYNTHETIC_REFERENCE_ONLY' for n in names})}
        for name,data in values.items():
            with (index_root/name).open('xb') as f:f.write(data)
        token=request['batch_id']+'-index'
        amount=4096*5
        proof={'token':token,'path':str(index_root),'committed_bytes':amount,'artifact_id':'SYNTHETIC-'+token}
        v=pub.index_validation_record(batch_id=request['batch_id'],root=index_root,payloads=values,
            commit=proof,plan_sha256=request['plan_sha256'],spec_sha256='f'*64,forbidden_roots=[root/'old_partial'])
        trace.append({'operation':'actual_C_index_validation_record','plan_sha256':v['plan_sha256'],
            'products':v['products'],'function_source':bio.binding(Path(pub.__file__))})
        return proof,v
    def index_call(plan,spec,work):
        # Adapter spec is captured verbatim; no conversion/reserve of original rows.
        log('index6',spec)
        if case=='actual_C_index_isolation_reject':
            sys.path.insert(0,plan['native_C']['code_root'])
            import index_only_entry as native_index
            p=work/'ACTUAL_C_INDEX_REQUEST.json';bio.write_new(p,spec)
            trace.append({'operation':'actual_C_index_entry','source':bio.binding(Path(native_index.__file__)),
                'request':bio.binding(p),'final_plan':spec['plan']})
            return native_index.dispatch_index_only(request_path=p,request_sha256=bio.sha(p))
        if case=='index_fail':raise RuntimeError('SYNTHETIC index failure once')
        req={'batch_id':rec.BATCH6,'plan_sha256':spec['plan']['sha256'],
             'batch':next(b for b in bio.load_bound(plan['formal_plan'])['batches'] if b['batch_id']==rec.BATCH6)}
        idx,v=products(plan,req,Path(spec['output_root']))
        commit({'token':idx['token'],'task_id':spec['index']['task_id'],'output_root':idx['path'],
                'state':'COMMITTED','actual_written_bytes':idx['committed_bytes']})
        if case=='wrong_manifest':
            p=Path(spec['output_root'])/'production_manifest.json'
            # Fault injection in a new synthetic output only; preserve actual changed hash.
            p.write_text(json.dumps({'batch_id':rec.BATCH6,'plan_sha256':'0'*64}),encoding='utf-8')
            v['products'][p.name]=bio.binding(p)
        if case=='wrong_batch':v['batch_id']=rec.BATCHES[6]
        if case=='old_index_path':v['index_root']=str(root/'old_partial')
        return {'status':'COMMITTED','batch_id':rec.BATCH6,'plan_sha256':spec['plan']['sha256'],
            'new_recording_reservations':0,'referenced_recordings':test['original_recordings'],
            'index_validation_record':v,'products':v['products'],'index_commit':idx,'scene_root':spec['output_root']}
    def dispatch(component,request,work,label):
        plan=bio.load_bound(request['plan']);log('dispatch'+request['batch_id'][-4:],request)
        if case=='actual_C_dispatch_isolation_reject':
            import c_dispatch_adapter as adapter
            sys.path.insert(0,plan['native_C']['code_root'])
            import recording_dispatcher as native_dispatch
            from main_controller_held_exception import ExactHeldExceptionValidator
            p=work/'ACTUAL_D_ADAPTER_REQUEST.json';bio.write_new(p,request)
            original=native_dispatch.RecordingDispatcher.dispatch
            def observed(instance,**kw):
                trace.append({'operation':'actual_C_dispatch_entry','source':bio.binding(Path(native_dispatch.__file__)),
                    'kwargs':{k:str(v) if isinstance(v,Path) else v for k,v in kw.items()},
                    'private_c_plan_exists':(work/'c_execution_view.json').exists()})
                return original(instance,**kw)
            prior=sys.argv
            try:
                with patch.object(adapter,'AccountedFiles',lambda *x:None), \
                     patch.object(ExactHeldExceptionValidator,'approved_d_v0_12',return_value=None), \
                     patch.object(native_dispatch.RecordingDispatcher,'dispatch',observed):
                    sys.argv=[str(Path(adapter.__file__)),'--request',str(p),'--request-sha256',bio.sha(p),
                        '--result',str(work/'unused.result.json')]
                    adapter.main()
            finally:sys.argv=prior
            raise AssertionError('isolation approval unexpectedly passed native C fixed branch')
        if case=='batch7_fail':raise RuntimeError('SYNTHETIC batch7 failure once')
        if case=='positive_boundary':
            value={'hard_stop':True,'batch_id':request['batch_id'],'plan_sha256':request['plan_sha256']}
            p=work/'dispatch.result.json';bio.write_new(p,value);return value,bio.binding(p)
        # Only two conversion batches simulated before a deliberate batch8 failure.
        if request['batch_id']==rec.BATCHES[7]:raise RuntimeError('SYNTHETIC stop before batch8 work')
        Path(request['output_root']).mkdir()
        idx,v=products(plan,request,Path(request['output_root'])/'index')
        rid=bio.load_bound(request['batch']['identities'])[0][0]
        row={'recording_id':rid,'token':request['batch_id']+'-pub','task_id':request['batch_id']+'-pub',
            'output_root':str(Path(request['output_root'])/'recordings'/'000000'),'committed_bytes':4096}
        runtime={**row,'token':request['batch_id']+'-runtime','task_id':request['batch_id']+'-runtime',
                 'output_root':str(work/'runtime')}
        index={'token':idx['token'],'task_id':request['batch_id']+'-index','output_root':idx['path'],'committed_bytes':idx['committed_bytes']}
        for r in [row,index]:commit({**r,'state':'COMMITTED','actual_written_bytes':r['committed_bytes']})
        commit({**runtime,'state':'CLOSED_RESIDUAL','actual_written_bytes':runtime['committed_bytes']})
        vp=work/'INDEX_VALIDATION_RECORD.json';bio.write_new(vp,v);prods=v['products']
        result={'schema':'task-c-recording-dispatch-result-v1','status':'PASS','batch_id':request['batch_id'],
          'plan_sha256':request['plan_sha256'],'recordings':[row],'runtime_reservations':[runtime],'index_reservations':[index],
          'scene_manifest':prods['scene_manifest.json'],'batch_index':prods['production_manifest.json'],
          'conversion_binding':prods['conversion_binding.json'],'dataset_mapping':prods['dataset_mapping.pkl'],
          'index_validation_record':bio.binding(vp),'scenario_root':idx['path'],'artifact_root':request['output_root'],
          'scene_costs':[{'recording_id':r,'actual_anchor_timestamp_us':t,'allocated_bytes':4096}
                         for r,t in bio.load_bound(request['batch']['identities'])],
          'total_committed_bytes':row['committed_bytes']+runtime['committed_bytes']+index['committed_bytes']}
        p=work/'dispatch.result.json';bio.write_new(p,result);return result,bio.binding(p)
    def gate(plan,request,work):
        # REAL E adapter sizing and deterministic runtime derivation; native H5 execution is stubbed.
        runtime,limits,entry,module,proof=ea.prepare_writer(plan,request,work)
        log('gate'+request['batch_id'][-4:],{'request':request,'runtime':runtime,'limits':limits,
              'actual_prepare_writer_source':bio.binding(Path(ea.__file__))})
        expected=bio.load_bound(request['batch']['models']['autobot']);triples=expected['expected_training_triplets']
        ids=bio.load_bound(request['batch']['sample'])['anchors'];ego=sum(t[2]=='ego' for t in triples)
        checks=('recording','canonical_sdc','track_present','track_type','object_id','nuplan_id','metadata_type','track_length','state_lengths')
        g={'status':'PASS','batch_id':request['batch_id'],'sample_sha256':request['batch']['sample']['sha256'],
           'a_sha256':request['batch']['a_targets']['sha256'],'targets_expected':len(triples),'targets_actual':len(triples),
           'identity_count_table':[{'identity':x,'expected':1,'actual':1} for x in triples],
           'missing_count':0,'unexpected_count':0,'duplicate_identity_count':0,'unmapped_count':0,
           'expected_ego_training_targets':ego,'expected_ego_training_targets_present':ego,
           'scene_sdc_evidence':[{'identity':[x['recording_id'],int(x['actual_anchor_timestamp_us'])],
               'pass':True,'checks':{k:True for k in checks}} for x in ids]}
        if case=='gate_identity' or (case=='gate7_fail' and request['batch_id']==rec.BATCHES[6]):
            g['identity_count_table'][0]['actual']=0
        if case=='gate_nonpass':g['status']='FAIL'
        gp=work/'SYNTHETIC_GATE.json';bio.write_new(gp,g)
        ap=work/'SYNTHETIC_TARGETS.json';bio.write_new(ap,{'not_hdf5':True,'targets':triples})
        row={'token':request['batch_id']+'-AB','task_id':request['batch_id']+'-AB',
             'output_root':request['output_root'],'committed_bytes':4096}
        commit({**row,'state':'COMMITTED','actual_written_bytes':4096})
        result={'schema':'task-e-autobot-result-v1','status':'PASS','batch_id':request['batch_id'],
            'plan_sha256':request['plan_sha256'],'source_index_binding':request['batch_index'],
            'scene_manifest_binding':request['scene_manifest'],'checker_sha256':plan['corrected_checker']['sha256'],
            'checker_result':bio.binding(gp),'reservation':row,'target_artifact':{**bio.binding(ap),'format':'native_h5'}}
        # format is a simulated transport field, NOT a claim of HDF5 creation.
        if case=='gate_wrong_receipt':result['plan_sha256']='0'*64
        if case=='gate_wrong_manifest':result['source_index_binding']={**request['batch_index'],'sha256':'0'*64}
        p=work/'autobot.result.json';bio.write_new(p,result);return result,bio.binding(p)
    result={}
    original_check=Forecast.check
    def checked_forecast(self,status,next_reservation_bytes=0,next_stage='scenes'):
        passed=next_reservation_bytes
        if case=='budget_next' and next_reservation_bytes:
            next_reservation_bytes=status['stages'][next_stage]['cap_bytes']+1
            trace.append({'operation':'test_fault_oversized_next_reservation_argument',
                'original_argument':passed,'injected_argument':next_reservation_bytes,
                'scope':'SYNTHETIC_FAULT_ONLY_NOT_A_PRODUCTION_CAPACITY'})
        return original_check(self,status,next_reservation_bytes,next_stage)
    try:
        with contextlib.ExitStack() as stack:
            stack.enter_context(patch.object(cli,'status_rpc',status))
            stack.enter_context(patch.object(cli,'server_preflight',lambda *x:{'status':'SYNTHETIC_NO_SERVER'}))
            stack.enter_context(patch.object(rpc_accounting,'AccountedFiles',lambda *x:None))
            stack.enter_context(patch.object(rec,'call_index_cli',index_call))
            stack.enter_context(patch.object(cli,'invoke',dispatch))
            stack.enter_context(patch.object(ea,'run_writer',gate))
            stack.enter_context(patch.object(Forecast,'check',checked_forecast))
            sys.argv=[str(ROOT/'code/production_cli.py')]+argv
            result['exit_code']=cli.main()
    except BaseException as exc:
        result.update(exit_code=1,error=repr(exc),traceback=traceback.format_exc())
    result.update(trace=trace,boundaries={'server_preflight':'STUB','RPC':'LOCAL_SQLITE_STATE_STUB',
        'C_index_subprocess':'STUB','recording_dispatch':'STUB','H5':'STUB_NO_H5',
        'C_index_validation_and_resolver':'REAL_FUNCTIONS','E_prepare_writer':'REAL_FUNCTION',
        'D_validation_budget_quiescence_gate':'REAL_FUNCTIONS'},production_operations=0)
    bio.write_new(root/'RAW_RESULT.json',result)
    return result['exit_code']

if __name__=='__main__':raise SystemExit(main())
