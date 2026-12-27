"""Pinned by the original operator before use. No deployment or scheduling."""
import hashlib, importlib, os, pathlib, sys, types

def run(delta, signers_sha):
    if not sys.flags.isolated or not sys.dont_write_bytecode or sys.flags.optimize:
        raise RuntimeError('isolated parent required')
    d=pathlib.Path(__file__).resolve().parent
    raw=(d/'DELTA.tsv').read_bytes()
    if hashlib.sha256(raw).hexdigest()!=delta:
        raise RuntimeError('delta mismatch')
    files=set()
    for line in raw.decode('ascii').splitlines():
        key,n=line.split('\t')
        p=d/n
        if p.parent!=d or p.resolve(strict=True)!=p or hashlib.sha256(p.read_bytes()).hexdigest()!=key:
            raise RuntimeError('source mismatch')
        files.add(n)
    if set(p.name for p in d.iterdir())!=files|{'DELTA.tsv'} or 'auto139' in sys.modules:
        raise RuntimeError('package conflict')
    pkg=types.ModuleType('auto139')
    pkg.__path__=[str(d)]
    sys.modules['auto139']=pkg
    return importlib.import_module('auto139.parent').serve(delta,signers_sha)

if __name__=='__main__':
    delta,signers=sys.argv[1:]
    print(run(delta,signers),flush=True)
