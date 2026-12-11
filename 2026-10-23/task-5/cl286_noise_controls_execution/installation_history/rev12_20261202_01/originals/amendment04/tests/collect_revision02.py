# -*- coding: utf-8 -*-
"""Number final assertions and map every one of the 4495 predecessor checks explicitly."""
from collections import defaultdict
from datetime import datetime
import ast
import hashlib
import json
from pathlib import Path
import re
TASK=Path(__file__).resolve().parents[2];PKG=TASK/'amendment04';OUT=TASK/'amendment04_revision02_checks';RUN=TASK/'amendment04_work/revision02_verified'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,v):p.write_bytes((json.dumps(v,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode())
parts=[RUN/'final1/legacy'/label/'results.json' for label in ('legacy','stop','new','preflight_inputs','preflight','controller')]
parts += [RUN/'final1/lifecycle'/label/'results.json' for label in ('unit','lifecycle')]
parts += [RUN/'final2/scope'/label/'results.json' for label in ('guards','revision03')]
parts += [RUN/'final1/native'/label/'results.json' for label in ('windows_journal','windows_m5')]
parts += [OUT/name for name in ('INHERITED_SCOPE_LEGACY.json','INHERITED_FUNCTION_SCOPE04.json')]
parts += [RUN/('final1/'+group+'/'+group+'/results.json') for group in ('fullscale','access','startup','cross','newunit','extra','preflight_start')]
parts += [TASK/'amendment04_work/revision02_windows_recovery1/results.json',OUT/'INHERITED_SCOPE_REVISION01.json']
parts += [RUN/'debug2/r02unit/r02unit/results.json', RUN/'final1/r02preflight/r02preflight/results.json', RUN/'final3/r02access/r02access/results.json', RUN/'final2/r02cross/r02cross/results.json', RUN/'final1/r02payload/r02payload/results.json', TASK/'amendment04_work/revision02_release_metadata1/results.json', TASK/'amendment04_work/revision02_windows_concurrent1/results.json', OUT/'FOUR_FILE_FUNCTION_SCOPE.json']
executions={}
for part in parts:
    folder=part.parent.parent
    record=folder/'EXECUTIONS.json'
    if 'revision02_verified' not in folder.parts or not record.exists():continue
    data=json.loads(record.read_bytes());rows=data['records'] if isinstance(data,dict) else data
    if any(row['case']==part.parent.name for row in rows):
        row=next(row for row in rows if row['case']==part.parent.name)
        assert row['passed'] and row['rc']==0,row
        if 'production_sources' in row:
            for name,digest in row['production_sources'].items():assert sha(PKG/name)==digest,name
            assert row['source_unchanged']
        executions[str(record.relative_to(TASK))]=sha(record)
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
baseline=OUT/'BASELINE_ACCEPTANCE_4495.json';old=json.loads(baseline.read_bytes());assert len(old['checks'])==4495
def normalize(value):
    s=json.dumps(value,ensure_ascii=False,sort_keys=True)
    s=re.sub(r'\b[0-9a-f]{64}\b','<SHA256>',s)
    s=re.sub(r'(?:/tmp/cl286_amendment04_tests/|/mnt/d/Codex/|D:[\\/])[A-Za-z0-9_./\\: -]+', '<LOCAL_FIXTURE_PATH>',s)
    s=re.sub(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d+)?(?:[+-]\d\d:\d\d|Z)?','<CLOCK>',s)
    return s
def classify(prior,current):
    if prior['expected']==current['expected']:return '期望值未变'
    if all(isinstance(r['expected'],str) for r in (prior,current)):
        try:before,after=(ast.literal_eval(r['expected']) for r in (prior,current))
        except (ValueError,SyntaxError):pass
        else:
            if isinstance(before,set) and isinstance(after,set) and before==after:
                return '同一集合期望逐元素相同；Python 集合 repr 的显示顺序随本机进程变化，断言表达式不变'
    key=(prior['case'],prior['name'])
    if key==('revision03','preflight no access_start'):
        assert (prior['expected'],current['expected'])==(False,True)
        return 'CL401 第 13 条：预检开始前保存原始日志 SHA，桌面容量失败也必须保留；容量门槛未改'
    if key==('revision01 process','group identity permission'):
        assert prior['expected']=='True' and 'PID 42' in current['expected']
        return 'CL401 第 14 条：可疑属主读不到基本身份，点名 PID 拒绝；不再伪报 alive=True'
    if key==('revision01 process','group permission exception is contained'):
        assert prior['expected']=='True' and 'cannot read /proc' in current['expected']
        return 'CL401 第 14 条：/proc 元数据错误显式停下，不再当作在或不在'
    if prior['case'] in ('function scope04','revision01 four file scope'):
        if 'new functions' in prior['name'] or 'truth new function inventory' in prior['name']:
            before,after=prior['expected'],current['expected']
            assert isinstance(before,list) and isinstance(after,list)
            added={'pending_directory','preflight_log_guard'} if 'controller' in prior['name'] else {'process_paths','process_metadata'}
            assert set(after)-set(before)==added and not (set(before)-set(after))
            return 'CL401 第 12–14 条：明确新增任务目录/只读预检/进程元数据辅助函数；其余函数字节证明见 FOUR_FILE_FUNCTION_SCOPE.json'
        if normalize(prior['expected'])==normalize(current['expected']):return 'CL401 第 12–16 条：获准函数的原样或专门异常名归一化摘要；其余函数逐字节不变'
        return 'UNCLASSIFIED'
    if normalize(prior['expected'])==normalize(current['expected']):return '同一断言表达式的本机合成路径/摘要/时间重新取值；数值、计数与门槛不变'
    pid_names={('lifecycle04 kill_attach','remote has independent session/process group'),('lifecycle04 kill_attach','duplicate launch preserves original PID'),
               ('lifecycle04 kill_attach','attach retains original PID'),('lifecycle04 fullscale_disconnect','full-scale attach retains original PID')}
    if key in pid_names:
        assert all(type(ast.literal_eval(r['expected'])) is int and ast.literal_eval(r['expected'])>0 for r in (prior,current))
        return '同一进程身份断言；新的本机合成进程 PID 取值，仍必须保留原 PID（继承 T1/T4）'
    if key==('transport04 file lock and heartbeat','heartbeat identifies original process'):
        old_value,new_value=(ast.literal_eval(r['expected']) for r in (prior,current))
        assert old_value[1:]==new_value[1:] and all(type(v[0]) is int and v[0]>0 for v in (old_value,new_value))
        return '同一心跳身份断言；仅本机测试 PID 重新取值（继承 T1/T6）'
    if key==('lifecycle04 preflight_continue','preflight continuation uses same run ID'):
        assert all(re.fullmatch(r'\d{8}T\d{6}-\d+',ast.literal_eval(r['expected'])) for r in (prior,current))
        return '同一预检接续断言；新的时间/nonce run ID，仍必须保持本次同一 ID（继承 T5）'
    return 'UNCLASSIFIED'
mapping=[]
for prior in old['checks']:
    key=(prior['case'],prior['name']);assert available[key],key
    current=available[key].pop(0)
    mapping.append(dict(prior_id=prior['id'],current_id=current['id'],case=key[0],name=key[1],old_expected=prior['expected'],new_expected=current['expected'],basis=classify(prior,current)))
assert len(mapping)==4495 and len({r['current_id'] for r in mapping})==4495
put(OUT/'INHERITED_4495_DRAFT.json',dict(baseline_sha256=sha(baseline),mapping=mapping))
pending=[r for r in mapping if r['basis']=='UNCLASSIFIED']
if pending:
    put(OUT/'UNCLASSIFIED_EXPECTATIONS.json',pending)
    raise SystemExit(str(len(pending))+' differing expected values require explicit classification')
put(OUT/'INHERITED_4495.json',dict(baseline_sha256=sha(baseline),count=4495,mapping=mapping))
counts=defaultdict(int)
for row in checks:counts[row['case']]+=1
put(OUT/'ACCEPTANCE.json',dict(passed=True,at=datetime.now().astimezone().isoformat(),exceptions=[],checks=checks,counts=dict(counts),
    executions=executions,inherited_assertions=4495,inherited_mapping_sha256=sha(OUT/'INHERITED_4495.json'),parts={str(p.relative_to(TASK)):sha(p) for p in parts},
    production_sources={p.name:sha(p) for p in PKG.glob('cl286_*.py')},config_sha256=sha(PKG/'config.json'),
    function_scope_sha256=sha(OUT/'FOUR_FILE_FUNCTION_SCOPE.json'),assertion_source_diff_sha256=sha(OUT/'ASSERTION_SOURCE_DIFF.json')))
changed=[r for r in mapping if r['old_expected']!=r['new_expected']]

md=['# Revision 02 断言差异表','',f'原有 4,495 条全部一对一映射到本次结果，共 {len(changed)} 条期望字段不同；未映射旧断言为 0。','',
'## 断言表达式与夹具适配','',
'| 断言名 | 旧期望 | 新期望 | 依据 |','|---|---|---|---|',
'| revision03 / preflight no access_start（保留原名以逐一对应） | 容量失败时 access_start 不存在 | 预检启动即保存原始摘要，即使容量检查失败也存在 | 第 13 条；80 GB 门槛、计数与失败断言不动 |',
'| revision01 process / group identity permission | True，即当作进程在 | 明确报 PID 42 的属主未决 | 第 14 条 |',
'| revision01 process / group permission exception is contained | True，即当作进程在 | cannot read /proc ownership metadata: synthetic denied | 第 14 条 |',
'| revision01 four file scope / cl286_truth.py exact unchanged FileJournal.exchange | 函数原文摘要等于修订前 | 仅将获准的新异常名规范回旧名，再要求所有其余字节等于旧函数；本次完整函数旧/新摘要另列 | 第 16 条；范围断言许可 |',
'| function scope04 / truth new function inventory；revision01 four file scope 新函数列表 | 旧辅助函数名单 | 增加 pending_directory、preflight_log_guard、process_paths、process_metadata，逐项列明；其余函数字节比对 | 第 12–14 条 |',
'| torn_journal / native crash boundary 夹具路径（断言表达式未变） | 正式日志旁 .pending 路径 | 合成任务 access_log_pending / 规范日志路径哈希 / 原文件名 | 第 12 条；日志内容与逐切点恢复期望完全相同 |',
'| process_cases 身份夹具（断言期望不变） | identity(pid) | identity(pid, **unused) 接受 include_command=False | 第 14 条；允许筛选后再读取可选元数据 |',
'','数值分析、计数、15 次预算、每角色仅一次、容量边界与训练仍在运行时的 1800 秒规则，未改断言。逐表达式 AST 差异见 ASSERTION_SOURCE_DIFF.json。',
'','## 每条期望字段差异','', '| 原 ID → 新 ID | 断言名 | 旧期望 | 新期望 | 依据 |','|---|---|---|---|---|']
def cell(x):return json.dumps(x,ensure_ascii=False).replace('|','\\|').replace('\n','<br>')
for r in changed:md.append('| '+str(r['prior_id'])+' → '+str(r['current_id'])+' | '+r['case']+' / '+r['name']+' | '+cell(r['old_expected'])+' | '+cell(r['new_expected'])+' | '+r['basis']+' |')
(OUT/'ASSERTION_CHANGES.md').write_bytes(('\n'.join(md)+'\n').encode())
print(json.dumps(dict(passed=True,total=len(checks),inherited=4495,changed_expected_fields=len(changed)),ensure_ascii=False))
