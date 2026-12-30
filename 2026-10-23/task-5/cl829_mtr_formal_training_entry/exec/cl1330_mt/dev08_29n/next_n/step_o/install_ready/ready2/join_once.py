"""For an independently authorized dev08 decision process, imported by its trusted launcher.
No CLI, filesystem reads, production configuration, signature issuance, imports of task code
or data handling. Trusted pins and live measurements must come from different, authenticated
sources. Adapts existing administrative facts, not a new approval or a substitute access gate.
"""
import hashlib
import json
import re
import sys
import threading
from pathlib import PurePosixPath

ANCHORS = {
 "archive": "ebd0c30200e1f627bf018c07ab2c788bc11ff478a1827edc29462ce59f748116",
 "manifest": "2a0d39219edf823ba9c6d0042a84881b1ada759f38c05568b1943aa53472a7d4",
 "contract": "6728e5f07c7a7708743b32359f22b4ba7d883af83e31835d3aa50dc0495a946c",
 "request": "a104f28a4324fc4a08f1e4bd2a19da0ce196353e4d8178f21d0393be4d6d49eb",
 "order": "6f264310c162188880f66b9224e90aa9b292a3da05edc88e6c6623af631f1fdd",
 "receipt": "312925ab5986f00da9f3288d7de628b111cd2f403b6a9feab662036d4814c3a9",
 "verifier": "9624a09e5e62a518011fa6fd3c4c519606d451db8d712bbd450d7ee62c607228"
}
TEXT = "291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d"
LEGACY = "4422a5ffb94d330c87db37c6b27b754137d9d9d28e7b6f8b623cd3a6b4d430b8"
FILES=('scorer','eligibility','windows','matched','scene_manifest')
COMMON=('seed','split','purpose','formal_index','checkpoint')
VERSIONS={'C1':('package','registration'),
          'C2':('cache_index','ordinal_code','canonical_code','formal_reader','index_builder'),
          'C5':('f3_inputs','a1','groups')+FILES}
SCOPE='nuPlan Signature A / 8.6 / 1-7 / applicable clauses'
GATE_FILE='/home/thsxw/cl131/cl149_gate/cl149_gate.py'
HOST='newslab-server-241'
ROOT='/home/thsxw/cl829_mtr_scoring/dev08_29o_software_01'
LOCK=threading.Lock()
_used=set()

def need(ok,where):
    if not ok:
        raise ValueError(where)

def sha(x):
    need(type(x) is bytes,'expected bytes')
    return hashlib.sha256(x).hexdigest()

def ver(x):
    need(type(x) is str and re.fullmatch('[a-f0-9]{64}',x),'version')
    return x

def fields(x,names,tag):
    need(type(x) is dict and set(x)==set(names),tag)
    return x

def exact(x,y,tag):
    need(type(x) is type(y) and x==y,tag)

def unique(pairs):
    value=dict(pairs)
    need(len(value)==len(pairs),'duplicate field')
    return value

def unpack(payload,pin,tag):
    exact(sha(payload),ver(pin),tag)
    return json.loads(payload.decode('utf-8'),object_pairs_hook=unique)

def contact(payload,pin):
    x=unpack(payload,pin,'contact pin')
    fields(x,('development','registration','deployment'),'contact')
    d=x['deployment']
    for k,h in ANCHORS.items():
        exact(d[k],h,'receipt '+k)
    for k,v in dict(number=12846,job='MT08SW29O01',host=HOST,destination=ROOT,installation='source-only').items():
        exact(d[k],v,'deployment '+k)
    need(len(d['members'])==16 and d['members']['mtr_binding.py']=='af875d0eab5f22258b2bd0a464eaabccd47ca4a0cceda302dcd2d63ba3231447' and
         d['members']['scoring_entries.py']=='8358608423e3acfeaaadfcb3f33a6c44dc80c481300e9770d7cb2d44d1a5ceca','assembly')
    tree=sha(json.dumps(d['members'],sort_keys=True,separators=(',',':')).encode('ascii'))
    exact(tree,ver(d['tree']),'member tree')
    exact(x['registration']['text'],TEXT,'registered text')
    t=x['development']['target']
    exact(t['seed'],20261008,'seed')
    exact(t['split'],'dev','split')
    exact(t['purpose'],'minimum_usability_gate','purpose')
    return x

def origin_release(module_bytes, attestation, trusted_pin, original_reference):
    """For the original custodian only. Do not treat the observation or test file as an issuer."""
    ref=unpack(original_reference,LEGACY,'legacy observation')['gate_release']
    a=unpack(attestation,trusted_pin,'release and site pin')
    return _release(module_bytes,a,ref)

def _release(module_bytes,a,ref):
    fields(a,('release_record','deployment_record','host','path','module','installed','name'),'gate origin')
    ver(a['release_record'])
    ver(a['deployment_record'])
    exact(a['name'],'cl149_gate','module role')
    exact(a['host'],HOST,'host')
    exact(a['path'],GATE_FILE,'gate path')
    exact(ref['target'],a['path'],'observed path')
    exact(sha(module_bytes),ver(a['module']),'original bytes')
    exact(a['module'],ver(a['installed']),'installation')
    exact(len(module_bytes),ref['length_observed_only'],'observed length')
    exact(a['module'],ref['sha256_observed_only'],'observed version')
    return 'release-to-observation-only'

