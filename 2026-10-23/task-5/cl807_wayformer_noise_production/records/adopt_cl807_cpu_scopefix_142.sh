#!/usr/bin/env bash
set -eu
exec /usr/bin/python3 -I -S -B - <<'CL807_PY'

import ast
from copy import deepcopy
from hashlib import sha256
import json
import os
from pathlib import Path
from shutil import disk_usage

OLD=Path('/tmp3/thsxw_wf/cl807/r4_s04_a02')
NEW=Path('/tmp3/thsxw_wf/cl807/r4_scopefix_a03')
PINS={'rehearsal_P.json': 'b1fa24e23365285d2a804b4855af156ab951ba7f25550e2c919f8e73618b5013', 'rehearsal_T.json': '0931eab67a87656701efcb813050536264067728968e3e270569e816912931d1', 'rehearsal_U.json': '6b35877269ebc8723387191f5c676a26e28213abe40978693aa920de1444dc92', 'rehearsal_K.json': 'a27f5f8684cfd5032c6ea70faddd42b2bcaaa489d495c7cb2e10f89f1c3b06d2', 'rehearsal_PREFIX.json': '81de1d83779d045a94ad420a4c74d7c7f7870feb4b7e0d297070fa857137b679', 'rehearsal_PSEUDO.json': '0dfbff85c332332b2ced5635735fad63c15ef4ba33fc64556f5f09f4f0ce57bb', 'rehearsal_CONSTRUCTED_LOCAL.json': '7f58faf40832c97729c2bf3aed488524873c9a1bd901308041a343fbf4c5c995', 'rehearsal_ZERO_RS.json': '6e15c64cfe40410c10e83ed492880ab5c6a6c3b3b1593349a91996caf4dcbc18', 'rehearsal_RECON.json': '35944b575cc516841b6bed57ffa28b0c8510f76094379845e6f21d2876246d4b', 'production_P.json': '124639a64bf9b299433e3f89eb9913643a676a9b94d1c47c1d28b932d91774a5', 'production_T.json': '3717a76bb64982793c5a5b684b8db11e12214092916cd13e9fc6bd0caf8c9d34', 'production_U.json': 'c46da2c81f45a1e6670ac03f60eb1e2885afbd886c36bb8c4894e388fcba355a', 'production_K.json': '9652ec25014d4b0ab53c1c9012728a3e9a4072216fb4dd43202a23ed44d2bc91', 'production_PREFIX.json': 'e9bf7a38b5d1ba8bedb7bc32352781e377ebbc7f7e9c926d12e0b607c389ce3b', 'production_PSEUDO.json': 'cdfaf371b1b7d8786ef2734ebee02bb98894349efb044c304a4c9e0187d9cad7', 'production_CONSTRUCTED_LOCAL.json': '12f0ed541c6d7d8cabe7a0a398f7fbbc41f36ed362c11afe548e641eee5b04e1', 'production_ZERO_RS.json': '2b06b63db48f8ee1ed40dff2d95ba2debc1bd88f9e17f432bed65303f3d3c474', 'production_RECON.json': 'b052df1bebf25cd849de11dbffa862263aead5d1d4dd6b7f863a166a3f86214b'}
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
before=json.loads(read(OLD/'WAVE.json','7f386439d2a860f411686b9c66eca46e391aab066d387a40ed069bb4e146edb1'))
after=json.loads(read(NEW/'WAVE.json','46b3ad57e28ae9006cc328195465a5c5ebeda946e75d6938bf5c65d23afa3f7c'))
allowed=dict(before,code_manifest_sha256='cf19c196b68c41521d037c19abaa5f71982ff756860e10215fe757761ec1c8bf',entrypoint='cl807_wayformer_noise_production/code/run_cl807_r2.py')
if after!=allowed:raise ValueError('scope or identity changed beyond new entry manifest')
oldmanifest=read(OLD/'BUNDLE_SHA256.txt','76833ba60dfcea089346f73f8bd60f182b504f085f0f330d5e54d072f3b33f88')
newmanifest=read(NEW/'BUNDLE_SHA256.txt','cf19c196b68c41521d037c19abaa5f71982ff756860e10215fe757761ec1c8bf')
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
    cache_sha256=before['cache']['sha256'],code_sha256='76833ba60dfcea089346f73f8bd60f182b504f085f0f330d5e54d072f3b33f88',input_window_set_sha256=allsha)
adopted=[]
pending=[]
for name,expected in sorted(PINS.items()):
    raw=read(OLD/'records'/name,expected)
    source=json.loads(raw)
    scope,gate=name[:-5].split('_',1)
    if (source['gate'],source['scope'],source['status'],source['binding'],source['window_set_sha256'])!=(gate,scope,'pass',binding,ws[scope]):
        raise ValueError('source receipt binding differs: '+name)
    rebound=deepcopy(source)
    rebound['binding']['code_sha256']='cf19c196b68c41521d037c19abaa5f71982ff756860e10215fe757761ec1c8bf'
    data=canon(rebound)
    check=deepcopy(rebound)
    check['binding']['code_sha256']='76833ba60dfcea089346f73f8bd60f182b504f085f0f330d5e54d072f3b33f88'
    if check!=source:raise ValueError('evidence changed during rebinding')
    pending.append((NEW/'records'/name,data))
    adopted.append(dict(source=str(OLD/'records'/name),source_sha256=expected,target=str(NEW/'records'/name),
                        target_sha256=digest(data),scope=scope,gate=gate))
receipt=dict(kind='CPU_evidence_adoption',status='pass',source_work=str(OLD),work=str(NEW),
    old_manifest_sha256='76833ba60dfcea089346f73f8bd60f182b504f085f0f330d5e54d072f3b33f88',new_manifest_sha256='cf19c196b68c41521d037c19abaa5f71982ff756860e10215fe757761ec1c8bf',
    old_entry_sha256=digest(oldentry.read_bytes()),new_entry_sha256=digest(newentry.read_bytes()),
    source_cpu_stdout_sha256='1c699a0821d12c3147cfe4fbaeeddfaaa20e6acd7bce0da127467cf7ad92b891',
    unchanged_methods=len(old)-2,cpu_method_AST_identical=True,all_old_dependencies_byte_identical=True,
    change='binding.code_sha256 only; evidence, windows and source receipts unchanged',receipts=adopted)
for path,data in pending:write(path,data)
write(NEW/'records/CPU_RECEIPT_ADOPTION.json',canon(receipt))
print('CL807_CPU_ADOPTION_PASS',json.dumps(dict(count=len(adopted),old_manifest=receipt['old_manifest_sha256'],
      new_manifest=receipt['new_manifest_sha256'],receipt_sha256=digest(canon(receipt))),sort_keys=True),flush=True)
for row in adopted:print('CL807_ADOPTED_CPU',json.dumps(row,sort_keys=True),flush=True)

CL807_PY
