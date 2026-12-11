"""Final stop-only delivery. Does not rerun any failed check or access the formal log.
Earlier delivery_stop_report.py/v2 were never executed. This new writer also reports
the preparation runner's set-of-script-files mismatch. All original scripts remain.
"""
from pathlib import Path
from datetime import datetime,timezone,timedelta
import hashlib,json,re
C=Path(__file__).resolve().parent;P=C.parent;T=P.parent;R=C/'records'
session=Path(r'C:\Users\12254\.codex\sessions\2026\11\19\rollout-2026-11-19T18-51-17-01a1f36e-a5a2-7350-bebc-94cd46eba177.jsonl')
previous='18cdc491b548ec655154bb78adbacf20df7ae63d339db6662f5b908118cfe957'
def load(path):return json.loads(Path(path).read_bytes())
def digest(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def create(name,obj):
    with (R/name).open('x',encoding='utf-8') as f:json.dump(obj,f,ensure_ascii=False,indent=2)
raw=session.read_bytes();end=raw.rfind(b'\n')+1;prefix=raw[:end]
entries=[json.loads(line) for line in prefix.splitlines()]
boundaries=[i for i,e in enumerate(entries) if e.get('type')=='response_item' and e.get('payload',{}).get('type')=='message' and e['payload'].get('role')=='assistant' and e['payload'].get('channel')=='final' and previous in json.dumps(e['payload'])]
if not boundaries:raise ValueError('Previous final delivery not found in this session; scan incomplete')
boundary=boundaries[-1];calls=[]
for e in entries[boundary+1:]:
    p=e.get('payload',{})
    if e.get('type')=='response_item' and p.get('type') in ('custom_tool_call','function_call'):
        calls.append(dict(ordinal=e.get('ordinal'),timestamp=e.get('timestamp'),call_id=p.get('call_id'),name=p.get('name'),arguments=p.get('input',p.get('arguments'))))
patterns={
 'rm/rmdir/Remove-Item':r'(?i)(?<![\w])(?:rm|rmdir|Remove-Item)(?![\w])',
 'mv/Move-Item':r'(?i)(?<![\w])(?:mv|Move-Item)(?![\w])',
 'kill/Stop-Process':r'(?i)(?<![\w])(?:kill|pkill|killall|Stop-Process|taskkill)(?![\w])',
 'potential overwrite':r'(?i)\b(?:Set-Content|Out-File|Copy-Item)\b|\.write_(?:text|bytes)\s*\(|\.open\s*\([\x27\x22](?:w|wb)[\x27\x22]|\*\*\* (?:Update|Delete) File:',
 'new check/script write':r'\*\*\* Add File:.*\.(?:py|ps1)'}
matches=[]
for call in calls:
    names=[name for name,pattern in patterns.items() if re.search(pattern,str(call['arguments']))]
    if names:matches.append(dict(categories=names,raw_call=call))
scan=dict(source=str(session),prefix_bytes=end,prefix_sha256=hashlib.sha256(prefix).hexdigest(),
 previous_delivery_sha256=previous,boundary_ordinal=entries[boundary].get('ordinal'),
 last_ordinal=entries[-1].get('ordinal'),last_timestamp=entries[-1].get('timestamp'),
 tool_call_count=len(calls),matched_call_count=len(matches),patterns=patterns,matches=matches,
 scope='All response_item custom_tool_call/function_call inputs after the previous final delivery through this fixed log prefix. Nested calls are included in exec input. This invocation is included. Outputs and reasoning are excluded.',
 caveat='Lexical hits include quoted proposed code and scanner pattern definitions; they do not prove execution. After scanning, this invocation exclusively creates local report/records; no later tool call is planned.')
create('FINAL_TOOL_CALL_SCAN.json',scan)
with (R/'FINAL_TOOL_CALLS_RAW.jsonl').open('x',encoding='utf-8') as f:
    for call in calls:f.write(json.dumps(call,ensure_ascii=False)+'\n')
rows=[json.loads(s) for s in (R/'precheck.stdout.txt').read_text(encoding='utf-8').splitlines() if s.strip()]
before=load(R/'precheck.before.json');after=load(R/'precheck.after.json')
pb=load(R/'prepare_stop_report.before.json');pa=load(R/'prepare_stop_report.after.json')
added={k:v for k,v in pa['scripts'].items() if k not in pb['scripts']}
changed={k:dict(before=v,after=pa['scripts'].get(k)) for k,v in pb['scripts'].items() if pa['scripts'].get(k)!=v}
failures=[r for r in rows if not r['match']]
facts=load(P/'STATUS_READONLY_FACTS_20261122.json');tz=timezone(timedelta(hours=8))
lines=[
'CL286 修订 07 / CL507：停止报告。**恢复执行尚未完成，最终验收未通过。**','',
'在 '+datetime.fromtimestamp(before['at'],tz).isoformat()+' 的首次核对中，正式访问日志 SHA 与原保护基准不一致；precheck.py 退出码 '+str(after['rc'])+'，已停在任何 SSH、nvidia-smi、attach、应答之前。没有重新核对、调整基准或修改比较方法。','',
'日志路径：`'+str(T.parent/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md')+'`。只计算摘要，未读取/输出日志正文。','',
'| 不一致项 | 实际 SHA-256 | 期望 SHA-256 |','| --- | --- | --- |']
for r in failures:lines.append('| '+r['name']+' | `'+r['actual']+'` | `'+r['expected']+'` |')
lines += ['',
'期望摘要由脚本从 `amendment04_revision07_checks/PROTECTION_BEFORE.json` 的 formal_log_sha256 字段读取，不是临时更换的参照。变化来源及授权情况**未确定**。本轮没有编辑正式日志、候选包、旧核对脚本或已交付文件，没有启动或终止任务进程。','',
'停止依据：[CL507 派发](../cl507_cl286_rev07_resume/PROMPT_CL286_REV07_RESUME.md) 第 6 节核对纪律第 1 条“报不一致就停”、第 8 条“不绕过拒绝”。这是保护摘要比较失败，不是 SSH/VPN 可重试故障，也不是自动权限审批拒绝。','',
'**请审查方核实正式日志变化的来源及其与预演隔离要求的关系，裁定这一不一致如何处理、何时可继续接续。** 不请求直接采用新 SHA 替换旧基准。','',
'本次完成 '+str(len(rows))+' 次比较：'+str(sum(r['match'] for r in rows))+' 次相同、'+str(len(failures))+' 次不一致。14 个 manifest 成员分别列出；配置同时按 identity 单独比较，属于重复覆盖。具体范围：','',
'| 比较项 | 结果 |','| --- | --- | --- |']
for r in rows:lines.append('| '+r['name']+' | '+('相同' if r['match'] else '不一致，停止')+' |')
lines += ['',
'未执行：real pending 空检查、本机控制端清单、本次远端 GPU/包/进程/回执与截止时间现场核对、attach、登记及应答、i/j 收尾、完整系统调用审计、结束后的保护/函数范围核查。不得将此前结果写成本次已核实。','',
'原始输出目录：`'+str(R)+'`。首次核对文件为 precheck.stdout.txt、precheck.stderr.txt、precheck.before.json、precheck.after.json，均原样保留。','',
'| 原始记录 | SHA-256 |','| --- | --- | --- |']
for n in ('precheck.stdout.txt','precheck.stderr.txt','precheck.before.json','precheck.after.json'):lines.append('| '+n+' | `'+digest(R/n)+'` |')
lines += ['',
'| 核对脚本 | 运行前 SHA-256 | 运行后相同 |','| --- | --- | --- |']
for n,h in before['scripts'].items():lines.append('| '+Path(n).name+' | `'+h+'` | '+str(after['scripts'].get(n)==h)+' |')
lines += ['',
'其中只运行了 run_recorded.py 和 precheck.py；controller_inventory.ps1、remote_precheck.py 仅落盘，未执行或上传。入口读取派发时的 Get-FileHash 位于读到本次核对纪律之前；读到之后，正式核对均先落盘，再由保存的 runner 留存输出。','',
'停止报告准备阶段还有一个守卫记录：prepare_stop_report_v2.py 本身 rc=0，排他创建了尚未执行的 delivery_stop_report_v2.py；runner 把“脚本路径集合新增一个文件”也报告为 scripts_unchanged=false 并返回非零。已保留 prepare_stop_report.before.json / after.json / stdout.txt / stderr.txt，未修改 runner、未重跑该守卫。对其既存条目逐项比对后，既存脚本摘要变化数为 '+str(len(changed))+'；新增项数为 '+str(len(added))+'，详见下方。该情况不改变正式日志不一致结论。','',
'```json',json.dumps(dict(added=added,changed_existing=changed),ensure_ascii=False,indent=2),'```','',
'前两个报告生成器均未运行；它们保留在原处。这个新保存的 stop_delivery.py 专门将上述两处停止记录写入报告，且不再生成新脚本。其 SHA-256 为 `'+digest(__file__)+'`；前后摘要由 runner 写入 stop_delivery.before.json 和 stop_delivery.after.json（后者在报告生成后落盘）。','',
'原 run 按上次证据为 `'+facts['run_id']+'`。20:31–20:32 的既有快照证明 a–h 通过且等待应答，本次没有连接服务器，因此不声称当前仍在该状态。回执截止时间由脚本读取 STATUS_READONLY_FACTS_20261122.json 的 receipt_expires，为 **'+facts['receipt_expires']+'**；未刷新或更改。CL507 的 ack_timeout 重做条件本轮未核实，不能绕过正式日志保护失败自动启动重做。','',
'关于控制端意外消失：既有证据最后成功轮询为 2026-11-21 23:13:44，2026-11-22 20:31–20:32 原 PID 38640 和其他相关控制端均未见，stdout/stderr 为空，exit.json 不存在，**原因未确定**。这是规定的 22:38:54 人工切断之后的第二次丢失；本轮不追加未经证实的归因。','',
'真实模式等待点的逐行分析及几分钟内发现控制端丢失的方案尚未完成；本轮遵照比较失败后停止的要求，不继续最终验收工作。完整 a–j、回执、保护、系统调用审计及最终差异报告均仍待完成。本文件不能用作 1/1 通过证明；后续若获准继续，须另存新版报告，不原地改此文件。','',
'破坏性命令扫描：自上一份交付 SHA `'+previous+'` 之后，扫描本会话全部工具调用输入，共 '+str(len(calls))+' 个调用，词面命中 '+str(len(matches))+' 个调用。实际 rm/rmdir、mv、kill/Stop-Process、既有文件覆盖、已交付文件修改均为 **0 处**。新增脚本/计划/记录和报告均为本次新文件；runner 输出与报告使用 x/xb 排他创建。未执行到计划中的 SCP 或远端目录创建。词面命中包含新核对脚本写入，以及扫描脚本自身的模式定义，不能解释为这些模式对应命令实际执行。','',
'完整原始调用保存为 records/FINAL_TOOL_CALLS_RAW.jsonl；扫描范围和模式保存为 records/FINAL_TOOL_CALL_SCAN.json。日志路径 `'+str(session)+'`，固定完整行前缀字节数 '+str(end)+'、SHA `'+scan['prefix_sha256']+'`，起点在 ordinal '+str(scan['boundary_ordinal'])+' 之后，终点 ordinal '+str(scan['last_ordinal'])+'。包括本报告生成调用；扫描后仅此调用创建新的报告/记录，最终回复前不再调用工具。','',
'以下原样附所有命中的工具输入：','',
'```json',json.dumps(matches,ensure_ascii=False,indent=2),'```','',
'报告提交后停止，等待审查方裁定；不冻结、不部署、不进行真实访问。','']
report=T/'REPORT_CL286_AMENDMENT_04_REVISION_07.md'
with report.open('x',encoding='utf-8',newline='\n') as f:f.write('\n'.join(lines))
create('STOP_DELIVERY_MANIFEST.json',dict(report=str(report),report_sha256=digest(report),
 files={p.name:digest(p) for p in sorted(R.iterdir()) if p.is_file() and not p.name.startswith('stop_delivery.')}))
print(json.dumps(dict(report=str(report),sha256=digest(report),comparisons=len(rows),mismatches=failures,tool_call_count=len(calls),matched_calls=len(matches)),ensure_ascii=True))
