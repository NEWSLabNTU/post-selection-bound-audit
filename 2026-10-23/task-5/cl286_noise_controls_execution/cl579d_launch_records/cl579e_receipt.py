from pathlib import Path
import hashlib,json,datetime,re
C=Path(__file__).resolve().parent;B=C.parent;R=C/'records';P=B/'amendment04_revision09_cl579a_n_r2c';RUN=P/'n_resume_records_cl579a'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def write(p,s):
 with p.open('x',encoding='utf-8') as f:f.write(s)
def save(p,v):write(p,json.dumps(v,ensure_ascii=True,indent=2))
before=sha(__file__);stamp=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat()
latest=sorted(RUN.glob('invocation_*'))[-1];decisions=sorted(latest.glob('decision_*.json'),key=lambda p:p.stat().st_mtime)
state=dict(at=stamp,invocation=str(latest),decision=json.loads(decisions[-1].read_bytes()) if decisions else None,stages=[json.loads(p.read_bytes()) for p in sorted((RUN/'stages').glob('*.json'))],stops=[dict(path=str(p),value=json.loads(p.read_bytes())) for p in latest.glob('STOP_*.json')],supervisor_finished=(R/'cl579e_resume.after.json').exists())
save(R/'cl579e_receipt_snapshot.json',state)
log=Path(r'C:\Users\12254\.codex\sessions\2026\11\19\rollout-2026-11-19T18-51-17-01a1f36e-a5a2-7350-bebc-94cd46eba177.jsonl');calls=[];start=None
boundary='afddf49ecbf50da385c8385dc6ac6d451e31de8dbe913866e5c799e1e28218ab'
for i,line in enumerate(log.read_text(encoding='utf-8').splitlines(),1):
 row=json.loads(line);p=row.get('payload',{});msg=p.get('message') or ''.join(c.get('text','') for c in p.get('content',[]) if isinstance(c,dict))
 if (p.get('role')=='assistant' or p.get('type')=='agent_message') and boundary in msg and '\u8fd9\u6b21\u4e0d\u662f' in msg:start=i;calls=[]
 if p.get('type') in ('function_call','custom_tool_call'):calls.append(dict(line=i,payload=p))
assert start and 'cl579e_receipt.py' in json.dumps(calls[-1])
save(R/'cl579e_tool_calls.json',dict(source=str(log),boundary_line=start,calls=calls))
matches=[r for r in calls if re.search(r'\brm\b|\bmv\b|\bkill\b|write|exec_command|apply_patch|\.py',json.dumps(r),re.I)]
save(R/'cl579e_scan.json',dict(matches=matches,subagents=0,scope='named task paths and own session; no package edits'))
report=B/'RECEIPT_CL286_CL579E_RESUME_RUNNING.md'
body='# CL579e resume receipt - intermediate, not N acceptance\n\n'+stamp+'\n\n'
body+='Current CLAIMS receipt and ruling SHA matched. Existing STOP count 1 and empty stages matched before resumption. '
body+='RtlAreLongPathsEnabled returned 1. A path longer than 300 characters was exclusively created, written, read back and retained. '
body+='The original approval and unchanged bound driver were used with --resume once; no approval regeneration or package edits. '
body+='The foreground supervisor remains responsible for waiting for driver completion; it was not signalled or restarted.\n\n'
body+='This is an intermediate receipt only. The final P1-P6 acceptance and final report remain pending. '
body+='The existing CL579d acceptance plan remains in force. Its original SHA/time are in records/PLAN_IDENTITY.json. '
body+='Prior path-limit hypothesis is supported by the successful retained long-path test and progress past the previous failure, not by a registry write performed by this session.\n\n'
body+='## Latest locally retained remote observation\n\n```json\n'+json.dumps(state,indent=2)+'\n```\n\n'
body+='## Prerequisite / background / tool inventory\n\n'
body+='Prerequisite: CL579e ruling and CLAIMS support authorization; cl579e_check.after.json supports long-path and identity checks; '
body+='cl579e_ready.json records original approval SHA; cl579e_resume.before.json records exact command; receipt_snapshot supports progress, not completion. '
body+='Background: CL579d stop report and existing acceptance plan. Tools: cl579e_check/resume/status/receipt scripts. '
body+='The full session-derived command base is cl579e_tool_calls.json. Nested files not discoverable from command text are explicitly supplemented by the check records and runtime snapshot. '
body+='Remote calls are made only by the unchanged driver and retained inside the current invocation. No standalone SSH was added in CL579e. '
body+='The supervisor after-record is expected only when the driver exits; its absence at snapshot time is recorded above.\n\n'
body+='## Scan\n\nNo deletion, overwrite move, signals, registry change, or old-package modification was issued by this session. '
body+='Only authorized long-path proof/records and the approved driver resume were executed. All matched tool calls:\n\n```json\n'+json.dumps(matches,indent=2)+'\n```\n'
write(report,body)
save(R/'cl579e_receipt.after.json',dict(script_sha256=sha(__file__),unchanged=before==sha(__file__),report_sha256=sha(report)))
print(json.dumps(dict(path=str(report),sha256=sha(report),state=state['decision'],supervisor_finished=state['supervisor_finished'],stops=state['stops'])))
