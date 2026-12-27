"""Pinned by the original operator before use. No deployment or scheduling."""
import hashlib, importlib, os, pathlib, sys, types

def run(delta, action, *pins):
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
    if action=='handoff':
        transfer_sha,=pins
        return importlib.import_module('auto139.parent').serve(delta,transfer_sha)
    if action!='receive':
        raise ValueError('unknown custody action')
    science,common,facts,slot=pins
    os.umask(0o077)
    # Original authenticated operator supplies four exact one-line canonical documents
    # on stdin in this order. No paths, credentials or job reads.
    custody=importlib.import_module('auto139.custody')
    records={k:sys.stdin.buffer.readline(65537) for k in custody.ROLES}
    if sys.stdin.buffer.read(1) or any(len(v)>65536 for v in records.values()):
        raise ValueError('unexpected decision stream')
    return custody.receive(records,delta=delta,science_sha=science,common_sha=common,
                           facts_sha=facts,slot_sha=slot)

if __name__=='__main__':
    print(run(*sys.argv[1:]),flush=True)