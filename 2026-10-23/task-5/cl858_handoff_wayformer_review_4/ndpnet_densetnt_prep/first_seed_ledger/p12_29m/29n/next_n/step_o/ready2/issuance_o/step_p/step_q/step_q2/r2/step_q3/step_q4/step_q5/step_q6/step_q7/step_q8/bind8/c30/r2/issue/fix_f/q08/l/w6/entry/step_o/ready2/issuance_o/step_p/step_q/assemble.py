"""Offline assembly. No deployment, authentication, business data access or invocation."""
from pathlib import Path
from hashlib import sha256
import re
Q=Path(__file__).resolve().parent
D=Q.parents[3]
L=D.parents[25]
BASE='8bd766168178f5148efdc76f057d22480bb7311378e8b0251b480cf5c6f62e5a'
BRIDGE='f37bb9c2f0e34a2cf5974f91bd68a676ac00d6ab6359d713d94d84f0c88a2c50'
KEYS=('20261006','20261007','20261008')
def checked(raw,h):
    if type(raw) is not bytes or sha256(raw).hexdigest()!=h:raise ValueError('software-pin')
    return raw
def get(p,h):
    return checked(p.read_bytes(),h)
def lookup(lines,num,suffix):
    row,=[v for v in lines if v.startswith('C%02d | sha | '%num)]
    _,_,p,h=row.split(' | ')
    if not p.endswith('\\'+suffix) or not re.fullmatch('[0-9a-f]{64}',h):raise ValueError('citation')
    return h
def registry():
    f=get(L/'cl1118_inputs/DELIVERY_NDP08_LEDGER_FINAL_20261214.md',
          'a18dd274a46bc9da80f60e302699f41bea53b295731ae6efcd4789388b61a50c').decode('utf8').splitlines()
    d=get(L/'cl1169_export/DELIVERY_CL1169_CL1170_NDPNET_DERIVED_20261214.md',
          'c1e5a89059c07c86f26923a18c92eb8d27461552defc9b004f4993d9e39da786').decode('utf8').splitlines()
    locks=dict(landing=lookup(d,1,'LANDED_CL1169.json'),scripts={
        'FACTS.tsv':lookup(f,1,'FACTS.tsv'),
        'run.py':'d2aed61ded65a3c049f61ce308f63765acb5240e6a1519f0c5286264280f273b',
        'emit.py':'1febf5befe788af7a14e6f5ee7d9500d758361e3d360610552617c4547a20c64',
        'independent.py':'3d8e4c85588ad3ae494aa149f2f42e3355b0864d67008bc09fc8af9ef2a1803f'})
    for i,k in enumerate(KEYS):
        prefix='s'+k[-2:]+'_a\\'
        locks[k]=dict(manifest=lookup(d,30+i,'ndpnet_'+k+'.manifest.json'),
                      receipt=lookup(f,32+i,prefix+'receipt.json'),
                      readback=lookup(f,29+i,prefix+'readback.json'))
    return locks

def build(issuer_bytes,independent_issuer_sha):
    """The controller must authenticate issuer provenance separately. Return bytes only."""
    checked(issuer_bytes,independent_issuer_sha)
    compile(issuer_bytes,'issuer_n.py','exec')
    body=get(Q/'keeper_n.py',BASE)
    binding=(independent_issuer_sha,registry())
    body+=('_BIND='+repr(binding)+'\n').encode('ascii')
    bp=D.parent/'owner_bridge.py'
    bridge={'__file__':str(bp),'__name__':'owner_bridge'}
    exec(compile(get(bp,BRIDGE),str(bp),'exec'),bridge)
    entry=bridge['entry'](sha256(body).hexdigest())
    entry=entry.replace(b'import sys\n',b"""import sys
import os as _os
_libnames = ('python%d.%d' % sys.version_info[:2], 'site-packages', 'dist-packages', 'lib-dynload')
_roots = tuple(_os.path.realpath(p) for p in sys.path
               if isinstance(p, str) and _os.path.isabs(p)
               and _os.path.basename(_os.path.normpath(p)) in _libnames and _os.path.isdir(p))
_children = tuple(root + _os.sep for root in _roots)
sys.path[:] = [p for p in sys.path
               if isinstance(p, str) and _os.path.isabs(p)
               and (_os.path.isdir(p) or (p.endswith('.zip') and _os.path.isfile(p)))
               and (_os.path.normpath(p) in _roots or _os.path.realpath(p).startswith(_children))]
del _libnames, _roots, _children, _os
""",1)
    get(bp,BRIDGE)
    output={'issuer_n.py':issuer_bytes,'keeper_n.py':body,'entry_n.py':entry}
    for k,v in output.items():compile(v,k,'exec')
    return output
