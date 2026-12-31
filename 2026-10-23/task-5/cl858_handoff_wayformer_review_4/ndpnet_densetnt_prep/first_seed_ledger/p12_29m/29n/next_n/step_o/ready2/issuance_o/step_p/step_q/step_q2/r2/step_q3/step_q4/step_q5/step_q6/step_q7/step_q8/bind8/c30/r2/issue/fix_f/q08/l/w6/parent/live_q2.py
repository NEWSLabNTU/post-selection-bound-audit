"""Authenticated fresh parent only. No authority or private paths on argv or in env.
Install as a flat, immutable parent-only package. Reuse the original runtime in place.
This module is the separately pinned owner passed to foreground_29n._which.
"""
from hashlib import sha256
from pathlib import Path
from types import ModuleType
from threading import Lock
import os
import sys
import time

FILES = {
    "parent_inproc.py": "f40ee86a8363daf6f8d7d79afeba238dc5effb6869d71f5d520026fe7b41381d",
    "parent_q.py": "4416e1a322aa2b5d1545fc6db59e3ef622e8f43d85b1211b5480fb65418e8df6",
    "client_q.py": "288dac210246e2b732e786e56125450aefe7d8423339b9d03e9585b0c11e6319",
    "events_p.py": "bed6d2311e55574d3f479ee60d3db606ed2e9c782f031791e8dbbed1701b4a46",
    "join2.py": "f3d2906dcfd0ab4daa4b9cda179915a553a68544d3c184e69ec0da82b88130bb",
    "control_q2.py": "e7cbd173f6905d0ffc980a504e7078519522e6f5acbd73d5b9335926c5664797",
    "kit_o.py": "6fbf5b7fa39dc76255f111f7278cfdf8a2126b4ce24488c1c900cfa1c47e04b6"
}
RT_NAME = 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/runtime_n/runtime_n.py'
RT_PIN = 'df7ea8a7eac569d6730b36f5487bf4053cc60e1753256331b7eeb0524a83930d'
TABLE_PIN = '48d9d928ee00a8eb78f76ee7865bc8336fe7b6149a370ad0000cb0a9f5e9bea9'
BILL_PIN = 'cd95728ff52937c20e4714090f8225d39ba268d2cd31aee710d0c4a304006a13'
_ONCE = Lock()
_CALL = Lock()
_NEXT = None

def need(v):
    if not v:
        raise ValueError('Q2-hold')

def digest(b):
    return sha256(b).hexdigest()

def checked(path, pin):
    p = Path(path)
    need(p.is_absolute() and p.resolve(strict=True)==p and p.is_file())
    b = p.read_bytes()
    need(digest(b)==pin)
    return b

def source(name, p, data):
    # Never import an unverified sibling or a cached .pyc.
    key = '_trusted_q2_'+name
    need(key not in sys.modules)
    mod = ModuleType(key)
    mod.__file__ = str(p)
    sys.modules[key] = mod
    exec(compile(data,str(p),'exec',dont_inherit=True),mod.__dict__)
    return mod

def parent_files(folder):
    return {n:checked(folder/n,h) for n,h in FILES.items()}

def load_parent(folder):
    verified = parent_files(folder)
    return tuple(source(Path(n).stem,folder/n,b) for n,b in verified.items())

def route(J,K,*,bill,table,parent_map,index,root,entry_pair,approved_fields,grant_bytes,grant_cap):
    need(digest(bill)==BILL_PIN and digest(table)==TABLE_PIN and
         type(entry_pair) is tuple and len(entry_pair)==2)
    keys = set(K.slots(bill).values())
    need(set(approved_fields)==keys)
    pins,installed,caps = {},{},{}
    for name in keys:
        h,size,cap = approved_fields[name]
        need(J.pin(h) and K.pos(size) and K.pos(cap) and size<=cap)
        pins[name],installed[name],caps[name] = h,(h,size),cap
    # These are the independent approvals. Actual reread is by K.install_once.
    # The caller must authenticate that same installation receipt before invocation.
    out = J.route(bill,table,parent_map,pins,installed,root,entry_pair,
                  len(grant_bytes),caps,grant_cap,index)
    need(out==entry_pair)
    return out

def supervise(entry,digest):
    """Original foreground parent calls this exact function, at most once."""
    global _NEXT
    need(_NEXT is not None and _CALL.acquire(False))
    handle,_NEXT = _NEXT,None
    return handle.supervise(entry,digest)

def run(*,live_pin,root,entry_pair,attempt,bill,table,parent_map,index,approved_fields,
        g,witness,terms,trust,grant_bytes,grant_cap,append,account,channels):
    """Under one authenticated release in a fresh, isolated parent.
    Only the controller may call this. Never pass sealed, derived or pair here.
    """
    global _NEXT
    need(_ONCE.acquire(False) and _NEXT is None)
    need(sys.platform=='linux' and sys.flags.isolated and sys.dont_write_bytecode and __debug__
         and os.getuid()==os.geteuid()!=0 and not {'P12Q_SEND','P12Q_RECEIVE'} & os.environ.keys())
    need(callable(append) and callable(account))
    here = Path(__file__)
    checked(here,live_pin)
    me = sys.modules[__name__]
    need(me.run is run and me.supervise is supervise and here.name=='live_q2.py')
    P,Q,W,E,J,M,K = load_parent(here.parent)
    need(J.absolute(root) and J.absolute(attempt) and here.parent!=Path(root)
         and Path(root) not in here.parents and here.parent not in Path(root).parents)
    epoch = g['epoch']
    need(M.scope(J,g,witness,terms,epoch,time.time_ns(),grant_bytes) is True)
    K.terms_ok(J,trust,grant_bytes,epoch,grant_cap)
    entry = route(J,K,bill=bill,table=table,parent_map=parent_map,index=index,
                  root=root,entry_pair=entry_pair,approved_fields=approved_fields,
                  grant_bytes=grant_bytes,grant_cap=grant_cap)
    rt = Path(root)/RT_NAME
    runtime = source('runtime_n',rt,checked(rt,RT_PIN))
    _NEXT = Q.bind(events=E,wire=W,runtime=runtime,join=J,grant=g,witness=witness,
                   terms=terms,epoch=epoch,entry=entry,append=append,account=account,channels=channels)
    try:
        receipt = P.enter((me,str(here),live_pin),entry,attempt,terms)
        need(_NEXT is None and _CALL.locked())
        return receipt
    finally:
        _NEXT = None
