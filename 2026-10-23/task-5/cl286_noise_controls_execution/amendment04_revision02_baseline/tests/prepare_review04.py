"""Build local pre-review identities and diff; deliberately does not freeze or deploy."""
from datetime import datetime
import difflib
import hashlib
import json
from pathlib import Path

PKG=Path(__file__).resolve().parents[1];TASK=PKG.parent;WS=TASK.parent;OLD=TASK/'amendment03';OUT=TASK/'amendment04_checks'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
inputs={
 'cl377_cl286_amendment04/PROMPT_CL286_AMENDMENT_04_DISPATCH.md':'25471634da884fe4c70f0f49064ea132630effa19a4a430a842a41abb9b8d798',
 'cl376_check_cl286_truth_transport/CHECK_CL286_TRUTH_STAGE_TRANSPORT.md':'417f8395574206a7ecedd95df8f8791cd4656106d39c2def44999aca8424bc4a',
 'cl360_cl286_amendment03/PROMPT_CL286_AMENDMENT_03_DISPATCH.md':'08ec78c3f6057547b47c8b26646af37ef93ccf0f969c356a48c3ec29ac7c1203',
 'cl351_cl286_amendment02/PROMPT_CL286_AMENDMENT_02_DISPATCH.md':'7571cf9f9672af5e459c17f4ed511b1fcd9e4ffc3f81b66023e979f49b0f8c43',
 'cl286_noise_controls_execution/CODE_FREEZE_CL286_AMENDMENT_03.md':'a1b4f6f317690f84ae5310a38ba6941259b4c730e8e7fe93c6dc1a6219aa8843',
 'cl286_noise_controls_execution/BINDINGS_CL286_TRUTH_v2.json':'a56f5ac16b18e63dc280e6129c90a448761ce69f7a59b1c188aa6e6244347c1f'}
checked=[]
for name,want in inputs.items():
    actual=sha(WS/name);assert actual==want,name
    checked.append(dict(path=str(WS/name),expected=want,actual=actual))
put(OUT/'PRE_REVIEW_INPUTS.json',dict(at=datetime.now().astimezone().isoformat(),files=checked,passed=True))
quote='''选 1。只准改两类断言：  (1) 传输、启动、回执与应答、运行目录、接续的行为断言。例如 success255 改为：远端在跑时重连、不退出；远端已不在且没有完成报告时停下回报。  (2) “cl286_truth.py 完全不变”一类的范围断言，改为两条：truth.py 只有派发准许的部分变了；其余每个函数逐字节不变，用函数级摘要比对，并列出准许改动的函数名单。  其余断言一律不改：分析、计数、门槛、15 次访问预算、每个角色只开一次、容量线、训练在跑时的 30 分钟规则。这些若与修订 04 冲突，停下回报。  回报里逐条列出：断言名、旧期望、新期望、依据的派发条目。'''
put(OUT/'USER_ASSERTION_RULING.json',dict(recorded_at=datetime.now().astimezone().isoformat(),source='user message in this chat',verbatim=quote))
def members(folder):return {p.relative_to(folder).as_posix():p for p in folder.rglob('*') if p.is_file() and '__pycache__' not in p.parts}
old,new=members(OLD),members(PKG);patch=[];changes=[]
for name in sorted(set(old)|set(new)):
    a=old[name].read_bytes() if name in old else b'';b=new[name].read_bytes() if name in new else b''
    if a==b:continue
    assert name.startswith('tests/') or name in ('cl286_controller.py','cl286_truth.py','cl286_preflight.py','cl286_runtime.py','config.json'),name
    changes.append(dict(file=name,old_sha256=hashlib.sha256(a).hexdigest() if name in old else None,new_sha256=hashlib.sha256(b).hexdigest() if name in new else None))
    patch.extend(difflib.unified_diff(a.decode('utf-8').splitlines(keepends=True),b.decode('utf-8').splitlines(keepends=True),
                 fromfile='amendment03/'+name if name in old else '/dev/null',tofile='amendment04/'+name if name in new else '/dev/null'))
for p in sorted((TASK/'amendment04_authority').iterdir()):
    if not p.is_file():continue
    name='amendment04_authority/'+p.name
    changes.append(dict(file=name,old_sha256=None,new_sha256=sha(p),basis='T8 exact authority copy'))
    patch.extend(difflib.unified_diff([],p.read_text(encoding='utf-8').splitlines(keepends=True),fromfile='/dev/null',tofile=name))
(OUT/'SOURCE_DIFF.patch').write_bytes(''.join(patch).encode('utf-8'))
put(OUT/'SOURCE_CHANGES.json',changes)
put(OUT/'PRE_REVIEW_SOURCE_SHA256.json',dict(at=datetime.now().astimezone().isoformat(),status='UNFROZEN PRE-REVIEW SNAPSHOT; NOT A DEPLOYMENT MANIFEST',
    files={name:sha(p) for name,p in sorted(new.items())},authorities={p.name:sha(p) for p in sorted((TASK/'amendment04_authority').iterdir()) if p.is_file()}))
baseline=json.loads((OUT/'BASELINE_03.json').read_text(encoding='utf-8'))
assert sha(OLD/'manifest.json')==baseline['source_manifest_sha256']
for name,want in baseline['files'].items():assert sha(OLD/name)==want,name
assert not (TASK/'amendment04_deploy.tar').exists()
assert not (TASK/'CODE_FREEZE_CL286_AMENDMENT_04.md').exists()
assert not (TASK/'BINDINGS_CL286_TRUTH_v3.json').exists()
put(OUT/'PRE_REVIEW_GATE.json',dict(at=datetime.now().astimezone().isoformat(),review_required_before_freeze=True,
    amendment04_package_exists=False,amendment04_freeze_exists=False,bindings_v3_exists=False,
    amendment04_remote_connections=0,amendment04_actual_truth_stage_started=False,amendment03_source_preserved=True))
print('Local inputs, source snapshot and diff ready:',len(changes),'changed/new/deleted files')
