# -*- coding: utf-8 -*-
from pathlib import Path
from datetime import datetime, timezone, timedelta
import hashlib,json,re

C=Path(__file__).resolve().parent;T=C.parent;W=T.parent
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def cell(v):return str(v).replace('|','\\|').replace('\n','<br>')
identity=read(C/'REHEARSAL_IDENTITY.json')
summary=read(C/'FINAL_SUMMARY.json')
final=read(C/'FINAL_REMOTE_CHECKS.json')
stop=read(C/'STOP_OWN_RUN_RESULT.json')
environment=read(C/'241_environment.stdout.json')
before=read(C/'INPUT_HASHES_BEFORE.json');after=read(C/'INPUT_HASHES_AFTER.json')
desktop=T/'amendment04_work/revision04_fixture/remaining_results.json'
assert read(desktop)['passed'] and len(read(desktop)['assertions'])==97
assert summary['completed_planned_runs']==0 and summary['remote_processes_remaining']==0
assert not stop['process_alive_after_wait'] and not stop['group_present_after_wait']
for name,digest in after.items():assert sha(W/name)==digest
observations=[(p,read(p)) for p in sorted((C/'remote_observations').glob('*.json'))]
run0='20261120T173319-1795167199074309000'
run1='20261120T173533-1795167333736308800'
initial=C/'remote_evidence'/run0
base=C/'remote_evidence'/run1
local=Path(identity['task_root'])/'preflight_runs'/run1
launch0=read(initial/'launch.json');launch1=read(base/'launch.json')
first_report=read(initial/'PREFLIGHT.json')
wall=stop['at']-launch1['started_epoch']
stop_time=datetime.fromtimestamp(stop['at'],timezone(timedelta(hours=8))).isoformat(timespec='seconds')
first_seconds=(datetime.fromisoformat(read(initial/'terminal.json')['ended'])-datetime.fromisoformat(launch0['started'])).total_seconds()
table=['### 装配失败的早先尝试（不计为完成的基线）','',
       'run ID：`'+run0+'`；PID `1396357`；generation 1。实际运行约 '+str(int(first_seconds))+' 秒，在 a 因缺少依据路径停止。原始 a.json SHA：`'+sha(initial/'a.json')+'`。','',
       '| 步骤 | 状态 | 专项耗时 | 证据 SHA-256 |','|---|---|---|---|']
for key in 'abcdefghij':
    r=first_report['checks'][key];p=initial/(key+'.json')
    table.append('| {} | {} | {} | {} |'.format(key,cell(r['status']),r.get('seconds','未产出；上述 18 秒为整次运行壁钟'),('`'+sha(p)+'`') if p.exists() else '无步骤文件'))
table += ['', '### 计划运行 1：修正装配后的基线', '',
    'run ID：`'+run1+'`；本地控制器 PID `19988`，远端 PID/session/process group 均为 `1452416`；generation 始终为 1。',
    '开始：`'+launch1['started']+'`；停止信号：`'+stop_time+'`。从进程开始到停止信号的壁钟约 **'+format(wall,'.1f')+' 秒**；未产生 a 的专项 seconds。',
    '运行保持在 a；发现 h 的隔离缺陷后按派发停下。先核对 UID、PID、start_ticks、boot_id、命令、owner token 和会话仅有本进程，再只向该 PID 发 SIGTERM。停止后 same_process/group_present/starter_present 均为 false。没有人为切断基线本地 SSH 来冒充运行 2。', '',
    '| 步骤 | 状态 | 专项耗时 | 证据 SHA-256 |','|---|---|---|---|']
for key in 'abcdefghij':
    table.append('| {} | {} | 未产出 | {} |'.format(key,
        '执行中由操作员停止（隔离缺陷，未完成）' if key=='a' else '未执行',
        '`'+sha(base/'heartbeat.json')+'`（最后心跳）' if key=='a' else '无步骤文件'))
