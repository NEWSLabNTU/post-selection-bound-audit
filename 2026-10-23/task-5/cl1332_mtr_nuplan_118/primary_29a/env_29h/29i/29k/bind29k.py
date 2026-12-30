"""29K offline assembly after separate, authenticated coordinator review only.
No remote access. A raw candidate or a Boolean does not establish authority.
The issuer verifies both source documents and their approved pins externally.
"""
from hashlib import sha256
from pathlib import Path
from types import ModuleType
import json
import re
import sys

SOURCES = {
  "C6018": [
    "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/sources29j.py",
    "c0b20e2bad7d902b2dbef48e3b698e5060e66c1e5d38f6bcc03c29f30ff56043"
  ],
  "C6020": [
    "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/load29j.py",
    "4b6904cefb17ace292db3bffccfb18981b280dabe7b4c392b669e2200bb185fd"
  ],
  "C4607": [
    "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py",
    "82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996"
  ],
  "C5046": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py",
    "0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"
  ],
  "C4231": [
    "cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py",
    "6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33"
  ],
  "C3201": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
    "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
  ],
  "C3206": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
    "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
  ],
  "C4063": [
    "cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json",
    "a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0"
  ],
  "C6409": [
    "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/P06_BASE_29K.sh",
    "e39495d184dab9764d5fab7cf427ca0f93f65e50f0bb2b23f9293abfdea5bde7"
  ],
  "C6410": [
    "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/P06_LOAD_29K.sh.in",
    "ad96cf9205f8c56ec23c45ef1260b4afdff12afaafd5d8ff3dd05de5dafcec9d"
  ]
}
MODULES = ('sources29j.py','load29j.py','runtime06.py','admin_link.py','receive06.py',
           'witness.py','01_s06_f3.in')
BASE='P06_BASE_29K.sh'
TEMPLATE='P06_LOAD_29K.sh.in'
TOKEN=b'__P06_PAYLOAD__'
SCOPE=dict(step='01_s06_f3',seed=20261006,purpose='minimum_usability_gate')
OUTER=('cl149_gate','cl131','cl131.common','cl131.scoring')
LIBS=('numpy','h5py')


class Hold(Exception):
    pass


def need(ok,key):
    if not ok:
        raise Hold(key)


def sha(raw):
    return sha256(raw).hexdigest()


def encode(obj):
    return (json.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(',',':'),
                       allow_nan=False)+'\n').encode('utf8')


def strict(raw):
    value=json.loads(raw)
    need(encode(value)==raw,'canonical')
    return value


def digest(x):
    return type(x) is str and re.fullmatch('[0-9a-f]{64}',x) is not None


def programs(files):
    need(set(files)=={Path(p).name for p,h in SOURCES.values()},'source_set')
    for p,h in SOURCES.values():
        need(sha(files[Path(p).name])==h,'source_pin')
    return json.loads(files['P06_REFERENCE_29H.json'])


def definitions(files):
    head,body=files[BASE].split(b"<<'P06_BASE_PY'\n",1)
    need(body.endswith(b'\nP06_BASE_PY\n'),'base_format')
    origin=ModuleType('origin29k')
    exec(compile(body[:-len(b'P06_BASE_PY\n')],BASE,'exec',dont_inherit=True),origin.__dict__)
    return origin


