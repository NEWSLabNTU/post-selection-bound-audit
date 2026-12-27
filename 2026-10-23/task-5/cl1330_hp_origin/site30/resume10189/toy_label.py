"""No model or reader. Exercise administrative interfaces with a fictitious record only."""
from types import SimpleNamespace as NS
from pathlib import Path
import os,sys,json,hashlib,ho_common as U,ho_reader
import q6
from custody30.channel import H,C
def main(argv,site,caller_run):
    assert os.environ['CUDA_VISIBLE_DEVICES']=='' and sys.version.split()[0]=='3.10.22'
    assert all(os.environ[k]=='4' for k in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS'))
    assert U.np.__version__=='2.2.6'
    U.harden()
    f=site.binding.fields()
    root=Path(f['run_root'])
    assert str(root).startswith('/tmp/q6fixture_') and site.binding.run==caller_run
    root.mkdir()
    (root/'run').mkdir()
    auth=q6.PinnedAuthority(site.owner_key,site.counter_key,site.accounting,site.policy)
    session=q6.Session(site.plan,auth,site.signatures,site.storage)
    session.preflight(site.plan.purpose,str(root),site.plan.order,site.plan.release,caller_run=caller_run)
    run=NS(site=site,registration_attempted=False,accounting=site.accounting,session=session,
        a=NS(mode='real',release=f['release'],shared_line=f['shared_log_start_line_sha256'],config_sha=f['config_sha256']),
        server_log=f['run_dir']+'/ACCESS_LOG_HO7B_MULTI.jsonl',root=str(root),opened=False,reserved=False,
        at=lambda stage:U.append_line(root/'run/EVENTS.jsonl',dict(event='stage',stage=stage,time=U.now())))
    def ctor():
        assert site.accounting.phase=='registered' and not run.opened
        return prepared_log(run,ho_reader)
    run.at('environment')
    log=registered_reader(run,ctor)
    assert log.begin('2026-01-01 01:01:01 +0800',site.plan.release,H(Path(ho_reader.__file__).read_bytes()),'e'*64)==2
    assert run.opened and site.accounting.phase=='reader-linked'
    receipt=session.write(b'Q6 synthetic byte string only')
    assert receipt['readback'] is False and session.phase=='done'
    run.at('labels_closed')
    results={'WRITE_RECEIPT.json':H(C(receipt))}
    for label in ('RESULTS_MAIN.json','RESULTS_DESCRIPTIVE.json','SCENE_AGGREGATES.json'):
        dummy=C({'fixture':label})
        U.put(root/label,dummy)
        results[label]=H(dummy)
        if label=='RESULTS_MAIN.json':
            U.put_json(root/'MAIN_SEAL.json',results)
            results['MAIN_SEAL.json']=H((root/'MAIN_SEAL.json').read_bytes())
    run.at('finish')
    final=dict(label_openings=1,binding_sha256=site.binding.fingerprint(),exit_code=0,outcome='complete',
        child_failures=0,timing=dict(forwards=3,seconds=1.0),seconds=3.0,windows_read=4817,
        time=U.now(),retention_write_sha256=receipt['write_sha256'],main_sealed=True,results=results)
    U.put_json(root/'run/DONE.json',final)
    U.append_line(run.server_log,dict(final,event='closed',run_root=str(root)))
    return 0
