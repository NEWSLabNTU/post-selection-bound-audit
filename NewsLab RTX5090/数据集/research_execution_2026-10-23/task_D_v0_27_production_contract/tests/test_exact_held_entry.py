"""D quiescent -> unchanged C bridge -> unchanged D checker, on saved copies.

Only historical server path resolution is mirrored to hash-identical local
evidence. This proves local wiring, NOT current production root absence/status.
No service, RPC, production DB, H5, or source-copy mutation.
"""
import argparse,json,shutil,sqlite3,sys
from pathlib import Path
from unittest.mock import patch

PKG=Path(__file__).resolve().parents[1];sys.path.insert(0,str(PKG/'code'))
import production_cli as cli
from bound_io import binding,load_module,write_new,sha


def main():
    p=argparse.ArgumentParser();p.add_argument('--official',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    a.output=a.output.resolve();a.output.mkdir();ws=PKG.parent
    old=ws/'task_D_v0_12_held_preserving_gate_recovery'
    hb=binding(old/'config/HELD_EXCEPTION_BINDING.json');document=json.loads(Path(hb['path']).read_text())
    checker=binding(old/'code/held_exception.py')
    bridge_binding=binding(a.official/'task_C_v1_8/code/main_controller_held_exception.py')
    mr=ws/'task_D_v0_7_first_batch_limited_plan/morning_readback_v0_1'
    local=[ws/'task_D_v0_7_first_batch_limited_plan/code/run_first_batch.py',
      ws/'task_D_v0_7_first_batch_limited_plan/code/run_sample_h5_gate.py',mr/'state.json',
      mr/'logs/controller.stderr',mr/'logs/autobot.stderr']
    paths={item['path']:path for item,path in zip(document['evidence_files'],local)}
    for item in document['evidence_files']:
        if sha(paths[item['path']])!=item['sha256']:raise ValueError('historical evidence not identical')
    paths[document['reservation']['output_root']]=a.output/'ABSENT_ONLY_LOCAL_FIXTURE'
    bridge=load_module(bridge_binding,'held_bridge_local_wiring')
    original_factory=bridge.ExactHeldExceptionValidator.approved_d_v0_12
    def adapted_factory(**kwargs):
        obj=original_factory(**kwargs)
        # Do not replace validation, its result, binding, or hashes; redirect only
        # exact historical POSIX path lookups to the retained Windows mirrors.
        obj._checker.__globals__['Path']=lambda value: paths.get(str(value),Path(value))
        return obj
    results=[]
    for when in ('preclose','postclose'):
        src=ws/'task_D_v0_18_autobot_close_and_continuation_rehearsal/server_capture'/(when+'_live_backup')/'ledger.sqlite3'
        root=a.output/when;root.mkdir();db=root/'copy.sqlite3';before={}
        for suffix in ('','-wal','-shm'):
            origin=Path(str(src)+suffix)
            if origin.exists():
                before[suffix]=sha(origin);shutil.copy2(origin,Path(str(db)+suffix))
        con=sqlite3.connect(db.as_uri()+'?mode=ro',uri=True);con.row_factory=sqlite3.Row
        try:rows=[dict(r) for r in con.execute('SELECT * FROM reservations ORDER BY rowid')]
        finally:con.close()
        plan={'mode':'PRODUCTION','held_exception':{'binding':hb,'checker':checker,'bridge':bridge_binding}}
        def selected_loader(blob,name):
            if blob==bridge_binding:return bridge
            return load_module(blob,name)
        with patch.object(cli,'status_rpc',return_value={'reservations':rows}),patch.object(cli,'load_module',side_effect=selected_loader),patch.object(bridge.ExactHeldExceptionValidator,'approved_d_v0_12',side_effect=adapted_factory):
            try:cli.quiescent(plan,{'ledger_path':str(db)});accepted=True;error=None
            except Exception as exc:accepted=False;error=type(exc).__name__+': '+str(exc)
        unchanged=all(sha(Path(str(src)+suffix))==digest for suffix,digest in before.items())
        results.append({'case':when,'pass':accepted==(when=='postclose') and unchanged,'accepted':accepted,
          'error':error,'original_backup_unchanged':unchanged,'source_sha256':before,
          'unsettled':[{k:r[k] for k in ('token','state','actual_written_bytes','reserved_bytes')} for r in rows if r['state'] in ('ACTIVE','HELD')]})
    result={'status':'PASS' if all(r['pass'] for r in results) else 'FAIL','cases':results,
      'entry_sha256':sha(PKG/'code/production_cli.py'),'bridge':bridge_binding,'checker':checker,'binding':hb,
      'server_access':False,'rpc_calls':0,'production_mutations':0,
      'limitations':['Status rows are read from retained historical SQLite copies, not live RPC.',
        'Exact evidence paths are mirrored locally; output absence is a local fixture, not current production proof.',
        'Actual production preflight repeats unmodified native path/identity checks after separate approval.']}
    write_new(a.output/'RESULT.json',result);print(json.dumps({'status':result['status'],'passed':sum(r['pass'] for r in results),'total':len(results)}))
    return 0 if result['status']=='PASS' else 1


if __name__=='__main__':raise SystemExit(main())
