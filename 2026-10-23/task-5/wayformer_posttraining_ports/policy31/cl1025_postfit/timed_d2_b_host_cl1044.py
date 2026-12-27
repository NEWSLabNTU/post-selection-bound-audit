"""Wall-clock stage measurement for the authorized host-synthetic rehearsal only."""
import functools, json, sys, time
from pathlib import Path

def timed(key, fn, totals):
    @functools.wraps(fn)
    def wrapped(*args, **kwargs):
        start=time.perf_counter()
        try:
            return fn(*args, **kwargs)
        finally:
            totals[key]=totals.get(key,0.0)+time.perf_counter()-start
    return wrapped

def main(argv):
    if argv.count('--mode')!=1 or argv[argv.index('--mode')+1]!='host-synthetic':
        raise ValueError('host-synthetic only')
    import run_d2_b_chain_cl1044 as chain
    import d2_dayseries_b as b
    totals={}
    def load(code):
        c,l,r,shas=original_load(code)
        c.Dev.__init__=timed('feature_verify',c.Dev.__init__,totals)
        l.open_label_table=timed('label_open_validate',l.open_label_table,totals)
        for name in ('__init__','policy','average'):
            setattr(r.Reporter,name,timed('reporter',getattr(r.Reporter,name),totals))
        return c,l,r,shas
    original_load=b.load_frozen
    b.load_frozen=load
    b.rebuild_actions=timed('rebuild_six_actions',b.rebuild_actions,totals)
    b.CMP.compare=timed('comparator',b.CMP.compare,totals)
    call=chain.subprocess.call
    def observe(command):
        target=Path(command[2]).name
        if target=='d2_dayseries_b.py':
            return b.main(command[3:])
        if target=='d2_f1.py':
            return timed('F1_wall_including_startup',call,totals)(command)
        return call(command)
    chain.subprocess.call=observe
    try:
        rc=chain.main(argv)
    finally:
        chain.subprocess.call=call
        print('CL1044_STAGE_SECONDS '+json.dumps(totals,sort_keys=True),flush=True)
    out=Path(argv[argv.index('--out')+1])
    if rc==0:
        record=json.loads((out/'run_record.json').read_bytes())
        print('CL1044_LOADED_MODULE_SHA256 '+json.dumps(record['module_sha256'],sort_keys=True),flush=True)
    return rc

if __name__=='__main__':
    sys.exit(main(sys.argv[1:]))
