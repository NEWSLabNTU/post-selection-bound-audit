"""Exactly one authorized two-recording run with commit/exit observation."""
import hashlib,importlib.util,json,os,sys,traceback
from pathlib import Path
BASE=Path('/mnt/disk1/thsxw/unitraj_av2_v1/isolation/d34_idx_a1/package')
ROOT=Path('/mnt/disk1/thsxw/unitraj_av2_v1/isolation/d37_obs_a1')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(BASE/'run_isolated.py')=='5066c68fc15e8cb54b6bdc362135fb1b17f367d5d53e9f0a684766c5eb7654a2'
spec=importlib.util.spec_from_file_location('d34_harness',BASE/'run_isolated.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.ROOT=ROOT
sys.path.insert(0,str(ROOT/'package'))
from observer_tools import save,snapshot,diff

def main():
    assert Path(__file__).resolve()==ROOT/'package/run_test.py' and not (ROOT/'reports').exists()
    gpu=m.cmd(['nvidia-smi']);assert gpu['exit_code']==0
    for n in ('reports','config','observer','work'):(ROOT/n).mkdir()
    for n in ('tmp','cache','mpl'):(ROOT/'work'/n).mkdir()
    os.environ.update(m.ENV);os.environ.update(TMPDIR=str(ROOT/'work/tmp'),TMP=str(ROOT/'work/tmp'),TEMP=str(ROOT/'work/tmp'),XDG_CACHE_HOME=str(ROOT/'work/cache'),MPLCONFIGDIR=str(ROOT/'work/mpl'))
    save(ROOT/'reports/nvidia.json',gpu)
    for rel,digest in m.load(BASE/'FILES.json').items():assert m.sha(BASE/rel)==digest
    for rel,digest in m.load(ROOT/'package/FILES.json').items():assert sha(ROOT/'package'/rel)==digest
    original_cfg=m.load(m.load(m.OLDPLAN)['scheduler_config']['path'])
    before=m.prod_snapshot(original_cfg);save(ROOT/'reports/production_before.json',before)
    sys.path[:0]=[str(BASE/'D'),str(BASE/'C')]
    d,cp,cfg,client,ident=m.start_service('regular')
    old=BASE.parent/'regular/plan.json';plan=m.load(old)
    plan.update(run_id='d37-real-commit-observer',scheduler_config=m.bind(cp),endpoint=cfg['endpoint'],isolation_root=str(ROOT),output_namespace=str(d/'run'))
    plan['scheduler_identity']={**ident,'code_files':[m.bind(p) for p in sorted((BASE/'C').glob('*.py'))]}
    plan['components']['dispatcher'].update(entry=m.bind(ROOT/'package/observer_adapter.py'),support_files=[m.bind(ROOT/'package/observer_tools.py')])
    plan['test_commit_observer']={'root':str(ROOT/'observer'),'actual_adapter':m.bind(BASE/'D/c_dispatch_adapter.py'),
        'purpose':'real commit-return vs dispatcher-exit metadata snapshot; no producer semantics changed'}
    pp=d/'plan.json';save(pp,plan)
    ap=d/'approval.json';save(ap,{'approved':True,'mode':'ISOLATION_E2E','plan_sha256':sha(pp),'batch_ids':plan['batch_ids'],
      'endpoint':plan['endpoint'],'scheduler_config_sha256':sha(cp),'output_namespace':plan['output_namespace'],
      'cpu_processes':1,'internal_threads':1,'load_data_workers':1,
      **{k:False for k in ('wayformer','full_h5','training','retry','scheduler_restart','close_held')}})
    result={'status':'FAILED_NO_RETRY'}
    code,out,err=m.execute([str(m.PY),'-B',str(BASE/'D/production_cli.py'),'run','--plan',str(pp),'--plan-sha256',sha(pp),'--approval',str(ap),'--approval-sha256',sha(ap)],'observed_cli')
    if code==0:
        work=d/'run/isolated-tiny-01'
        ex=m.load(work/'dispatch.exit.json');launch=m.load(work/'dispatch.launch.json')
        assert ex['exit_code']==0 and not ex['timed_out'] and not any(ex['overflow'])
        assert m.load(ROOT/'observer/observer_completed_in_dispatcher.json')['count']==2
        comparisons=[]
        for i in range(2):
            pre=m.load(ROOT/'observer'/f'commit-{i:06d}.json')
            assert pre['pid']==launch['pid'] and pre['commit']['rpc_return_ns']<=pre['started_ns']<pre['finished_ns']<ex['finished_unix_ns']
            post=snapshot(pre['root'],'AFTER_DISPATCHER_PROCESS_EXIT')
            save(ROOT/'observer'/f'exit-{i:06d}.json',post);comparisons.append(diff(pre,post))
        result={'status':'OBSERVATION_COMPLETE','dispatcher_exit':ex,'dispatcher_identity':launch,'comparisons':comparisons,
           'rec0_at_second_commit':diff(m.load(ROOT/'observer/commit-000000.json'),m.load(ROOT/'observer/rec0-after-rec1-commit.json')),
           'baseline_captured_in_real_producer_at_commit_return':True,'converter_semantics_unchanged':True,'ordinary_cli_exit':code}
    else:result.update(ordinary_cli_exit=code,error=err.decode()[-3000:])
    after=m.prod_snapshot(original_cfg);save(ROOT/'reports/production_after.json',after);assert before['sha256']==after['sha256']
    for proc,identity,sd,so,se in m.SERVICES:
        save(sd/'final_status.json',client.status())
        if proc.poll() is None:
            assert m.ticks(proc.pid)==identity['start_ticks'];proc.terminate();proc.wait(timeout=15)
        save(sd/'scheduler.exit.json',{'pid':proc.pid,'exit_code':proc.returncode,'only_new_isolated_service':True});so.close();se.close()
    result.update(production_records_unchanged=True,new_conversion_runs=1,recordings=2,anchors=2,H5_run=False,production_operations=False,retry=False)
    save(ROOT/'reports/FINAL.json',result);print(json.dumps(result,sort_keys=True),flush=True)
    return 0 if code==0 else 1
if __name__=='__main__':raise SystemExit(main())
