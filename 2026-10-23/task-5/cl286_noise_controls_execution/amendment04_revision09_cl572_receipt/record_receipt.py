"""Acknowledge CL572 only; no package changes, approval generation or SSH."""
from pathlib import Path
import datetime,hashlib,json
C=Path(__file__).resolve().parent;B=C.parent;R=C/'records';R.mkdir()
P=B.parent/'cl572_cl286_n_r1_accepted/RULING_CL286_N_R1_ACCEPTED_AWAIT_LAUNCH_RULING.md'
EXPECTED='315b391d083daa06b79825ed8ebd11a43433ade17064e5a6452908afe99271b9'
LOG=Path(r'C:\Users\12254\.codex\sessions\2026\11\19\rollout-2026-11-19T18-51-17-01a1f36e-a5a2-7350-bebc-94cd46eba177.jsonl')
BOUNDARY='fc0fcecf429ef188a74d8bf9a4fc8166445b5c147142ae4a6b4b1a93d8a44b31'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,v):
    with p.open('x',encoding='utf-8') as f:json.dump(v,f,ensure_ascii=False,indent=2)
before=sha(Path(__file__));observed=sha(P)
record=dict(at=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),path=str(P),expected=EXPECTED,observed=observed,script_sha256=before)
save(R/'identity.json',record);assert observed==EXPECTED
calls=[];boundaries=[]
with LOG.open(encoding='utf-8') as f:
    for i,line in enumerate(f,1):
        row=json.loads(line);p=row.get('payload',{})
        assistant=(p.get('type')=='message' and p.get('role')=='assistant') or p.get('type')=='agent_message'
        msg=p.get('message') or ''.join(c.get('text','') for c in p.get('content',[]) if isinstance(c,dict))
        if assistant and BOUNDARY in msg and msg.strip().startswith('已保存：'):boundaries.append(i)
        if p.get('type') in ('function_call','custom_tool_call'):calls.append(dict(line=i,payload=p,timestamp=row.get('timestamp')))
assert boundaries;start=boundaries[-1];calls=[r for r in calls if r['line']>start]
assert calls and 'record_receipt.py' in json.dumps(calls[-1])
save(R/'ALL_TOOL_CALLS.json',dict(source=str(LOG),boundary_line=start,last_line=calls[-1]['line'],calls=calls,subagents_used=False))
assert sha(Path(__file__))==before
save(R/'after.json',dict(script_sha256=before,unchanged=True,server_connections=0,package_changes=0))
report=B/'RECEIPT_CL286_CL572_AWAIT_LAUNCH_RULING.md'
body='# CL572 接收记录\n\n'+json.dumps(record,ensure_ascii=False,indent=2)+'\n\n已核对裁定 SHA-256，相符。N r1 已由审查方验收，本轮未修改 r1，未生成批准文件，未上传、准备或运行 N，未连接服务器。保持等待另发启动裁定。\n\n每次调用 180 秒的比较超时风险按裁定记为残余，不改；若未来超时，停下保留远端输出并报告，等待裁定。\n\n本轮只读取点名裁定和本会话记录，在独立 cl572_receipt 目录新建接收记录。没有读取正式日志、真实 HDF5 或确认/封存数据。\n\n工具调用范围：自上次交付报告摘要 '+BOUNDARY+' 对应行 '+str(start)+' 至 '+str(calls[-1]['line'])+'，包含本次执行。下面逐条原样附全部 '+str(len(calls))+' 个调用；删除、移动覆盖、进程终止和已交付包写入均为 0，新增记录写入见原文。没有子代理。\n\n```json\n'+json.dumps(calls,ensure_ascii=False,indent=2)+'\n```\n'
with report.open('x',encoding='utf-8',newline='\n') as f:f.write(body)
delivery=dict(path=str(report),sha256=sha(report));save(R/'DELIVERY.json',delivery)
print(json.dumps(delivery,ensure_ascii=True),flush=True)
