"""Final D run() -> C call stub -> actual E approval/derivation -> spawn boundary.

Local-only fixtures: server identity/status, accounting RPC and C conversion are
explicit doubles. E native process is never spawned. No H5 is created. This is
not a substitute for preserved v0.26 real SDK/H5 evidence.
"""
import argparse,copy,json,sys,types
from pathlib import Path
from unittest.mock import patch

PKG=Path(__file__).resolve().parents[1];sys.path.insert(0,str(PKG/'code'))
import production_cli as cli
import e_writer_adapter as adapter
import rpc_accounting
import bound_io
from bound_io import binding,sha,write_new


def main():
    p=argparse.ArgumentParser();p.add_argument('--e-root',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    root=a.output.resolve();root.mkdir();eroot=a.e_root.resolve()
    sys.path.insert(0,str(eroot/'code'));import external_approval_contract as eauth
    prod=json.loads((PKG/'outputs_final/MACHINE_PLAN_V0_27.json').read_text(encoding='utf-8'))
    inventory=json.loads((PKG/'outputs_final/DEPLOYMENT_INVENTORY.json').read_text(encoding='utf-8'))
    mapping={v['remote_path']:v['local_source'] for v in inventory['files']}
    mapping[prod['native_C']['code_root']]=str(Path(mapping[prod['native_C']['code_root']+'/recording_dispatcher.py']).parent)
    def mirror(x):
        if isinstance(x,dict):return {k:mirror(v) for k,v in x.items()}
        if isinstance(x,list):return [mirror(v) for v in x]
        return mapping.get(x,x) if isinstance(x,str) else x
    base=mirror(prod);results=[]
    def rawsave(path,value):
        path.parent.mkdir(parents=True,exist_ok=True)
        with path.open('x',encoding='utf-8') as f:json.dump(value,f,ensure_ascii=False,sort_keys=True,indent=2)
        return binding(path)
    for case in ('accept_to_E_spawn_boundary','false_approval','wrong_plan_hash','E_request_wrong_root','E_bad_admission','changed_stage_cap','df_fail'):
        work=root/case;work.mkdir();plan=copy.deepcopy(base);calls={'dispatch':[],'reserve':[],'spawn':[]}
        for component in plan['components'].values():component['python']=sys.executable
        plan['native_E']['python']=sys.executable
        plan['output_namespace']=str(work/'run');plan['endpoint']={'kind':'unix','path':str(work/'NEVER_CONNECT.sock')}
        cfg=json.loads(Path(base['scheduler_config']['path']).read_text());cfg.update(project_root=str(work),ledger_path=str(work/'NEVER_OPEN.sqlite3'),endpoint=plan['endpoint'])
        plan['scheduler_config']=rawsave(work/'LOCAL_FIXTURE_CONFIG.json',cfg)
        # Exact production inputs are bound; native source files are deliberate
        # dummy fixtures so this approval cannot run a production writer.
        uni=work/'NOT_UNITRAJ';uni.mkdir();uf=uni/'SYNTHETIC_SOURCE.txt';uf.write_text('not native code',encoding='utf-8')
        plan['native_E']['unitraj']={'root':str(uni),'source_sha256':{'SYNTHETIC_SOURCE.txt':sha(uf)}}
        pb=rawsave(work/'LOCAL_FIXTURE_PLAN.json',plan)
        approval={'approved':case!='false_approval','mode':'PRODUCTION','plan_sha256':pb['sha256'],
          'batch_ids':plan['batch_ids'],'endpoint':plan['endpoint'],'scheduler_config_sha256':plan['scheduler_config']['sha256'],
          'output_namespace':plan['output_namespace'],'cpu_processes':1,'internal_threads':1,'load_data_workers':1,
          **{k:False for k in ('wayformer','full_h5','training','retry','scheduler_restart','close_held')}}
        ab=rawsave(work/'LOCAL_UNUSABLE_FIXTURE_APPROVAL.json',approval)
        first=json.loads(Path(plan['first_batch_reuse']['conversion_evidence']['path']).read_text())['batch']
        status={'reserve_free_bytes':4000000000000,'current_free_bytes':8000000000000,'inflight_unwritten_bytes':1073741824,
          'reservations':[{'token':first['scene_reservation_token'],'state':'COMMITTED','actual_written_bytes':first['scene_ledger_committed_bytes'],'output_root':plan['first_batch_reuse']['scene_root']}],
          'stages':{s:{**v,'committed_bytes':0,'reserved_bytes':1073741824 if s=='autobot_h5' else 0} for s,v in cfg['budgets'].items()}}
        if case=='changed_stage_cap':status['stages']['scenes']['cap_bytes']+=1
        if case=='df_fail':status['current_free_bytes']=4000000000000
        class Files:
            def __init__(self,*args,**kw):pass
            def store(self,path,data):
                path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
                with path.open('xb') as f:f.write(data)
        class Rpc:
            def __init__(self,endpoint,timeout):
                assert endpoint==plan['endpoint']
            def call(self,op,**kw):
                assert op=='reserve';calls['reserve'].append({'op':op,**kw})
                return {'token':'LOCAL_FAKE_TOKEN_NEVER_IN_LEDGER'}
        def dispatch(component,request,bwork,label):
            assert label=='dispatch';calls['dispatch'].append({'batch_id':request['batch_id'],'plan_sha256':request['plan_sha256'],'entry':component['entry']})
            ids=json.loads(Path(plan['relocations'][request['batch']['identities']['sha256']]).read_text())
            index=Path(request['output_root'])/'index';index.mkdir(parents=True)
            manifest=rawsave(index/'scene_manifest.json',{'batch_id':request['batch_id'],'scenes':[{'recording_id':r,'actual_anchor_timestamp_us':t} for r,t in ids]})
            cb=rawsave(index/'conversion_binding.json',{'synthetic_fixture':True})
            bi=rawsave(index/'production_manifest.json',{'synthetic_fixture':True})
            mp=rawsave(index/'dataset_mapping.pkl',{'not_a_pickle_fixture':True})
            receipts=[]
            for rid in request['recording_order']:
                n=sum(x[0]==rid for x in ids);row={'recording_id':rid,'token':'LOCAL-'+rid,'task_id':'LOCAL-'+rid,'output_root':str(index/rid),'committed_bytes':n*4096}
                receipts.append(row);status['reservations'].append({'token':row['token'],'state':'COMMITTED','task_id':row['task_id'],'output_root':row['output_root'],'actual_written_bytes':row['committed_bytes']})
            doc={'schema':'task-c-recording-dispatch-result-v1','batch_id':request['batch_id'],'status':'PASS',
              'recordings':receipts,'index_reservations':[],'scene_manifest':manifest,'batch_index':bi,
              'conversion_binding':cb,'dataset_mapping':mp,'scenario_root':str(index),'artifact_root':str(index.parent),
              'scene_costs':[{'recording_id':r,'actual_anchor_timestamp_us':t,'allocated_bytes':4096} for r,t in ids],
              'total_committed_bytes':sum(r['committed_bytes'] for r in receipts)}
            return doc,rawsave(Path(bwork)/'LOCAL_C_RECEIPT.json',doc)
        def stop_spawn(argv,*args,**kw):
            calls['spawn'].append({'argv':argv,'native_process_spawned':False})
            assert argv[argv.index('--approval')+1]==ab['path']
            assert argv[argv.index('--approval-sha256')+1]==ab['sha256']
            runtime=json.loads(Path(argv[argv.index('--plan')+1]).read_text())
            assert runtime['controller_plan']==pb
            calls['runtime']=runtime
            raise RuntimeError('LOCAL_TEST_HARD_STOP_BEFORE_NATIVE_E_PROCESS')
        original_run_writer=adapter.run_writer
        def ewrap(p,r,w):
            if case=='E_request_wrong_root':r={**r,'output_root':str(work/'wrong_output')}
            if case=='E_bad_admission':r={**r,'admission':rawsave(Path(w)/'BAD_ADMISSION_FIXTURE.json',{'state':'REJECTED'})}
            return original_run_writer(p,r,w)
        real_under=cli.under
        def namespace_under(path,namespace):
            # Only the fixed POSIX project boundary is mirrored to this local
            # case root. Every other containment test is the original helper.
            if str(namespace)=='\\mnt\\disk1\\thsxw\\unitraj_av2_v1' or str(namespace)=='/mnt/disk1/thsxw/unitraj_av2_v1':namespace=work
            return real_under(path,namespace)
        args=types.SimpleNamespace(command='run',plan=Path(pb['path']),plan_sha256='0'*64 if case=='wrong_plan_hash' else pb['sha256'],approval=Path(ab['path']),approval_sha256=ab['sha256'])
        error=None
        bound_io.configure_accounting(None)
        with patch.object(cli,'server_preflight',return_value={'status':'LOCAL_TEST_DOUBLE_NOT_SERVER_EVIDENCE'}),patch.object(cli,'quiescent',side_effect=lambda *args:copy.deepcopy(status)),patch.object(cli,'under',side_effect=namespace_under),patch.object(cli,'invoke',side_effect=dispatch),patch.object(rpc_accounting,'AccountedFiles',Files),patch.object(adapter,'RPC',Rpc),patch.object(adapter,'run_captured',side_effect=stop_spawn),patch.object(adapter,'run_writer',side_effect=ewrap),patch.object(eauth,'PROJECT',work):
            try:cli.run(args)
            except Exception as exc:error=type(exc).__name__+': '+str(exc)
        bound_io.configure_accounting(None)
        actual=[len(calls[k]) for k in ('dispatch','reserve','spawn')]
        wanted=[1,1,1] if case=='accept_to_E_spawn_boundary' else ([0,0,0] if case in ('false_approval','wrong_plan_hash','changed_stage_cap','df_fail') else [1,0,0])
        ok=actual==wanted and error is not None and not list(work.rglob('*.h5'))
        if case=='accept_to_E_spawn_boundary':ok=ok and 'LOCAL_TEST_HARD_STOP_BEFORE_NATIVE_E_PROCESS' in error
        elif case=='false_approval':ok=ok and 'external approval is absent' in error
        elif case=='wrong_plan_hash':ok=ok and 'missing/changed bound file' in error
        elif case=='E_request_wrong_root':ok=ok and 'request output_root' in error
        elif case=='E_bad_admission':ok=ok and 'admission is not bound' in error
        elif case=='changed_stage_cap':ok=ok and 'live stage caps/fixed overhead differ' in error
        elif case=='df_fail':ok=ok and 'live df next-write floor rejected' in error
        results.append({'case':case,'pass':ok,'actual_call_counts':actual,'expected_call_counts':wanted,'error':error,'calls':calls,
          'source_final_plan_sha256':sha(PKG/'outputs_final/MACHINE_PLAN_V0_27.json'),'fixture_plan_sha256':pb['sha256']})
    report={'status':'PASS' if all(r['pass'] for r in results) else 'FAIL','cases':results,
      'final_entry_sha256':sha(PKG/'code/production_cli.py'),'adapter_sha256':sha(PKG/'code/e_writer_adapter.py'),
      'E_entry_sha256':sha(eroot/'code/run_dynamic_autobot_sample.py'),'actual_E_authority_validation':True,
      'native_E_processes_started':0,'H5_written':0,'server_access':False,'production_RPC_calls':0,
      'scope':'Final D run() with exact formal inputs and local environment/RPC/C doubles; actual D->E authorization derivation through native spawn boundary. Not native conversion/H5 retest.'}
    rawsave(root/'RESULT.json',report);print(json.dumps({'status':report['status'],'passed':sum(r['pass'] for r in results),'total':len(results)}))
    return 0 if report['status']=='PASS' else 1


if __name__=='__main__':raise SystemExit(main())