table += ['', '基线控制器随后观测到远端已不在且没有完整报告，生成 CONTROLLER_STOP_REPORT.md；没有重新 launch。其 remote_final_status.json SHA：`'+sha(local/'remote_final_status.json')+'`。本地退出监测记录的 ExitCode 为 null，不把推断返回码当成实测退出码。',
          '两次远端尝试均没有到达 i，因此 receipt 数 0、ack 数 0；不能据此宣称“每个回执恰好一次”要求已验证。', '',
          '### 计划运行 2、3：未启动', '',
          '运行 2 的“a 至少 5 分钟后切断并 attach”和运行 3 的“h 切断、attach、合资格 continue”未执行：都依赖已失败的本地接续目录，且完整 a–j 都会进入未隔离的 h 输出路径，因而不是不受已发现缺陷影响的独立运行。没有更换 PID 或 run ID 把重算当成恢复。', '',
          '| 步骤 | 运行 2 | 运行 3 | 耗时 / 证据 |','|---|---|---|---|']
for key in 'abcdefghij':table.append('| '+key+' | 未启动 | 未启动 | 无；不记为通过 |')
table += ['', '唯一实际发出的 attach 是修复透明适配器后对早先 run `'+run0+'` 的尝试，本地在容量探针处失败，未到达其远端 reconcile。远端该 run 已自行因依据缺失结束。没有发出 continue：未建立一个既可合法接续又满足本地路径/输出隔离条件的运行，且原代码拒绝已 failed 的终态。']

counts=[v['process_count'] for _,v in observations]
unknown=sum(len(v['unreadable_basic_metadata']) for _,v in observations)
assert unknown==0
live=[];function_errors=[];gpu_samples=0;gpu_matches=[];io=[]
for p,v in observations:
    if 'gpu_compute_processes' in v:
        gpu_samples+=1
        for line in v['gpu_compute_processes']['stdout'].splitlines():
            pid=line.split(',')[0].strip()
            if pid in ('1396357','1452416'):gpu_matches.append((str(p),line))
    for name,r in v['runs'].items():
        owner=r.get('ownership',{})
        for fn in ('same_process','group_present','starter_present'):
            if isinstance(owner.get(fn),dict):function_errors.append((str(p),name,fn,owner[fn]))
        if name==run1 and owner.get('actual_identity'):
            live.append(owner)
            if owner.get('io_counters'):
                io.append({line.split(':')[0]:int(line.split(':')[1]) for line in owner['io_counters'].splitlines()})
assert live and all(x.get('nice')==19 and x.get('io_priority')=='idle' for x in live)
assert not function_errors and not gpu_matches
ownership='共保存 **{} 次**真实 /proc 快照，每次进程数 {}–{}，基本 stat/UID 不可读记录 {}。实际执行原版 same_process、group_present、starter_present，没有出现权限异常或其他用户进程导致的错误结论；存活阶段为 true，结束后为 false。environ/cmdline 只按原函数的归属范围读取，不能外推为所有用户的所有 /proc 文件都可读。\n\n'.format(len(observations),min(counts),max(counts),unknown)
ownership+='| run | PID / session | start_ticks | owner token | generation |\n|---|---|---|---|---|\n'
for launch in (launch0,launch1):
    ownership+='| `{}` | `{}` / `{}` | `{}` | `{}` | {} |\n'.format(launch['run_id'],launch['pid'],launch['session'],launch['start_ticks'],launch['owner_token'],launch['generation'])
ownership+='\n所有字段来自实际 launch 与 /proc，比对原始快照见索引；未用假 /proc。'
gpu='所有 {} 次存活基线采样均为 nice 19 / idle；{} 次 GPU compute PID 采样未见两个演练 PID。没有进入 h 或产生角色子进程，没有申请 GPU、选择或抢占 CL308 的卡，也没有改任何其他用户进程或 nvidia-cuda-mps-server。CL308 的具体 PID 未由命令行可靠识别，不据此宣称空闲 GPU 归属；本次无需执行 GPU 步骤。'.format(len(live),gpu_samples)
if io:
    gpu+=' 最后存活采样 rchar={} 字节、read_bytes={} 字节；它们是进程 I/O 计数，不是已通过的数据校验条数。'.format(io[-1]['rchar'],io[-1]['read_bytes'])

