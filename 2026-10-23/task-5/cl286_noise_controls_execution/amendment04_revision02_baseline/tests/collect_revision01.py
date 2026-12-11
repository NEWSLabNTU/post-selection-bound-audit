# -*- coding: utf-8 -*-
"""Number final assertions and map every one of the 1540 predecessor checks explicitly."""
from collections import defaultdict
from datetime import datetime
import ast
import hashlib
import json
from pathlib import Path
import re
TASK=Path(__file__).resolve().parents[2];PKG=TASK/'amendment04';OUT=TASK/'amendment04_revision01_checks';RUN=TASK/'amendment04_work/revision01_verified'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,v):p.write_bytes((json.dumps(v,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode())
parts=[RUN/'final1/legacy'/label/'results.json' for label in ('legacy','stop','new','preflight_inputs','preflight','controller')]
parts += [RUN/'final1/lifecycle'/label/'results.json' for label in ('unit','lifecycle')]
parts += [RUN/'final1/scope'/label/'results.json' for label in ('guards','revision03')]
parts += [RUN/'final2/native'/label/'results.json' for label in ('windows_journal','windows_m5')]
parts += [TASK/'amendment04_checks'/name for name in ('SCOPE.json','FUNCTION_SCOPE04.json')]
parts += [RUN/('final1/'+group+'/'+group+'/results.json') for group in ('fullscale','access','startup','cross','newunit','extra','preflight_start')]
parts += [TASK/'amendment04_work/revision01_windows_recovery_v2/results.json',OUT/'FOUR_FILE_FUNCTION_SCOPE.json']
checks=[];available=defaultdict(list);missing=[]
for part in parts:
    if not part.exists():missing.append(str(part.relative_to(TASK)));continue
    data=json.loads(part.read_bytes())
    if not data['passed'] or data.get('exceptions'):raise ValueError('failed final part: '+str(part))
    for row in data['checks']:
        assert row.get('ok',row.get('passed')),row
        item=dict(id=len(checks)+1,case=row['case'],name=row.get('check',row.get('name')),expected=row.get('want',row.get('expected')),
                  observed=row.get('got',row.get('actual')),passed=True,evidence=str(part.relative_to(TASK)))
        checks.append(item);available[item['case'],item['name']].append(item)
if missing:raise SystemExit('Pending final parts:\n'+'\n'.join(missing))
baseline=TASK/'amendment04_revision01_baseline/amendment04_checks/ACCEPTANCE.json';old=json.loads(baseline.read_bytes());assert len(old['checks'])==1540
def normalize(value):
    s=json.dumps(value,ensure_ascii=False,sort_keys=True)
    s=re.sub(r'\b[0-9a-f]{64}\b','<SHA256>',s)
    s=re.sub(r'(?:/tmp/cl286_amendment04_tests/|/mnt/d/Codex/|D:[\\/])[A-Za-z0-9_./\\: -]+', '<LOCAL_FIXTURE_PATH>',s)
    s=re.sub(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d+)?(?:[+-]\d\d:\d\d|Z)?','<CLOCK>',s)
    return s
def classify(prior,current):
    if prior['expected']==current['expected']:return '期望值未变'
    if prior['case']=='function scope04':return 'CL391 第 2/4/7/8/9/10 条：准许函数名单与新增传输函数；其余函数逐字节不变另见四文件证明'
    if (prior['case'],prior['name']) in {('transport04 acknowledgement timeout','timeout terminal is failed'),('lifecycle04 ack_timeout','actual role deadline exits failed'),('lifecycle04 conflicting_entry','conflicted remote retains timeout stop')}:
        return 'CL391 应答超时状态条：failed → ack_timeout'
    pid_names={('lifecycle04 kill_attach','remote has independent session/process group'),('lifecycle04 kill_attach','duplicate launch preserves original PID'),
               ('lifecycle04 kill_attach','attach retains original PID'),('lifecycle04 fullscale_disconnect','full-scale attach retains original PID')}
    if (prior['case'],prior['name']) in pid_names:
        assert all(type(ast.literal_eval(r['expected'])) is int and ast.literal_eval(r['expected'])>0 for r in (prior,current))
        return '同一断言表达式；新本机合成进程分配新的 PID，仍要求 attach/重复启动保留该次原 PID（T1/T4；CL391 第 6 条）'
    if (prior['case'],prior['name'])==('transport04 file lock and heartbeat','heartbeat identifies original process'):
        old_value,new_value=(ast.literal_eval(r['expected']) for r in (prior,current))
        assert old_value[1:]==new_value[1:] and all(type(v[0]) is int and v[0]>0 for v in (old_value,new_value))
        return '同一断言表达式；只替换本机测试进程 os.getpid() 的实际取值，run ID/冻结身份不变（T1/T6）'
    if (prior['case'],prior['name'])==('lifecycle04 preflight_continue','preflight continuation uses same run ID'):
        assert all(re.fullmatch(r'\d{8}T\d{6}-\d+',ast.literal_eval(r['expected'])) for r in (prior,current))
        return '同一断言表达式；新预检分配新的时间/nonce run ID，仍要求接续保持该次同一 ID（T5；CL391 第 7 条）'
    if normalize(prior['expected'])==normalize(current['expected']):return '同一断言表达式的本机合成路径/摘要/时间重新取值；不改变数值、计数或门槛期望'
    return 'UNCLASSIFIED'
mapping=[]
for prior in old['checks']:
    key=(prior['case'],prior['name']);assert available[key],key
    current=available[key].pop(0)
    mapping.append(dict(prior_id=prior['id'],current_id=current['id'],case=key[0],name=key[1],old_expected=prior['expected'],new_expected=current['expected'],basis=classify(prior,current)))
assert len(mapping)==1540 and len({r['current_id'] for r in mapping})==1540
put(OUT/'INHERITED_1540_DRAFT.json',dict(baseline_sha256=sha(baseline),mapping=mapping))
pending=[r for r in mapping if r['basis']=='UNCLASSIFIED']
if pending:
    put(OUT/'UNCLASSIFIED_EXPECTATIONS.json',pending)
    raise SystemExit(str(len(pending))+' differing expected values require explicit classification')
put(OUT/'INHERITED_1540.json',dict(baseline_sha256=sha(baseline),count=1540,mapping=mapping))
counts=defaultdict(int)
for row in checks:counts[row['case']]+=1
put(OUT/'ACCEPTANCE.json',dict(passed=True,at=datetime.now().astimezone().isoformat(),exceptions=[],checks=checks,counts=dict(counts),
    inherited_assertions=1540,inherited_mapping_sha256=sha(OUT/'INHERITED_1540.json'),parts={str(p.relative_to(TASK)):sha(p) for p in parts},
    production_sources={p.name:sha(p) for p in PKG.glob('cl286_*.py')},config_sha256=sha(PKG/'config.json'),
    function_scope_sha256=sha(OUT/'FOUR_FILE_FUNCTION_SCOPE.json'),assertion_source_diff_sha256=sha(OUT/'ASSERTION_SOURCE_DIFF.json')))
changed=[r for r in mapping if r['old_expected']!=r['new_expected']]
md=['# 断言差异表','',f'原有 1540 条逐一映射；{len(changed)} 条运行记录的期望字段不同。所有差异均在下表给出旧值、新值和依据。完整未变映射见 INHERITED_1540.json。','',
    '## 断言表达式与夹具适配（包括期望值仍为 True 的改动）','',
    '| 断言名/位置 | 旧期望 | 新期望 | 派发依据 |','|---|---|---|',
    '| timeout terminal is failed；actual role deadline exits failed；conflicted remote retains timeout stop | failed | ack_timeout | CL391 应答超时状态条 |',
    '| unproven finish retains 30 minutes (False, False) | 缺结束记录且 PID 不在也报超 30 分钟 | 训练状态无法证明已结束；不标记训练暂停 | CL391 第 5 条；活跃训练 1800 与 1800.01 断言原样保留 |',
    '| preflight * production files unchanged / no production path writes | DATA 内任何新增文件都禁止 | 已有 DATA 输入逐字节不变；唯一允许新增路径为 continuation；新目录归属/容量/元数据测试另验 | CL391 第 4 条；补充 01 运行目录断言类别 |',
    '| A no product files | 日志声称 A 无文件 | 日志明确 DATA/continuation 文件与 WORK 元数据 | CL391 第 4 条的两处说明修正 |',
    '| cl286_truth.py unchanged function interrupted_receipt | 函数摘要与修订 03 完全相同 | 第 2 条追加许可函数；其余函数摘要逐个不变 | CL391 第 2、10 条；FOUR_FILE_FUNCTION_SCOPE.json |',
    '| truth/preflight 新函数名单及 run_role 数值体证明 | 修订 04 原函数集合、旧 A 说明 | 明列本次新增传输函数；仅归一化获准的 A 说明后比较数值/打开/关闭字节 | CL391 第 1–10 条；数值逻辑未改 |',
    '| 活跃训练的两个旧门槛测试夹具 | 依赖测试机没有 PID 与结束记录 | 明确桩为原训练进程仍在；两个断言表达式/门槛不变 | CL391 第 5 条要求区分崩溃与仍在运行 |',
    '| tests/revision03.py：exactly three authorities appended（本次未再改） | 修订 03：len(added) == 3 | 修订 04：len(added[:3]) == 3 | 修订 04 T8 另加两份依据；FUNCTION_SCOPE04 精确检查后两条及旧配置相等；本次再补相对修订 02 总增量恰为 5 的断言，避免切片隐藏额外条目 |',
    '', '## 每条运行记录期望字段差异','', '| 原 ID → 新 ID | 断言名 | 旧期望 | 新期望 | 依据 |','|---|---|---|---|---|']
def cell(x):return json.dumps(x,ensure_ascii=False).replace('|','\\|').replace('\n','<br>')
for r in changed:md.append('| '+str(r['prior_id'])+' → '+str(r['current_id'])+' | '+r['case']+' / '+r['name']+' | '+cell(r['old_expected'])+' | '+cell(r['new_expected'])+' | '+r['basis']+' |')
(OUT/'ASSERTION_CHANGES.md').write_bytes(('\n'.join(md)+'\n').encode())
print(json.dumps(dict(passed=True,total=len(checks),inherited=1540,changed_expected_fields=len(changed)),ensure_ascii=False))