def project(x, issued, live, request_sha):
    """Translate the custodian's independent source and a controlled same-call reading into prior.
    The custodian verifies original documents, scope and declaration before providing the outside pin.
    Only administrative versions, flags and counts are accepted. Identities stay inside the process.
    """
    t=x['development']['target']
    d=x['deployment']
    fields(issued,('request','signature','deployment','source','ordinal','support'),'source envelope')
    exact(ver(issued['request']),ver(request_sha),'request pin')
    signature=fields(issued['signature'],('text','scope','record','declaration','complete'),'Signature A fields')
    exact(signature['text'],TEXT,'candidate')
    exact(signature['scope'],SCOPE,'Signature A scope')
    exact(signature['complete'],True,'declaration incomplete')
    ver(signature['record'])
    ver(signature['declaration'])
    need(signature['record'] not in (TEXT,x['registration']['earlier_record']),'excluded signature')
    record=fields(issued['deployment'],('receipt','tree','release'),'deployment fields')
    exact(record['receipt'],d['receipt'],'installation receipt')
    exact(record['tree'],d['tree'],'released tree')
    ver(record['release'])
    need(record['release'] not in (record['receipt'],d['order'],d['contract'],d['manifest'],d['archive']),
         'installation is not approval')
    source=fields(issued['source'],VERSIONS,'lanes')
    ordinal=fields(issued['ordinal'],('reference','basis'),'ordinal fields')
    ver(ordinal['basis'])
    ref=ver(ordinal['reference'])
    support=fields(issued['support'],('count_basis','identities','group_provenance','group_manifest'),'support')
    for h in support.values():
        ver(h)
    fields(live,('request','measured','members','identities','groups'),'live fields')
    exact(live['request'],request_sha,'current request')
    exact(live['members'],d['members'],'deployed files')
    measured=fields(live['measured'],VERSIONS,'measurement lanes')
    for lane,versions in VERSIONS.items():
        count=() if lane=='C1' else (('formal_count',) if lane=='C2' else ('formal_count','registered_count'))
        fields(source[lane],COMMON+versions+count,lane+' fields')
        fields(measured[lane],versions,lane+' live fields')
        for k in COMMON:
            exact(source[lane][k],t[k],lane+' '+k)
        for k in versions:
            exact(ver(source[lane][k]),ver(measured[lane][k]),lane+' '+k)
        if count:
            exact(source[lane]['formal_count'],t['formal_count'],lane+' total')
    exact(source['C1']['package'],d['archive'],'original archive')
    exact(source['C1']['registration'],TEXT,'C1 registration')
    exact(source['C2']['cache_index'],t['cache_index'],'cache')
    for k,v in x['development']['code'].items():
        exact(source['C2'][k],v,'C2 '+k+' origin')
    m=source['C5']['registered_count']
    need(type(m) is int and 0<m<=t['formal_count'],'registered count')
    ids=fields(live['identities'],('a1','s03','request'),'identity roles')
    for k,h in ids.items():
        exact(h,support['identities'],'C5 identity '+k)
    groups=fields(live['groups'],('provenance','manifest','reconstructed'),'group source')
    exact(groups['provenance'],support['group_provenance'],'group provenance')
    exact(groups['manifest'],support['group_manifest'],'group manifest')
    exact(groups['manifest'],measured['C5']['scene_manifest'],'manifest source')
    exact(groups['reconstructed'],measured['C5']['groups'],'group lookup')
    return dict(source=source,measured=measured,ordinal_reference=ref)

def loaded(x):
    """Require the original loader's measured modules, never install a shim or assign an export."""
    modules={}
    for name in ('scoring_entries','mtr_binding','boundary08','dev08_entry','joint08','f3_inputs',
                 'access_io','preconditions','order_gate','packing_gate','wfledger','wfledger.ledger','wfledger.storage','wfledger.history'):
        module=sys.modules.get(name)
        need(module is not None,'not loaded '+name)
        rel=(name.replace('.','/')+('/__init__.py' if name=='wfledger' else '.py'))
        need(rel in x['deployment']['members'],'unlisted '+name)
        path=str(PurePosixPath(ROOT)/rel)
        need(module.__file__==path and module.__spec__.origin==path,'origin '+name)
        modules[name]=module
    entry=modules['scoring_entries']
    binding=modules['mtr_binding']
    need(entry.BeforeRead is modules['boundary08'].BeforeRead and
         entry.assemble is modules['f3_inputs'].assemble,'entry identity')
    t=x['development']['target']
    for k,v in dict(SEED=t['seed'],CHECKPOINT=t['checkpoint'],FORMAL=t['formal_index'],PLAN_SHA=TEXT).items():
        exact(vars(binding).get(k),v,'export '+k)
    need(entry.gate is modules['f3_inputs'].gate and entry.gate is sys.modules.get('cl149_gate'),'gate identity')
    return entry

def enter_once(*,contact_bytes,contact_pin,source_bytes,source_pin,live_bytes,request_path,request_sha):
    """One forward into the original checked_dev08. The original launcher still owns exclusivity,
    authorization, external dependency identity and durable accounting. Never retry a failed call.
    """
    with LOCK:
        need(not _used,'already submitted')
        _used.add(ver(request_sha))
    x=contact(contact_bytes,contact_pin)
    issued=unpack(source_bytes,source_pin,'independent source')
    need(type(live_bytes) is bytes,'live projection')
    live=json.loads(live_bytes.decode('utf-8'),object_pairs_hook=unique)
    prior=project(x,issued,live,request_sha)
    return loaded(x).checked_dev08(request_path,request_sha,prior=prior)