artifacts=[C/name for name in ('INPUT_HASHES_BEFORE.json','INPUT_HASHES_AFTER.json','FORMAL_LOG_BEFORE.json','FORMAL_LOG_AFTER.json',
    'REAL_PENDING_AFTER.json','ADDED_OPERATOR_RULES.md','RELEASE_PROCEDURE.diff','REVISION04_INSTALL.diff',
    '241_nvidia_smi_first.json','241_nvidia_smi_first.stdout.txt','241_environment.stdout.json',
    'REHEARSAL_IDENTITY.json','FIXTURE_LOG_REPAIR.json','FIXTURE_REPAIRS.json','PrioritySsh.cs',
    'OBSERVED_LOCAL_DEFECT.json','WINDOWS_ATTACH_PATH_LIMIT.json','WINDOWS_LONG_PATH_POLICY.json',
    'OBSERVED_ISOLATION_DEFECT.json','STOP_OWN_RUN_COMMAND.json','STOP_OWN_RUN_RESULT.json',
    'FINAL_REMOTE_CHECKS.json','FINAL_SUMMARY.json')]
artifacts += [desktop,T/'amendment04/tests/revision04_install.py',T/'amendment04/tests/revision03_runtime_root.py',
    C/'controller_jobs/baseline_attach_fixture_repair/stderr.txt',C/'controller_jobs/baseline_ready/process.json',
    C/'controller_jobs/baseline_ready/exit.json',local/'CONTROLLER_STOP_REPORT.md',local/'remote_final_status.json',
    local/'access_start.json',local/'access_end.json',initial/'PREFLIGHT.json',initial/'a.json',base/'launch.json',base/'heartbeat.json']
