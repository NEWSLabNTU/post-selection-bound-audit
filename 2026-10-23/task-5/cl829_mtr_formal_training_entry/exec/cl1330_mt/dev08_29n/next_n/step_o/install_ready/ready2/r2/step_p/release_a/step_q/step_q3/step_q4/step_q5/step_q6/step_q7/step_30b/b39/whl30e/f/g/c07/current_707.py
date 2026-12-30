"""29O, software-only current baseline. No CLI, sender, authority or business call.
The coordinator authenticates the original evidence and its projection separately.
The historic first installation is never represented by this interface.
"""
import hashlib
import json
import re
from pathlib import PurePosixPath
from types import ModuleType

FIXED={'inner':'ea2a4bb922b40af397fbeb5d5233057a33c0cc2a891c857f88d6bc9413721bf7',
       'three':'1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0',
       'historic':'e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5',
       'admin':'0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649'}
SCOPE=dict(step='03_s07_f3',seed=20261007,purpose='minimum_usability_gate')
ROLES={'python','numpy','h5py','gate_source','deployment','imports','wayformer'}
GATE='/home/thsxw/cl829_mtr_scoring/p06_cl149_29q7_01/cl149_gate.py'
NP='numpy._core._multiarray_umath'


def need(ok,msg):
    if not ok:
        raise ValueError(msg)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def encode(x):
    return (json.dumps(x,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n').encode()


def pinned(x):
    return type(x) is str and re.fullmatch('[0-9a-f]{64}',x) is not None and x!='0'*64


def fixed(inputs):
    need(set(inputs)==set(FIXED) and all(sha(inputs[k])==h for k,h in FIXED.items()),'local releases')
    inner=json.loads(inputs['inner'])
    row,=[v for v in inputs['three'].decode('utf-8-sig').splitlines() if v.startswith('INDEPENDENT_LOCAL_3 ')]
    hist=inputs['historic'].decode('utf-8-sig').splitlines()
    # The independently registered binary/NumPy locks, never a copy from a live capture.
    alias=hist[17].split("'")[1]
    def one(i):
        h,=re.findall('[a-f0-9]{64}',hist[i-1])
        return h
    admin=ModuleType('admin_link')
    exec(compile(inputs['admin'],'admin_link.py','exec',dont_inherit=True),admin.__dict__)
    return admin,dict(modules={**inner['inner'],**json.loads(row.split(' ',1)[1])},
                      python=inner['python_path'],alias=alias,exe=one(19),numpy=one(45),native=one(46),
                      host='newslab-server-241',gate=GATE)


def check_file(v):
    need(set(v)=={'path','real','sha256'} and v['path']==v['real'] and pinned(v['sha256']),'file')
    path=PurePosixPath(v['path'])
    need(path.root=='/' and '..' not in path.parts and str(path)==v['path'],'path')


def review(payload,pin,documents,anchor,admin):
    """documents contains authenticated ordinary software records only.
    The independently signed projection maps them to fields, not vice versa.
    No measurement goes into this function.
    """
    need(type(payload) is bytes and sha(payload)==pin,'approval pin')
    ref=json.loads(payload)
    need(encode(ref)==payload and set(ref)=={'scope','origin','runtime','alias','native','documents',
        'deployment','imports','peer','history'} and ref['history']=='UNVERIFIED','form')
    need(ref['scope']==SCOPE and type(ref['scope']['seed']) is int and
         ref['origin']=='INDEPENDENT_CURRENT_29O','scope')
    need(set(documents)==ROLES==set(ref['documents']),'roles')
    for role in sorted(ROLES):
        buf=documents[role]
        need(type(buf) is bytes and buf.strip() and sha(buf)==ref['documents'][role]!=pin,'document '+role)
    rt=ref['runtime']
    need(set(rt)=={'host','python','versions','modules'} and rt['host']==anchor['host'],'host')
    need(set(rt['versions'])=={'python','numpy','h5py'} and
         all(isinstance(v,str) and v.strip() for v in rt['versions'].values()) and
         re.fullmatch(r'3\.10\.\d+',rt['versions']['python']) and rt['versions']['numpy']=='2.2.6','versions')
    need(rt['python']['path']==anchor['python'] and rt['python']['sha256']==anchor['exe']
         and ref['alias']==anchor['alias'],'python')
    mods=rt['modules']
    need(set(mods)==set(admin.MODULES) and set(anchor['modules'])==set(mods)-{'numpy','h5py','cl149_gate'}
         and all(mods[k]==v for k,v in anchor['modules'].items()),'fixed modules')
    need(mods['cl149_gate']['path']==anchor['gate'] and
         sha(documents['gate_source'])==mods['cl149_gate']['sha256'],'gate release')
    need(mods['numpy']['sha256']==anchor['numpy'],'numpy entry')
    native=ref['native']
    need(NP in native and native[NP]['sha256']==anchor['native'] and
         any(k.startswith('h5py.') for k in native),'native coverage')
    site=PurePosixPath(anchor['python']).parent.parent/'lib/python3.10/site-packages'
    for k in ('numpy','h5py'):
        need(mods[k]['path']==str(site/k/'__init__.py'),'library location')
    for k,v in native.items():
        p=PurePosixPath(v['path'])
        need(re.fullmatch(r'(numpy|h5py)(\.[a-zA-Z0-9_]+)+',k) and p.suffix=='.so'
             and p.parent==site.joinpath(*k.split('.')[:-1]) and p.name.split('.')[0]==k.split('.')[-1],
             'native location')
    files=[rt['python'],*mods.values(),*native.values()]
    for item in files:check_file(item)
    need(len(set(v['path'] for v in files))==len(files),'unique paths')
    bundle=dict(scope=SCOPE,runtime=rt,alias=ref['alias'],native=native)
    binding=sha(encode(bundle))
    need(ref['deployment']==binding,'deployment')
    need(ref['imports']==dict(binding=binding,reviewed_before_entry=True,
        scope='SOFTWARE_ONLY_NO_DATA') and ref['imports']['reviewed_before_entry'] is True,'import review')
    peer=ref['peer']
    need(set(peer)=={'host','versions'} and set(peer['versions'])==set(rt['versions']) and
         all(type(x) is str and x.strip() for x in [peer['host'],*peer['versions'].values()]),'peer')
    comparison={k:v==peer['versions'][k] for k,v in rt['versions'].items()}
    comparison['host']=rt['host']==peer['host']
    env=dict(scope=SCOPE,origin=ref['origin'],runtime=rt)
    return dict(environment=env,env_pin=admin.pin(env),native=native,alias=ref['alias'],
                reference=pin,comparison=comparison,history='UNVERIFIED',authorization=False)


def prepare(inputs,payload,pin,documents):
    admin,anchor=fixed(inputs)
    return review(payload,pin,documents,anchor,admin)
