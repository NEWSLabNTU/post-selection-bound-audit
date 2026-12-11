"""Generate separately hashed deployment and evidence-adoption wrappers."""
from hashlib import sha256
import json
from pathlib import Path

TASK=Path(__file__).resolve().parents[1]
REC=TASK/'records'
oldroot='/tmp3/thsxw_wf/cl807/r4_s04_a02'
newroot='/tmp3/thsxw_wf/cl807/r4_scopefix_a03'
oldmanifest='76833ba60dfcea089346f73f8bd60f182b504f085f0f330d5e54d072f3b33f88'
newmanifest='cf19c196b68c41521d037c19abaa5f71982ff756860e10215fe757761ec1c8bf'
oldwave='7f386439d2a860f411686b9c66eca46e391aab066d387a40ed069bb4e146edb1'
newwave='46b3ad57e28ae9006cc328195465a5c5ebeda946e75d6938bf5c65d23afa3f7c'
source=REC/'install_cl807_s4_142.sh'
text=source.read_text().replace(oldroot,newroot).replace('inbox/cl807.tar.gz','inbox/scopefix.tar.gz')
for a,b in ((oldmanifest,newmanifest),(oldwave,newwave),
 ('f964659bc4cb2ce91fcec16e1060edd7de181557df0255a484b7aa5dde02d7a9','b6939dcd65c92a6cf137356c3bb00cb187b49f28d223be4dfd74aef46167783b'),
 ('781262','663884'),('!= 32','!= 33'),('32 locked','33 locked'),('files=32','files=33')):
    text=text.replace(a,b)
with (REC/'install_cl807_scopefix_142.sh').open('x',encoding='utf-8',newline='\n') as f:f.write(text)

raw=(TASK.parent/'cl471_wayformer_training/remote/ssh142_log/1926_10.2.15.142/stdout.txt').read_bytes()
if sha256(raw).hexdigest()!='fa93b53e84bbf19774c71ecb987f312bd559b99dcb9dbdc414fd864a42a0a301':
    raise ValueError('source CPU audit differs')
pins={}
for line in raw.decode().splitlines():
    if line.startswith('CL807_S3_CPU_GATE '):
        r=json.loads(line.split(' ',1)[1])
        pins[r['scope']+'_'+r['gate']+'.json']=r['receipt_sha256']
