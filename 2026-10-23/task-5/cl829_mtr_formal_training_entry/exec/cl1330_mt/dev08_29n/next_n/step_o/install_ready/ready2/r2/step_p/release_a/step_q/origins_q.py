"""29Q. Offline comparisons only. No file, SSH, argv, environment or import of measured code."""
from hashlib import sha256
from pathlib import PurePosixPath
import json
import re
import copy

HOST='newslab-server-241'
WIRE='fc8c025f01d572e747f1f67244549d82ecb3d0ad2d85c2a600a8d83e9a3df373'
ORIGINAL='a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf'
A='ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd'
LEAVES=('cache_build.py','native_rows.py','ledger.py','semantics.py','model_adapter.py')
ROOT='/home/thsxw/cl131/formal_s20261007/code/cl131'
def h(data):
    return sha256(data).hexdigest()
def need(ok,code):
    if not ok:raise ValueError(code)
def version(s):
    return type(s) is str and re.fullmatch(r'[a-f0-9]{64}',s) and s!='0'*64
def unique(pairs):
    d=dict(pairs)
    need(len(d)==len(pairs),'duplicate')
    return d
def decode(raw):
    return json.loads(raw.decode('utf-8'),object_pairs_hook=unique)
def mounted(request, actual_rc, wrapper_rc, out, err, released_manifest, modules):
    """Check an already authenticated ticket's raw streams. No production authority here.
    Three core pieces stay on the separate historical branch. Five were not measured.
    """
    need(h(request)==WIRE,'wire')
    need(type(actual_rc) is int and actual_rc==0,'exit')
    need(type(wrapper_rc) is int and wrapper_rc==0,'wrapper')
    need(type(err) is bytes and not err,'stderr')
    need(h(released_manifest)==A,'release')
    mapping={}
    for line in released_manifest.decode('utf-8-sig').splitlines():
        key='  ./tools/cl131/'
        if key in line:
            digest,leaf=line.split(key,1)
            need(leaf not in mapping,'manifest duplicate')
            mapping[leaf]=digest
    need(set(modules)==set(LEAVES),'local set')
    rows=['MT241 CL131-A STATIC 5']
    result={}
    for n in LEAVES:
        need(h(modules[n])==mapping[n],'independent source')
        rows.append('%s %d %s'%(n,len(modules[n]),mapping[n]))
        result['cl131.'+n[:-3]]=dict(path=ROOT+'/'+n,real=ROOT+'/'+n,sha256=mapping[n])
    expected=('\n'.join(rows)+'\nEND MT241\n').encode('ascii')
    need(type(out) is bytes and out==expected,'stdout')
    return dict(status='STATIC_ONLY',extra=result,frame_sha256=h(out))
def project(prior, raw, authorized_digest, docs):
    """Partial projection of already approved, externally authenticated software origins.
    The independent reviewer owns the digest and authenticates issuer and host mapping.
    No live observations accepted. Preserve pending approval, import, peer and history roles.
    """
    need(h(prior)==ORIGINAL,'template')
    base=decode(prior)
    rt=base['runtime']
    need(version(authorized_digest) and h(raw)==authorized_digest,'issuer projection')
    x=decode(raw)
    need(set(x)=={'host','scope','origin','gate','python','h5py','documents'} and
         x['origin']=='INDEPENDENT_RELEASE' and x['host']==HOST and x['scope']==base['scope'],'origin')
    need(set(docs)==set(x['documents'])=={'gate_source','python','h5py'},'document set')
    for k,b in docs.items():
        need(type(b) is bytes and b.strip() and h(b)==x['documents'][k]!=authorized_digest,'document '+k)
    g=x['gate']
    gate=rt['modules']['cl149_gate']
    need(g==dict(path=gate['path'],real=gate['path'],sha256=h(docs['gate_source'])),'gate release')
    p=x['python']
    need(set(p)=={'alias','file','version'} and p['alias']==base['alias'] and p['file']==rt['python'] and
         type(p['version']) is str and re.fullmatch(r'3\.10\.\d+',p['version']),'python build')
    lib=x['h5py']
    need(set(lib)=={'version','entry','native'} and type(lib['version']) is str and lib['version'].strip()
         and type(lib['native']) is dict and lib['native'],'h5py distribution')
    root=PurePosixPath(p['file']['path']).parent.parent/'lib/python3.10/site-packages'
    ep=str(root/'h5py/__init__.py')
    module=lib['entry']
    need(set(module)=={'path','real','sha256'} and module['path']==module['real']==ep and
         version(module['sha256']),'h5py entry')
    for name,item in lib['native'].items():
        need(re.fullmatch(r'h5py(\.[a-zA-Z0-9_]+)+',name) and
             set(item)=={'path','real','sha256'} and item['path']==item['real'] and
             version(item['sha256']),'h5py native')
        path=PurePosixPath(item['path'])
        parts=name.split('.')
        need(str(path)==item['path'] and path.parent==root.joinpath(*parts[:-1]) and
             path.name.split('.')[0]==parts[-1] and path.suffix=='.so','h5py path')
    result=copy.deepcopy(base)
    result['documents'].update(x['documents'])
    result['runtime']['versions'].update(python=p['version'],h5py=lib['version'])
    result['runtime']['modules'].update(cl149_gate=g,h5py=module)
    result['native'].pop('h5py.<required_extensions>')
    result['native'].update(lib['native'])
    # Deliberately no payload signature or approval. The original consumer owns those checks.
    return result
