"""D snapshot-format correction only; never reruns the ordinary microbatch."""
import importlib.util,json,os,sqlite3,sys,traceback
from pathlib import Path
BASE=Path('/mnt/disk1/thsxw/unitraj_av2_v1/isolation/d34_idx_a1/package')
spec=importlib.util.spec_from_file_location('d34_original',BASE/'run_isolated.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
m.ROOT=m.P/'isolation/d34_idx_a2';m.PKG=BASE
def main():
    assert not (m.ROOT/'reports').exists()
    gpu=m.cmd(['nvidia-smi']);assert gpu['exit_code']==0
    for n in ('reports','config','work'):(m.ROOT/n).mkdir()
    for n in ('tmp','cache','mpl'):(m.ROOT/'work'/n).mkdir()
    os.environ.update(m.ENV);os.environ.update(TMPDIR=str(m.ROOT/'work/tmp'),TMP=str(m.ROOT/'work/tmp'),TEMP=str(m.ROOT/'work/tmp'),MPLCONFIGDIR=str(m.ROOT/'work/mpl'),XDG_CACHE_HOME=str(m.ROOT/'work/cache'))
    m.save(m.ROOT/'reports/nvidia.json',gpu)
    for rel,digest in m.load(BASE/'FILES.json').items():assert m.sha(BASE/rel)==digest
    assert m.sha(m.OLDPLAN)==m.OLDSHA
    plan=m.load(m.OLDPLAN);cfg=m.load(plan['scheduler_config']['path'])
    before=m.prod_snapshot(cfg);m.save(m.ROOT/'reports/production_before.json',before)
    snapshot=m.ROOT/'source_snapshot.sqlite3'
    src=m.rodb(cfg['ledger_path']);dst=sqlite3.connect(snapshot)
    try:src.backup(dst)
    finally:dst.close();src.close()
    # Immutable read of a completed private backup cannot create WAL/SHM.
    db=sqlite3.connect(snapshot.as_uri()+'?mode=ro&immutable=1',uri=True)
    try:integrity=db.execute('PRAGMA integrity_check').fetchone()[0]
    finally:db.close()
    assert integrity=='ok' and not any(Path(str(snapshot)+s).exists() for s in ('-wal','-shm','-journal'))
    m.save(m.ROOT/'reports/source_snapshot.json',{'binding':m.bind(snapshot),'integrity_check':integrity,'sidecars_absent':True,
           'method':'read-only source sqlite backup; immutable verification; no production changes'})
    sys.path[:0]=[str(BASE/'D'),str(BASE/'C')]
    try:result=m.run_index_tests(snapshot,cfg,plan)
    except Exception as exc:result={'status':'BLOCKED','error':type(exc).__name__+': '+str(exc),'traceback':traceback.format_exc()}
    after=m.prod_snapshot(cfg);m.save(m.ROOT/'reports/production_after.json',after)
    assert before['sha256']==after['sha256']
    for proc,ident,d,out,err in m.SERVICES:
        from ledger_client import LedgerClient
        m.save(d/'final_status.json',LedgerClient(m.load(d/'config.json')['endpoint']).status())
        if proc.poll() is None:
            assert m.ticks(proc.pid)==ident['start_ticks'];proc.terminate();proc.wait(timeout=15)
        m.save(d/'scheduler.exit.json',{'pid':proc.pid,'exit_code':proc.returncode,'only_new_isolated_service':True});out.close();err.close()
    result.update(production_records_unchanged=True,ordinary_microbatch_rerun=False,no_H5=True)
    m.save(m.ROOT/'reports/FINAL.json',result);print(json.dumps(result,sort_keys=True),flush=True)
    return 0 if result['status']=='PASS' else 1
if __name__=='__main__':raise SystemExit(main())
