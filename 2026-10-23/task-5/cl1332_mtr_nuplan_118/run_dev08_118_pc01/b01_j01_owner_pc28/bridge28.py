"""Isolated CPU child, private stdin only. The four result buffers are never reopened by path."""
import hashlib,json,os,sys,types
from pathlib import Path

def check(ok):
    if not ok:raise ValueError('bound CPU input')

def read_inputs(stream):
    pins=json.loads(stream.readline())
    check(type(pins) is list and len(pins)==6)
    blocks=[]
    for pin in pins:
        size=stream.read(8)
        check(len(size)==8)
        n=int.from_bytes(size,'big')
        data=stream.read(n)
        check(len(data)==n and hashlib.sha256(data).hexdigest()==pin)
        blocks.append(data)
    check(stream.read(1)==b'')
    return blocks

def module(name,source):
    check(name not in sys.modules)
    mod=types.ModuleType(name)
    mod.__file__=str(Path.cwd()/(name+'.py'))
    sys.modules[name]=mod
    exec(compile(source,mod.__file__,'exec'),vars(mod))
    return mod

def bound(stream):
    check(os.environ.get('CUDA_VISIBLE_DEVICES')=='')
    gate,code,geo,fwd,cause,summary=read_inputs(stream)
    G=module('gate_evidence_mtr',gate)
    N=module('neighbours28',code)
    check(N.G is G)
    controls=json.loads(summary)['controls']
    doc=N.judge(json.loads(geo),json.loads(fwd),json.loads(cause),controls)
    doc.update(geometry_sha256=G.sha(geo),forward_sha256=G.sha(fwd),cause_sha256=G.sha(cause),
               program_sha256=G.sha(code),labels_read=False)
    G.new_json('judgment.json',doc)
    print('B10_NEIGHBOURS',json.dumps(doc,sort_keys=True))
    return 0 if doc['status']=='pass' else 3

if __name__=='__main__':
    sys.exit(bound(sys.stdin.buffer))
