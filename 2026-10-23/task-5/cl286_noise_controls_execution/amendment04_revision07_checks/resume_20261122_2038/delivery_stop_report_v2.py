"""Report the preserved first failure; scan this chat's tool calls. Never retry the check."""
from pathlib import Path
from datetime import datetime,timezone,timedelta
import hashlib,json,re
C=Path(__file__).resolve().parent;P=C.parent;T=P.parent;R=C/'records'
SESSION=Path(r'C:\Users\12254\.codex\sessions\2026\11\19\rollout-2026-11-19T18-51-17-01a1f36e-a5a2-7350-bebc-94cd46eba177.jsonl')
PREVIOUS='18cdc491b548ec655154bb78adbacf20df7ae63d339db6662f5b908118cfe957'
tz=timezone(timedelta(hours=8))
def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def saved(name,value):
    with (R/name).open('x',encoding='utf-8') as f:json.dump(value,f,ensure_ascii=False,indent=2)
# Capture a fixed complete-line prefix; include the tool call invoking this script.
raw=SESSION.read_bytes();end=raw.rfind(b'\n')+1;prefix=raw[:end]
entries=[json.loads(line) for line in prefix.splitlines()]
boundaries=[i for i,e in enumerate(entries) if e.get('type')=='response_item' and e.get('payload',{}).get('type')=='message' and e['payload'].get('role')=='assistant' and e['payload'].get('channel')=='final' and PREVIOUS in json.dumps(e['payload'])]
if not boundaries:raise ValueError('Previous final delivery boundary not found; do not claim complete tool-call scan')
boundary=boundaries[-1];calls=[]
for e in entries[boundary+1:]:
    p=e.get('payload',{})
    if e.get('type')=='response_item' and p.get('type') in ('custom_tool_call','function_call'):
        calls.append(dict(ordinal=e.get('ordinal'),timestamp=e.get('timestamp'),call_id=p.get('call_id'),name=p.get('name'),arguments=p.get('input',p.get('arguments'))))
patterns={'rm/rmdir/Remove-Item':r'(?i)(?<![\w])(?:rm|rmdir|Remove-Item)(?![\w])',
          'mv/Move-Item':r'(?i)(?<![\w])(?:mv|Move-Item)(?![\w])',
          'kill/Stop-Process':r'(?i)(?<![\w])(?:kill|pkill|killall|Stop-Process|taskkill)(?![\w])',
          'potential overwrite syntax':r'(?i)\b(?:Set-Content|Out-File|Copy-Item)\b|\.write_(?:text|bytes)\s*\(|\.open\s*\([\x27\x22](?:w|wb)[\x27\x22]|\*\*\* (?:Update|Delete) File:',
          'new check/script writes':r'\*\*\* Add File:.*\.(?:py|ps1)'}
matches=[]
for call in calls:
    source=str(call['arguments']);hit=[name for name,pattern in patterns.items() if re.search(pattern,source)]
    if hit:matches.append(dict(categories=hit,call=call))
scan=dict(session=str(SESSION),prefix_bytes=end,prefix_sha256=hashlib.sha256(prefix).hexdigest(),
          boundary_ordinal=entries[boundary].get('ordinal'),boundary_timestamp=entries[boundary].get('timestamp'),
          previous_delivery_sha256=PREVIOUS,last_scanned_ordinal=entries[-1].get('ordinal'),last_scanned_timestamp=entries[-1].get('timestamp'),
          tool_call_count=len(calls),matched_call_count=len(matches),patterns=patterns,matches=matches,
          scope='All response_item custom_tool_call/function_call inputs after previous final delivery through fixed session-log prefix, including this report-generator invocation. Nested tools are inside their enclosing exec input. Tool outputs, hidden reasoning and user text are excluded.',
          limitation='Lexical hits preserve raw input; quoted/planned script text is not evidence that its branches ran. The self-containing scanner creation naturally matches its own pattern strings. After scanning, this script only creates new local report/record files using exclusive mode; no later tool call is planned before final delivery.')