def verified(files, first, approval, first_pin, review_pin):
    """Only the externally fixed independent environment may enter the second script."""
    inner=programs(files)
    need(sha(first)==first_pin and sha(approval)==review_pin and first_pin!=review_pin,'release_pins')
    a,review=strict(first),strict(approval)
    need(set(review)=={'base_request_sha256','base_stdout_sha256','deployment_sha256','environment'}
         and review['base_request_sha256']==sha(files[BASE]) and review['base_stdout_sha256']==first_pin,
         'release')
    need(digest(review['deployment_sha256']) and
         review['deployment_sha256'] not in (first_pin,sha(files[BASE]),review_pin),'deployment')
    source=review['environment']
    need(set(source)=={'scope','origin','runtime'} and source['scope']==SCOPE
         and type(source['scope']['seed']) is int and type(source['origin']) is str
         and source['origin'].strip() and source['origin'] not in
         ('P06_29K_MEASURED','INSTALL_CANDIDATE_ONLY','SYNTHETIC_ONLY','SIBLING_ONLY'),'independent')
    need(a.get('kind')=='INSTALL_CANDIDATE_ONLY' and
         set(a)=={'kind','scope','python','host','modules','versions','installation'} and
         a['scope']==SCOPE and type(a['scope']['seed']) is int,'first')
    origin=definitions(files)
    host=origin.LOCK['host']
    need(a['host']==host and a['python']['path']==inner['python_path'] and
         a['python']['sha256']==origin.LOCK['exe'],'interpreter')
    need(set(a['versions'])=={'python','numpy','h5py'} and
         re.fullmatch(r'3\.10\.[0-9]+',a['versions']['python']) and
         a['versions']['numpy']=='2.2.6' and
         'h5py-'+a['versions']['h5py']+'.dist-info/'==origin.DIST['h5py'],'versions')
    need(set(a['modules'])==set(OUTER+LIBS) and
         set(a['installation'])==set(origin.PATHS)-set(OUTER+LIBS+('python',)),'completeness')
    for name,item in dict(a['modules'],python=a['python'],**a['installation']).items():
        need(set(item)=={'path','real','sha256'} and item['path']==item['real']==origin.PATHS[name]
             and digest(item['sha256']),'locations')
    need(a['modules']['numpy']['sha256']==origin.LOCK['numpy'] and
         a['installation']['native']['sha256']==origin.LOCK['native'],'numpy')
    for n in OUTER:
        need(a['modules'][n]['sha256']==origin.LOCK['external'][n][2],'static_drift')
    need(inner['source_template']==sha(files['01_s06_f3.in']) and inner['step']==SCOPE['step']
         and set(inner['unresolved_external'])==set(a['modules']),'manifest')
    independent=source['runtime']
    need(independent==dict(host=host,python=a['python'],versions=a['versions'],
         modules={**inner['inner'],**a['modules']}),'independent_difference')
    return dict(environment=source,env_pin=sha(encode(source)),base_stdout_sha256=first_pin,
                review_sha256=review_pin,deployed=True)


def render(files, first, approval, first_pin, review_pin):
    bound=verified(files,first,approval,first_pin,review_pin)
    template=files[TEMPLATE]
    need(template.count(TOKEN)==1 and b'\r' not in template,'template')
    payload=ascii(({n:files[n] for n in MODULES},bound)).encode('ascii')
    need(b'\n' not in payload and b'\r' not in payload and TOKEN not in payload,'literal')
    return template.replace(TOKEN,payload)


def accept_load(files, first, approval, first_pin, review_pin, actual, submitted, meta):
    """Original channel separately verifies log identity, timing, attribution and both exits."""
    envelope=verified(files,first,approval,first_pin,review_pin)
    need(submitted==render(files,first,approval,first_pin,review_pin),'request')
    need(meta['host']=='10.4.42.241' and type(meta['rc']) is int and meta['rc']==0 and
         meta['request_sha256']==sha(submitted) and meta['stdout_sha256']==sha(actual)
         and meta['stderr_sha256']==sha(b''),'transport')
    expected=envelope['environment']['runtime']
    packet=dict(scope=SCOPE,recipient='MTR nuPlan 118 原岗',kind='runtime_observed',
                origin='P06_29K_MEASURED',body=expected)
    report=strict(actual)
    names=report['resolved_only']
    need(type(names) is list and len(names)==19 and set(names)==set(expected['modules'])-set(LIBS),'members')
    need(actual==encode(dict(kind='SIBLING_ONLY',loaded=list(LIBS),resolved_only=names,
         scoring_process_attested=False,packet=packet,env_pin=envelope['env_pin'],
         base_stdout_sha256=first_pin,review_sha256=review_pin)),'witness')
    return 'SIBLING_PAIR_ONLY'


def main():
    # Future separately authorized offline preparation only. No stdin, network, or fallback.
    _,self_pin,first_pin,review_pin=sys.argv
    me=Path(__file__).resolve()
    need(sha(me.read_bytes())==self_pin,'builder')
    here=me.parent
    files={Path(p).name:(here.parents[4]/p).read_bytes() for p,h in SOURCES.values()}
    first=(here/'BASE_STDOUT_29K.json').read_bytes()
    approved=(here/'REVIEWED_ENV_29K.json').read_bytes()
    data=render(files,first,approved,first_pin,review_pin)
    dest=here/'P06_LOAD_29K.sh'
    with dest.open('xb') as out:
        need(out.write(data)==len(data),'size')
    need(dest.read_bytes()==data,'readback')
    print(dest.name,len(data),sha(data),'PC_ONLY_REVIEW_REQUIRED')


if __name__=='__main__':
    main()
