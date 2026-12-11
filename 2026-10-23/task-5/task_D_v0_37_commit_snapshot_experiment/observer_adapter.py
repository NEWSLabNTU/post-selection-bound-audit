"""Test-only wrapper around unchanged D adapter; intercept real RPC return.

No fake commit, dispatcher, output, or baseline. Original function is called
exactly once; its request/result are preserved. Observer writes only outside
artifact roots in the isolated test's fixed-overhead evidence namespace.
"""
import argparse,importlib.util,json,sys,time
from pathlib import Path
from observer_tools import save,snapshot

def main():
    p=argparse.ArgumentParser(add_help=False);p.add_argument('--request');p.add_argument('--request-sha256')
    args,_=p.parse_known_args()
    base=Path('/mnt/disk1/thsxw/unitraj_av2_v1/isolation/d34_idx_a1/package')
    sys.path[:0]=[str(base/'D'),str(base/'C')]
    from bound_io import load_bound,read_bound,sha
    request=load_bound({'path':args.request,'sha256':args.request_sha256});plan=load_bound(request['plan'])
    assert plan['mode']=='ISOLATION_E2E' and plan['isolation_stop_after_index'] is True
    obs=plan['test_commit_observer'];root=Path(obs['root'])
    assert root==Path(plan['isolation_root'])/'observer' and root.is_dir()
    adapter=read_bound(obs['actual_adapter'])
    assert adapter==base/'D/c_dispatch_adapter.py'
    assert sha(adapter)=='fccaebced6cb8fcba4fc2f08199bd6dc01820fb8a28dea1bcf9f640c0025a160'
    from ledger_client import LedgerClient
    original=LedgerClient.commit;calls=[]
    expected={str(Path(request['output_root'])/'recordings'/f'{i:06d}'):i for i in range(2)}
    assert len(request['recording_order'])==2
    def observed_commit(self,**kwargs):
        entered=time.time_ns()
        result=original(self,**kwargs) # one real, unchanged RPC request
        returned=time.time_ns();artifact=str(Path(kwargs['artifact_path']).resolve())
        if artifact in expected:
            ordinal=expected[artifact]
            assert ordinal not in calls and len(calls)==ordinal
            snap=snapshot(artifact,'IMMEDIATELY_AFTER_REAL_COMMIT_RETURN',
                 {'request':kwargs,'result':result,'rpc_enter_ns':entered,'rpc_return_ns':returned})
            save(root/f'commit-{ordinal:06d}.json',snap);calls.append(ordinal)
            if ordinal==1:
                first=next(path for path,index in expected.items() if index==0)
                save(root/'rec0-after-rec1-commit.json',snapshot(first,'AFTER_SECOND_RECORDING_COMMIT_RETURN'))
        return result
    LedgerClient.commit=observed_commit
    spec=importlib.util.spec_from_file_location('unchanged_d_adapter',adapter)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    try:
        module.main()
        assert calls==[0,1]
        save(root/'observer_completed_in_dispatcher.json',{'real_recording_commit_observer_calls':calls,'count':len(calls),
          'adapter_sha256':sha(adapter),'C_code_files_unchanged':True,'before_process_exit_ns':time.time_ns()})
    finally:LedgerClient.commit=original

if __name__=='__main__':main()