saved('TOOL_CALL_SCAN.json',scan)
with (R/'TOOL_CALLS_RAW.jsonl').open('x',encoding='utf-8') as f:
    for item in calls:f.write(json.dumps(item,ensure_ascii=False)+'\n')
rows=[json.loads(line) for line in (R/'precheck.stdout.txt').read_text(encoding='utf-8').splitlines() if line.strip()]
before=json.loads((R/'precheck.before.json').read_bytes());after=json.loads((R/'precheck.after.json').read_bytes())
fail=[row for row in rows if not row['match']]
facts=json.loads((P/'STATUS_READONLY_FACTS_20261122.json').read_bytes())
script_digest=sha(__file__)
at=datetime.now(tz).isoformat();precheck_at=datetime.fromtimestamp(before['at'],tz).isoformat()
lines=[
'CL286 修订 07 / CL507 恢复执行：停止报告。**尚未接续，验收未完成。**',
'',
f'报告时间 {at}（Asia/Taipei）。在 {precheck_at} 的首次本机核对中，正式访问日志 SHA 与保留的保护基准不一致；脚本退出码为 '+str(after['rc'])+'。停止点在本机进程清单、第一条 nvidia-smi、任何 SSH/SCP、attach 和应答之前。没有尝试重新核对或改变比较方法。',
'',
'正式日志路径：`'+str(T.parent/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md')+'`。仅计算 SHA，没有读取或输出其文本内容。',
'',
'| 不一致项 | 实际值 | 期望值及来源 |',
'| --- | --- | --- |',
]
for item in fail:lines.append('| '+item['name']+' | `'+str(item['actual'])+'` | `'+str(item['expected'])+'`，由 `amendment04_revision07_checks/PROTECTION_BEFORE.json` 的 formal_log_sha256 字段读取 |')
lines += ['',
'原始输出已经保存在新目录 `'+str(R)+'` 的 `precheck.stdout.txt`、`precheck.stderr.txt`、`precheck.before.json`、`precheck.after.json`。没有改正式日志、基准、既有候选包、旧核对脚本或已交付文件。变化的来源和授权情况**未确定**；本次没有读取正式日志正文去猜测原因。',
'',
'停止依据：`D:\\Codex\\2026-10-23\\task-5\\cl507_cl286_rev07_resume\\PROMPT_CL286_REV07_RESUME.md` 第 6 节核对纪律第 1 条：任何比较不一致必须保存首次原始输出、停下报告，不得改脚本、阈值或输入去迁就；第 8 条要求先说明拒绝原因，不能绕过。这里是保护核对本身失败，不是 SSH/VPN 的可重试连接故障，也不是自动权限审查拒绝。',
'',
'**请审查方核实正式日志摘要变化的来源及其与预演隔离要求的关系，并裁定如何处理这一不一致、何时允许继续接续。** 本报告不请求用新 SHA 直接替换旧基准，也不把恢复执行的一般授权解释为可忽略保护失败。',
'',
f'实际执行了 {len(rows)} 次比较，{sum(r["match"] for r in rows)} 次相同、{len(fail)} 次不一致。范围为派发 SHA、r242 freeze/bindings/manifest SHA、manifest 中 14 个具体成员、adapter SHA、配置 SHA（该配置也列于 manifest，属重复覆盖）和正式日志 SHA。具体名单如下：',
'',
'| 比较项 | 结果 |','| --- | --- |']
for item in rows:lines.append('| '+item['name']+' | '+('相同' if item['match'] else '不一致，停止')+' |')
lines += ['',
'未执行：real pending 空检查、本次本机控制端清单、远端 GPU/包/进程/回执检查、截止时间的现场比对、attach、登记/应答、i/j 收尾、完整系统调用审计、结束后的保护/范围核查及完整验收报告。不能将之前的成功结果写成本次已核实。',
'',
'唯一最终候选 run 仍按既有记录为 `'+facts['run_id']+'`。上次只读采集（2026-11-22 20:31–20:32）证明 a–h 通过、原进程等待应答；这是历史证据，本轮没有连接服务器，不能据此断言此刻状态。此前回执的截止时间由脚本读取 `STATUS_READONLY_FACTS_20261122.json` 的 receipt_expires，值为 **'+facts['receipt_expires']+'**。本次没有刷新或更改截止时间。CL507 关于真实 ack_timeout 后重做的条件尚未现场核实，也不能绕过当前保护不一致自动触发重做。',
'',
'控制端意外消失：沿用已交付证据，2026-11-21 23:13:44 是最后成功轮询；2026-11-22 20:31–20:32 未发现原 PID 38640 或其他相关控制端，stdout/stderr 为空、无 exit.json。原因未确定。这是修订 07 规定的 22:38:54 人工切断之后的第二次控制端丢失，不能混为同一次。',
'',
'CL507 新要求的真实模式等待点逐行分析及控制端丢失告警方案，尚未完成；本轮遵守核对失败后的停止要求，不继续最终验收工作。报告提交后停止，等待裁定，不冻结、不部署、不进行真实访问。',
'',
'核对脚本与运行前后 SHA：',
'',
'| 脚本 | 运行前 SHA-256 | 运行后相同 |','| --- | --- | --- |']
for name,digest in before['scripts'].items():lines.append('| '+Path(name).name+' | `'+digest+'` | '+str(after['scripts'].get(name)==digest)+' |')
lines += ['',
'四个脚本中仅 run_recorded.py 和 precheck.py 执行到停止点；controller_inventory.ps1、remote_precheck.py 只落盘，未运行或上传。脚本先定后跑；首次失败后未修改。生成本停止报告和扫描的保存脚本为 `delivery_stop_report_v2.py`，SHA-256 `'+script_digest+'`；其前后摘要由独立的 run_recorded.py 写到 records/stop_report.before.json 和 stop_report.after.json，后者在本报告生成后落盘。',
'',
'破坏性命令扫描：扫描当前会话从上一份交付（SHA '+PREVIOUS+'）之后的全部工具调用输入，范围及原始调用见 `records/TOOL_CALL_SCAN.json` 与 `records/TOOL_CALLS_RAW.jsonl`。共 '+str(len(calls))+' 个工具调用，词面命中 '+str(len(matches))+' 个调用；下面原样附上全部命中，含新核对脚本的创建及扫描脚本自身模式词的命中。模式词命中不代表命令实际执行。',
'',
'实际执行记录中，rm/rmdir、mv、kill/Stop-Process、既有文件覆盖及已交付文件修改均为 0 处。新增文件仅本目录计划/脚本/records 及本停止报告；记录使用 x/xb 排他创建模式。计划中 SCP、远端建目录及远端脚本没有执行到；未对任何任务进程发信号。上述说明须与下方原始调用及 precheck 首次退出证据一起审阅。',
'',
'扫描范围说明：'+scan['scope'],
'日志前缀 SHA-256：`'+scan['prefix_sha256']+'`；字节数 '+str(end)+'；边界 ordinal '+str(scan['boundary_ordinal'])+'，末尾 ordinal '+str(scan['last_scanned_ordinal'])+'。生成报告后的收尾仅由本次已扫描调用写入新的报告和记录文件；没有后续工具调用。',
'',
'```json',json.dumps(matches,ensure_ascii=False,indent=2),'```','',
'本报告是首次保护不一致的停止交付，不能作为最终候选 1/1 通过证明。后续如获准继续，须另存新版报告，本文件不原地改。','']
report=T/'REPORT_CL286_AMENDMENT_04_REVISION_07.md'
with report.open('x',encoding='utf-8',newline='\n') as f:f.write('\n'.join(lines))
manifest={p.name:sha(p) for p in sorted(R.iterdir()) if p.is_file() and not p.name.startswith('stop_report.')}
saved('STOP_REPORT_EVIDENCE_SHA256.json',dict(files=manifest,report=str(report),report_sha256=sha(report)))
print(json.dumps(dict(report=str(report),sha256=sha(report),comparisons=len(rows),mismatches=fail,tool_call_count=len(calls),matched_tool_calls=len(matches)),ensure_ascii=False))