if len(pins)!=18:raise ValueError('expected 18 audited CPU receipts')
header="#!/usr/bin/env bash\nset -eu\nexec /usr/bin/python3 -I -S -B - <<'CL807_PY'\n"
body=r'''
import ast
from copy import deepcopy
from hashlib import sha256
import json
import os
from pathlib import Path
from shutil import disk_usage

OLD=Path('__OLDROOT__')
NEW=Path('__NEWROOT__')
PINS=__PINS__
digest=lambda data:sha256(data).hexdigest()
canon=lambda doc:json.dumps(doc,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()+b'\n'
def read(path,expected):
    raw=path.read_bytes()
    if digest(raw)!=expected:raise ValueError('source digest differs: '+str(path))
    return raw
def write(path,data):
    if path.resolve()!=path or disk_usage(NEW).free-len(data)<10**12:
        raise ValueError('destination or floor differs')
    with path.open('xb') as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    if path.read_bytes()!=data:raise ValueError('write readback differs')
before=json.loads(read(OLD/'WAVE.json','__OLDWAVE__'))
after=json.loads(read(NEW/'WAVE.json','__NEWWAVE__'))
allowed=dict(before,code_manifest_sha256='__NEWMANIFEST__',entrypoint='cl807_wayformer_noise_production/code/run_cl807_r2.py')
if after!=allowed:raise ValueError('scope or identity changed beyond new entry manifest')
oldmanifest=read(OLD/'BUNDLE_SHA256.txt','__OLDMANIFEST__')
newmanifest=read(NEW/'BUNDLE_SHA256.txt','__NEWMANIFEST__')
def manifest_files(root,raw):
    rows={}
    for line in raw.decode().splitlines():
        expected,name=line.split('  ',1)
        read(root/'bundle'/name,expected)
        rows[name]=expected
    return rows
oldfiles=manifest_files(OLD,oldmanifest)
newfiles=manifest_files(NEW,newmanifest)
added='cl807_wayformer_noise_production/code/run_cl807_r2.py'
if newfiles!={**oldfiles,added:'41dddca1cc74eca8e116aa0bfa19a36c2c4fe6e54bcbb756746e37c019c5bc32'}:
    raise ValueError('computation dependencies changed')
oldentry=OLD/'bundle/cl807_wayformer_noise_production/code/run_cl807.py'
newentry=NEW/'bundle'/added
def methods(path):
    tree=ast.parse(path.read_text())
    cls=next(x for x in tree.body if isinstance(x,ast.ClassDef) and x.name=='Run')
    return tree,{x.name:x for x in cls.body if isinstance(x,ast.FunctionDef)}
a,old=methods(oldentry)
b,new=methods(newentry)
dump=lambda obj:ast.dump(obj,include_attributes=False)
for name,node in old.items():
    if name not in ('zero_gate','access_gates') and dump(node)!=dump(new[name]):
        raise ValueError('unrelated method changed: '+name)
for before_name,after_name in (('zero_gate','zero_scope'),('access_gates','access_scope')):
    node=old[before_name]
    loop=next(x for x in node.body if isinstance(x,ast.For))
    expected=node.body[:node.body.index(loop)]+loop.body
    if dump(ast.Module(body=expected,type_ignores=[]))!=dump(ast.Module(body=new[after_name].body,type_ignores=[])):
        raise ValueError('scope computation changed')
if (OLD/'records/cpu_exec_01/exit.txt').read_bytes()!=b'0\n':raise ValueError('CPU source exit differs')
read(OLD/'records/cpu_exec_01/stdout.txt','1c699a0821d12c3147cfe4fbaeeddfaaa20e6acd7bce0da127467cf7ad92b891')
allsha='eca005f9d6fd9b929cfe270bb1f6a7319a29314ac4842b4ee4171eed8448e3a6'
ws={'rehearsal':'43217ee82e4c49795cdee0a58e44abad3e34edd9f1f64f7172c40f4c9369bbfe','production':allsha}
binding=dict(seed=20261006,checkpoint_sha256=before['checkpoint']['sha256'],formal_sha256=before['formal']['sha256'],
    cache_sha256=before['cache']['sha256'],code_sha256='__OLDMANIFEST__',input_window_set_sha256=allsha)
adopted=[]
pending=[]
for name,expected in sorted(PINS.items()):
    raw=read(OLD/'records'/name,expected)
    source=json.loads(raw)
    scope,gate=name[:-5].split('_',1)
    if (source['gate'],source['scope'],source['status'],source['binding'],source['window_set_sha256'])!=(gate,scope,'pass',binding,ws[scope]):
        raise ValueError('source receipt binding differs: '+name)
    rebound=deepcopy(source)
    rebound['binding']['code_sha256']='__NEWMANIFEST__'
    data=canon(rebound)
    check=deepcopy(rebound)
    check['binding']['code_sha256']='__OLDMANIFEST__'
    if check!=source:raise ValueError('evidence changed during rebinding')
    pending.append((NEW/'records'/name,data))
    adopted.append(dict(source=str(OLD/'records'/name),source_sha256=expected,target=str(NEW/'records'/name),
                        target_sha256=digest(data),scope=scope,gate=gate))
receipt=dict(kind='CPU_evidence_adoption',status='pass',source_work=str(OLD),work=str(NEW),
    old_manifest_sha256='__OLDMANIFEST__',new_manifest_sha256='__NEWMANIFEST__',
    old_entry_sha256=digest(oldentry.read_bytes()),new_entry_sha256=digest(newentry.read_bytes()),
    source_cpu_stdout_sha256='1c699a0821d12c3147cfe4fbaeeddfaaa20e6acd7bce0da127467cf7ad92b891',
    unchanged_methods=len(old)-2,cpu_method_AST_identical=True,all_old_dependencies_byte_identical=True,
    change='binding.code_sha256 only; evidence, windows and source receipts unchanged',receipts=adopted)
for path,data in pending:write(path,data)
write(NEW/'records/CPU_RECEIPT_ADOPTION.json',canon(receipt))
print('CL807_CPU_ADOPTION_PASS',json.dumps(dict(count=len(adopted),old_manifest=receipt['old_manifest_sha256'],
      new_manifest=receipt['new_manifest_sha256'],receipt_sha256=digest(canon(receipt))),sort_keys=True),flush=True)
for row in adopted:print('CL807_ADOPTED_CPU',json.dumps(row,sort_keys=True),flush=True)
'''
for token,value in {'__OLDROOT__':oldroot,'__NEWROOT__':newroot,'__PINS__':repr(pins),
 '__OLDWAVE__':oldwave,'__NEWWAVE__':newwave,'__OLDMANIFEST__':oldmanifest,'__NEWMANIFEST__':newmanifest}.items():
    body=body.replace(token,value)
with (REC/'adopt_cl807_cpu_scopefix_142.sh').open('x',encoding='utf-8',newline='\n') as f:
    f.write(header+body+'\nCL807_PY\n')
batch='put "'+str(REC/'package_scopefix_r2/scopefix.tar.gz').replace('\\','/')+'" '+newroot+'/inbox/scopefix.tar.gz\n'
with (REC/'cl807_scopefix_upload.sftp').open('x',encoding='utf-8',newline='\n') as f:f.write(batch)
for name in ('install_cl807_scopefix_142.sh','adopt_cl807_cpu_scopefix_142.sh','cl807_scopefix_upload.sftp'):
    path=REC/name
    print(name,sha256(path.read_bytes()).hexdigest())