artifacts += [p for p,_ in observations]
log_before=read(C/'FORMAL_LOG_BEFORE.json')['Hash'].lower();log_after=read(C/'FORMAL_LOG_AFTER.json')['Hash'].lower()
assert log_before==log_after=='f9d58ca5f0eae82cfa54e1af724bd5f1405a99e9d1f8954c50973dad096cc4c3'
assert read(local/'access_start.json')['sha256']==read(local/'access_end.json')['sha256']
assert read(C/'REAL_PENDING_AFTER.json')['members']==0
values=dict(
    CONCLUSION='**桌面收尾通过 97/97；服务器计划 3 轮，完整完成 0 轮。实际启动 2 个远端尝试：1 个装配失败，1 个在 a 由操作员按缺陷规则停下。发现 2 项阻塞：Windows 深目录接续失败，以及合成 h 的接续载荷仍指向正式 DATA。候选未获通过，全部自建远端运行已停下，证据保留。**',
    TIME=datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds'),
    DESKTOP_RESULTS=str(desktop),DESKTOP_SHA=sha(desktop),RULES=(C/'ADDED_OPERATOR_RULES.md').read_text(encoding='utf-8').rstrip(),
    PROCEDURE_SHA=sha(T/'RELEASE_PROCEDURE_AMENDMENT_04.md'),DIFF_PATH=str(C/'RELEASE_PROCEDURE.diff'),DIFF_SHA=sha(C/'RELEASE_PROCEDURE.diff'),DIFF=(C/'RELEASE_PROCEDURE.diff').read_text(encoding='utf-8').rstrip(),
    LOCAL_ROOT=identity['task_root'],LOCAL_LOG=identity['derived_log'],LOCAL_PENDING=identity['derived_pending'],FREEZE_SHA=identity['freeze_sha256'],BINDINGS_SHA=identity['bindings_sha256'],
    ENVIRONMENT='服务器实测 Python '+environment['python'].split('|')[0].strip()+'，numpy '+environment['packages']['numpy']+'、scipy '+environment['packages']['scipy']+'、h5py '+environment['packages']['h5py']+'、torch '+environment['packages']['torch']+'；'+str(len(environment['dependencies']))+' 份绑定依赖摘要全部匹配。生产 truth_run_01 路径原先不存在，它是输出位置，不作为缺失数据输入处理。',
    RUNS='\n'.join(table),OWNERSHIP=ownership,GPU=gpu,PATH_DEFECT=str(C/'WINDOWS_ATTACH_PATH_LIMIT.json'),PATH_DEFECT_SHA=sha(C/'WINDOWS_ATTACH_PATH_LIMIT.json'),
    OTHER_DEFECTS='第二项是**合成 h 的接续载荷没有隔离**，证据是未改源码和实际配置的确定路径映射，未执行一次外部写入来重现：cl286_preflight.py:517 只设置 roles.output_data；:596 调用 run_role；cl286_truth.py:679 的 finally 仍调用 persist_role_result；:88–97 固定选择 cfg.paths.data。实际目标为 `/home/thsxw/cl131/cl286_noise_controls_data/continuation/<token>/<role>.result.json`，在 `/home/thsxw/cl131/cl286_rehearsal241_01/` 之外，即使 result=None 也会写入。a 的真实读取与元数据证据已保留；发现后在进入 h 前核验归属并停止。\n\n最小后续建议：为 synthetic role persistence 显式传入并校验当前隔离 preflight attempt 下的载荷根，实际生产运行继续使用原 DATA 默认值，预测输入路径保持只读；另补真实服务器的输出范围检查。未实施。97 条桌面补测没有运行远端 h，不能覆盖这个落点。详见 `'+str(C/'OBSERVED_ISOLATION_DEFECT.json')+'`。',
    LOG_BEFORE=log_before,LOG_AFTER=log_after,PENDING_END='存在且为空',PENDING_RESULT='通过',
    SENTINEL='装配失败尝试：0；被 SIGTERM 停止的基线：无最终计数',SENTINEL_RESULT='完整实测未建立',
    BOUNDARIES='两个尝试均停留在 a，服务器最终检查确认 h_attempts 不存在、role actual marker 为 0、receipt/ack 均为 0。根据已执行路径，未进入真实 H5 打开或合成角色；本机辅助命令对 H5 仅查询存在性，未打开内容。首个失败尝试 PREFLIGHT.json 的 truth_sentinel_calls=0；基线被停止后没有最终 PREFLIGHT.json，不能伪造它的 sentinel=0 计数。正式日志不变和 pending 为空均有前后实测。服务器共保留 '+str(len(final['inventory']))+' 个文件的摘要库存，没有删除。未使用 skill、子代理或多代理。',
    UNESTABLISHED='没有 a–j 完整通过的服务器基线；没有按要求在 a≥5分钟或 h 切断后完成 attach；没有合资格 continue 的实际成功记录；没有到达 i 的回执及应答恰好一次覆盖；没有 h 的耗时/内存/输出量或基线最终 sentinel 计数。长路径错误和隔离缺陷均未修复。两项都会影响后续计划运行，不以重新启动、改生产代码、修改系统策略或改写终态继续。最终证据收集器曾在本地校验阶段漏导入 hashlib，已修正并对已保存的远端结果完成校验，没有重跑预检。',
    INPUTS='\n'.join('| `{}` | `{}` | `{}` |'.format(k,before[k],after[k]) for k in before),
    ARTIFACTS='\n'.join('| `{}` | `{}` |'.format(p,sha(p)) for p in artifacts))
template=(C/'REPORT_TEMPLATE.md').read_text(encoding='utf-8')
assert set(re.findall(r'%%([A-Z_]+)%%',template))==set(values)
report=re.sub(r'%%([A-Z_]+)%%',lambda m:values[m.group(1)],template)
assert not re.search(r'%%[A-Z_]+%%',report) and '\ufffd' not in report
path=T/'REPORT_CL286_AMENDMENT_04_REVISION_05.md';path.write_bytes(report.encode('utf-8'))
record=dict(report=str(path),sha256=sha(path),desktop_passed=97,planned_server_completed=0,planned_server_total=3,blockers=2,status='stopped_as_dispatched')
(C/'REPORT_SHA256.json').write_bytes((json.dumps(record,indent=2)+'\n').encode())
print(json.dumps(record))
