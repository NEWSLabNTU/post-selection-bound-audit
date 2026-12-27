"""Original PC custodian. No action on import. No command-line issue mode.
Only the original operator may call after_handoff after a separate actual dispatch.
"""
import hashlib
import json
from pathlib import Path
import sys
import types

BASE = Path(__file__).resolve().parent
OLD = BASE.parent/'four_pc01'
T = OLD.parents[2]
M = T/'cl_mainline_operations_20261222'
B = OLD.parent/'join30/event30/bind241.json'
PINS = 'd2d257f184170a2d238ebd600144e24326f689af9e94a7defb73c514b9e5c73b'
BIND241 = '2f2a49224b4414c6cc1fd9097ed8426dde2299515ee7c95ca07256b35cfb31e3'
RECEIPT = 'e88774da3ae6c1fc849016820a2c45fda588a518e9ef2bedaffefaba56c78631'
CONFIG = 'ac3b9dd9cece469186b69db9de65cc80fccdeea085e8baf12573ebc0e66c2226'
REQUEST = 'cc10ff274612c00b8a5936e681147ea06b4f47c3d924fa6d1d4e13614ca59dea'
BINDING = '7dbcdbb0322a94b46c9af4513cc1df42d2877030d7ba52d6df7a7ac9499c24a1'
POINTS = '2b6e2977d6e643e00db2a450920e2a8f3d61c82bb186ba15b28ba32c52871489'
SIZE = 15612
FLAGS = frozenset(('original_custodian','exclusive241','unused','no_inflight','no_revocation',
                   'exits_zero','all_closed','primary8','supplement33','points_authenticated','current_dispatch'))


def need(ok):
    if not ok:
        raise ValueError('HOLD')


def sha(b):
    return hashlib.sha256(b).hexdigest()


def read(p,h):
    need(p.resolve(strict=True)==p)
    b=p.read_bytes()
    need(sha(b)==h)
    return b


def original(name,src):
    x=types.ModuleType(name)
    x.__file__=str(OLD/(name+'.py'))
    exec(compile(src,x.__file__,'exec'),x.__dict__)
    return x


def load_original():
    need(__debug__ and sys.flags.isolated and sys.dont_write_bytecode)
    need(Path.cwd()==T==Path(r'D:\Codex\2026-10-23\task-5') and
         BASE==T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/four_pc01_r2')
    lines=read(OLD/'PINS.txt',PINS).decode('ascii').splitlines()
    need(len(lines)==6)
    bundle={}
    for line in lines:
        h,n=line.split()
        need(n in ('four.py','validate.py','receive.py','synthetic.py','synthetic.txt','INTERFACE.md'))
        bundle[n]=read(OLD/n,h)
    need(len(bundle)==6)
    pc=original('receive',bundle['receive.py'])
    f=original('four',bundle['four.py'])
    need(pc.T==T and pc.HERE==OLD and pc.FP==POINTS and f.ID==pc.EVENT.name)
    need(sha(bundle['four.py'])==pc.CODE and sha(bundle['validate.py'])==pc.CHECK)
    bind=read(B,BIND241)
    v=f.parse(bind,'configuration')
    need(json.dumps(v,sort_keys=True,ensure_ascii=False,allow_nan=False).encode()==bind)
    need(v['configuration']==CONFIG and v['reader']==f.READER)
    return pc,f,bundle['four.py']


def check_order(order):
    # All four are exact independent pins. No prefix or caller-selected path.
    expected={'receipt':RECEIPT,'configuration':CONFIG,'request_sha256':REQUEST,'binding':BINDING}
    need(type(order) is dict and set(order)==set(expected))
    need(all(type(order[k]) is str and len(order[k])==64 and order[k]==v for k,v in expected.items()))


def rendered(data,binding):
    need(type(data) is bytes and len(data)==SIZE and sha(data)==REQUEST)
    need(type(binding) is str and binding==BINDING)
    return {'request_sha256':REQUEST,'bytes':SIZE,'binding':BINDING}


def offline(order):
    """Render in RAM only. Return administrative hashes only, never the request."""
    check_order(order)
    pc,f,source=load_original()
    for name,pin in [('OWNER_DENSE_FOUR_20261222.json',pc.OWNER),
                     ('DENSE_SUPPLEMENT_SCOPE_20261222_r3.md',pc.SCOPE),
                     ('DENSE_FOUR_AUTH_REFERENCE_20261222_r4.md',pc.REFERENCE),
                     ('CLAIMS_DENSE_FOUR_AUTH_REFERENCE_20261222_r4.txt',pc.CLAIMS)]:
        read(M/name,pin)
    raw=read(M/'records/DENSE_FOUR_POINTS24_01.json',POINTS)
    request,binding=pc.render(f,source,raw,POINTS,CONFIG,RECEIPT)
    return rendered(request,binding)


def after_handoff(order,preconditions):
    """Not for offline tests. Only after exclusive live dispatch and original checks."""
    try:
        need(type(preconditions) is dict and set(preconditions)==FLAGS)
        need(all(v is True for v in preconditions.values()))
        check_order(order)
        offline(order)
        pc,_,_=load_original()
        # Unchanged frozen caller re-renders from the same pinned bytes and constants.
        # Verify its actual outgoing bytes too, before custody can create a marker.
        orig=pc.render
        def checked_render(f,source,raw,fp,cfg,receipt):
            need(cfg==CONFIG and receipt==RECEIPT and fp==POINTS)
            data,binding=orig(f,source,raw,fp,cfg,receipt)
            rendered(data,binding)
            return data,binding
        pc.render=checked_render
        return pc.receive_once(config=CONFIG,receipt=RECEIPT,preconditions=dict(preconditions))
    except Exception:
        return {'hold':'preflight'}
