"""Save a stop notice from existing failure records only; do not retry failed checks/scans."""
from pathlib import Path
from datetime import datetime,timezone,timedelta
import hashlib,json
C=Path(__file__).resolve().parent;P=C.parent;T=P.parent;R=C/'records'
def load(p):return json.loads(Path(p).read_bytes())
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
rows=[json.loads(line) for line in (R/'precheck.stdout.txt').read_text(encoding='utf-8').splitlines() if line.strip()]
failed=[r for r in rows if not r['match']]
before=load(R/'precheck.before.json');after=load(R/'precheck.after.json')
facts=load(P/'STATUS_READONLY_FACTS_20261122.json')
prep_before=load(R/'prepare_stop_report.before.json');prep_after=load(R/'prepare_stop_report.after.json')
new_scripts=sorted(set(prep_after['scripts'])-set(prep_before['scripts']))
changed=[p for p,h in prep_before['scripts'].items() if prep_after['scripts'].get(p)!=h]
tz=timezone(timedelta(hours=8))
lines=['CL286 修订 07 / CL507：停止报告。**未接续，未完成最终验收。**','',
'首次核对时间：'+datetime.fromtimestamp(before['at'],tz).isoformat()+'。正式访问日志 SHA 与原保护基准不一致，precheck.py 已返回 '+str(after['rc'])+'。停止点在本机进程清单、任何 SSH/SCP、nvidia-smi、attach 和回执应答之前。本次没有连接服务器、没有改变任务进程或重跑已通过步骤。','',
'| 不一致项 | 实际 SHA-256 | 原期望 SHA-256 |','| --- | --- | --- |']
for r in failed:lines.append('| '+r['name']+' | `'+r['actual']+'` | `'+r['expected']+'` |')
lines += ['',
'正式日志：`'+str(T.parent/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md')+'`。仅计算摘要，未输出正文。期望值由脚本读取 `amendment04_revision07_checks/PROTECTION_BEFORE.json` 的 formal_log_sha256 字段。变化的来源与授权情况未确定，没有修改日志、参照值或核对脚本。','',
'停止依据：`D:/Codex/2026-10-23/task-5/cl507_cl286_rev07_resume/PROMPT_CL286_REV07_RESUME.md` 第 6 节核对纪律第 1 条“报不一致就停”、第 8 条“不绕过拒绝”。这里是保护比较失败，不是可重试的 SSH/VPN 故障，也不是自动权限审批拒绝。','',
'**请审查方裁定：正式日志为何改变、是否符合预演隔离要求，以及如何处理本次保护不一致后才能接续。** 本报告没有要求直接把实际 SHA 替换为新基准。','',
'实际比较 '+str(len(rows))+' 项，'+str(sum(r['match'] for r in rows))+' 项相同、'+str(len(failed))+' 项不同；名单如下。配置既在 manifest 中，又单独与身份文件比较，属于重复覆盖。','',
'| 项目 | 结果 |','| --- | --- | --- |']
for r in rows:lines.append('| '+r['name']+' | '+('相同' if r['match'] else '不一致，停止')+' |')
lines += ['',
'未比/未做：real pending 空检查、本机控制端清单、远端身份与包、回执次数与实际截止时间、attach、唯一应答、i/j 收尾、全量系统调用审计、结束后的保护/函数范围核对。不得把旧证据当作本轮现场结果。','',
'首次原始输出均保存在 `'+str(R)+'`：','',
'| 文件 | SHA-256 |','| --- | --- | --- |']
for name in ('precheck.stdout.txt','precheck.stderr.txt','precheck.before.json','precheck.after.json'):
    lines.append('| '+name+' | `'+sha(R/name)+'` |')
lines += ['', '核对脚本已先落盘。运行前后摘要：','',
'| 脚本 | 运行前 SHA-256 | 运行后相同 |','| --- | --- | --- |']
for path,h in before['scripts'].items():lines.append('| '+Path(path).name+' | `'+h+'` | '+str(after['scripts'].get(path)==h)+' |')
lines += ['',
'只执行了 run_recorded.py 和 precheck.py；controller_inventory.ps1、remote_precheck.py 只保存，未执行/上传。读取派发入口的 Get-FileHash 发生于读到本次核对纪律之前；此后的正式核对使用保存脚本。','',
'报告准备中另外两处异常也原样保留，没有重跑失败比较：','',
'1. prepare_stop_report_v2.py 排他创建新版本的报告生成脚本，脚本 rc=0；run_recorded.py 的整套脚本路径/摘要映射因增加文件而比较不同，报告 scripts_unchanged=false 并非零退出。既存脚本摘要改变 '+str(len(changed))+' 项，新增 '+str(len(new_scripts))+' 项：'+', '.join('`'+Path(p).name+'`' for p in new_scripts)+'。保留 prepare_stop_report.before.json / after.json / stdout.txt / stderr.txt；没有修改 runner 或重试这项守卫。','',
'2. 保存的 stop_delivery.py 尝试从本会话日志中定位上一份交付，再扫描全部工具调用，但找不到它所要求的最终消息边界，报 `Previous final delivery not found in this session; scan incomplete`。其 rc=1、脚本前后摘要相同；原始输出在 stop_delivery.stderr.txt / stdout.txt / before.json / after.json。没有修改匹配条件、缩小范围、换来源重扫。消息边界未匹配的进一步原因未确定。','',
'因此，本次要求的“自上次交付起全部工具调用”的破坏性命令扫描**未完成**，不能声称扫描为“0 处”。目标范围是会话 `01a1f36e-a5a2-7350-bebc-94cd46eba177`，自上一份报告交付 SHA `18cdc491b548ec655154bb78adbacf20df7ae63d339db6662f5b908118cfe957` 之后；日志来源为 `C:/Users/12254/.codex/sessions/2026/11/19/rollout-2026-11-19T18-51-17-01a1f36e-a5a2-7350-bebc-94cd46eba177.jsonl`。扫描停止于边界定位，尚无完整候选命令清单。该交付缺项一并请审查方裁定；不以另一比较方法让它通过。','',
'本停止通知只引用已经保存的失败记录，不执行接续核对或扫描的重试。delivery_stop_report.py 和 delivery_stop_report_v2.py 未运行；stop_delivery.py 在扫描定位处退出，未生成报告。此处首次创建的报告文件不覆盖旧交付。','',
'按上次 2026-11-22 20:31–20:32 的只读证据，原 run `'+facts['run_id']+'` 的 a–h 通过，等待 001_PREFLIGHT 应答；本轮未连服务器，不能确认现在的状态。receipt_expires 由本脚本从 STATUS_READONLY_FACTS_20261122.json 读取为 **'+facts['receipt_expires']+'**。本轮没有刷新/更改它。CL507 关于实际 ack_timeout 后重做的条件尚未核实，也不能用它绕过保护摘要不一致。','',
'控制端第二次意外消失的已有证据：2026-11-21 23:13:44 是最后成功轮询；2026-11-22 20:31–20:32 未见 PID 38640 或其他该 run 控制端，stdout/stderr 为空、无 exit.json；原因未确定。它与修订 07 规定的 22:38:54 人工切断是两件事。本轮没有新增原因证据。','',
'CL507 要求的真实模式等待点逐行分析、控制端丢失发现方案、完整回执/保护/系统调用审计及最终差异报告均未完成，因为保护比较失败后必须停止。当前不能标记最终候选 1/1 通过。后续若获准恢复，须另存新版本报告，不原地改本报告。','',
'本通知生成脚本 write_stop_notice.py SHA-256：`'+sha(__file__)+'`。执行摘要和原始输出由 runner 保存为 records/stop_notice.before.json、stop_notice.after.json、stop_notice.stdout.txt、stop_notice.stderr.txt。','',
'报告提交后停止，等待审查方裁定；不冻结、不部署、不进行真实访问。','']
report=T/'REPORT_CL286_AMENDMENT_04_REVISION_07.md'
with report.open('x',encoding='utf-8',newline='\n') as f:f.write('\n'.join(lines))
print(json.dumps(dict(report=str(report),sha256=sha(report),status='stopped on formal log SHA mismatch; tool-call scan incomplete'),ensure_ascii=True))
