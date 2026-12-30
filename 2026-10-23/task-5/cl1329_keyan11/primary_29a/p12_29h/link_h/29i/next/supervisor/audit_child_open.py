"""Administrative-only stand-in. Uses the two unchanged authorized definitions in isolation."""
import ast
import hashlib
import os
import sys
from pathlib import Path

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import supervise_p12_open as s

def install():
    raw=(HERE.parents[6]/'cl1328_wf_origin/p12_29h/fit_h/29i/next/owner_next_r2.py').read_bytes()
    if hashlib.sha256(raw).hexdigest()!='c55c529788c4d52638dc1a7d188ab50b1a9f3b5943e4458e976c21778b650ba8':
        raise SystemExit(41)
    body=[x for x in ast.parse(raw.decode('utf-8-sig')).body if isinstance(x,ast.FunctionDef)
          and x.name in ('require','_audit')]
    env={'os':os}
    exec(compile(ast.Module(body=body,type_ignores=[]),'<two functions>','exec'),env)
    sys.addaudithook(env['_audit'])

if __name__=='__main__':
    calls=[]
    def stub(reader,report):
        calls.append(1)
        report.update(completed=list(s.WORLDS),terminal='pending-external-exit',failure_class=None,
                      stages={k:dict(seconds=2,tree_peak_rss_bytes=4096,misses=0,samples=2,status='ok')
                              for k in s.LABELS},sample_misses=0,unmeasured=[],failed_stages=[],resource_error=None)
        return reader
    s.meter.wayformer=stub
    def owner(run):
        install()
        tok=object()
        if run(tok) is not tok:raise RuntimeError('stand-in')
        calls.append(2)
    try:
        code=s.worker('Wayformer',owner)
    except ValueError as exc:
        if exc.args==('WF_WRITE',) and calls==[1,2]:
            raise SystemExit(73)
        raise
    raise SystemExit(code if calls==[1,2] else 42)
