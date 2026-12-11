from pathlib import Path
import hashlib,json,datetime,re
C=Path(__file__).resolve().parent;B=C.parent;R=C/'records';P=B/'amendment04_revision09_cl579a_n_r2c';RUN=P/'n_resume_records_cl579a'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,v):
 with p.open('x',encoding='utf-8') as f:json.dump(v,f,indent=2)
def write(p,s):
 with p.open('x',encoding='utf-8') as f:f.write(s)
def block(v):return '```json\n'+json.dumps(v,ensure_ascii=True,indent=2)+'\n```\n'
before=sha(__file__)
runtime=[p for p in RUN.rglob('*') if p.is_file()]
stops=[p for p in runtime if p.name.startswith('STOP_')]
decisions=[str(p) for p in runtime if p.name.startswith('decision_')]
posts=[str(p) for p in runtime if p.name.startswith('controller_post_')]
stages=[p for p in (RUN/'stages').glob('*.json')]
native=[p for p in runtime if p.name=='NATIVE_RESULT.json']
raw=(R/'driver.stderr.txt').read_text(encoding='utf-8')
paths=[dict(path=str(p),characters=len(str(p)),bytes=p.stat().st_size,sha256=sha(p)) for p in runtime]
save(R/'RUNTIME_INVENTORY.json',dict(files=paths,stages=[str(p) for p in stages],decisions=decisions,controller_posts=posts,native=[str(p) for p in native]))
identities=[]
for name,expected in [('step0.py','1db3302c40be98a4ccc7e892ea942346fb8147e122138b27381acc2289c635f1'),('step1.py','c446c1bca2165d0508567b49e29707ab13d2f4b3025af64dd197ad099db6c86b'),('server_readonly.py','bd17d671cc04d0d8c792c6f05bdf165fab7cf8488427fbbd78787ae31ffb7c29'),('plan_and_run.py','3c0eec32e0717ccef30be1ac37976c1a9cb5a4d42509061a4d12df57e1a2eaf9')]:
 observed=sha(C/name);identities.append(dict(path=str(C/name),expected=expected,observed=observed))
for name,h in json.loads((P/'REVIEW_IDENTITIES.json').read_bytes()).items():
 identities.append(dict(path=str(P/name),expected=h,observed=sha(P/name)))
save(R/'SCRIPT_IDENTITIES.json',identities)
log=Path(r'C:\Users\12254\.codex\sessions\2026\11\19\rollout-2026-11-19T18-51-17-01a1f36e-a5a2-7350-bebc-94cd46eba177.jsonl')
boundary='bc616fa1bb66e2d0a8f9a5cf3b8c10070fb014f803d860f708db364138a56e63';calls=[];start=None
for i,line in enumerate(log.read_text(encoding='utf-8').splitlines(),1):
 row=json.loads(line);p=row.get('payload',{});msg=p.get('message') or ''.join(c.get('text','') for c in p.get('content',[]) if isinstance(c,dict))
 if (p.get('role')=='assistant' or p.get('type')=='agent_message') and boundary in msg and msg.strip().startswith('\u5df2\u4fdd\u5b58\uff1a'):start=i;calls=[]
 if p.get('type') in ('function_call','custom_tool_call'):calls.append(dict(line=i,payload=p))
save(R/'ALL_TOOL_CALLS.json',dict(source=str(log),boundary_line=start,calls=calls))
matches=[r for r in calls if re.search(r'\brm\b|\bmv\b|\bkill\b|write|apply_patch|exec_command|\.py',json.dumps(r),re.I)]
save(R/'DESTRUCTIVE_SCAN.json',dict(source=str(log),start=start,end=calls[-1]['line'],matches=matches))
prerequisites=[]
for row in calls:
 for path in re.findall(r'[A-Za-z]:\\[^\n\r"\']+',str(row['payload'])):
  prerequisites.append(dict(tool_line=row['line'],path_text=path,classification='tool/background; exact structured command retained in ALL_TOOL_CALLS',coverage='lexical extraction; nested script paths supplemented by manifest below'))
save(R/'PREREQUISITE_BASE.json',prerequisites)
body='# CL579d N launch stopped before upload\n\n'+datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat()+'\n\n'
body+='## 1. Outcome\n\nApproval generation returned 0; the single driver invocation returned 1. No retry, resume, package repair, path shortening or additional SSH was performed after failure. '
body+='The failure occurred in p14_retry.save while creating inventory_attempt_01.before.json, before that inventory subprocess was invoked. '
body+='No upload/preparation/first-launch stage was committed. The driver successfully issued its initial nvidia-smi before failing. '
body+='The earlier step-1 read-only observation found no thsxw cl308 process and no remote root. There was no later remote query, so current remote absence is not independently reasserted.\n\n'
body+='The failing pathname is long and FileNotFoundError arose at exclusive local file creation. Windows path-length behavior is a suspected cause, not a confirmed diagnosis. '
body+='Launch ruling section 5 requires stopping on any driver exception or STOP record. This report requests a new ruling before any recovery; the existing approval is preserved and must not be regenerated casually.\n\n'
body+='## 2. First raw error and retained stop records\n\n```text\n'+raw+'\n```\n'
for p in stops:body+='\n'+str(p)+'\n'+block(json.loads(p.read_bytes()))
body+='\n## 3. Step 0 and premises\n\nCurrent receipt CLAIMS_LAUNCH_CL286_N_R2C_v2_2.txt ends RESULT: PASS and matches the supplied ruling SHA. '
body+='The unsuffixed receipt is a superseded draft SHA, retained as background. Complete package manifest and the two executable identities passed before launch. '
body+='The historical r1 walk is read with its r2c delta. The gate record uses an inaccurate report subdirectory; authoritative C01 and the actual delivered parent-directory report match. '
body+='No blocking prerequisite contradiction was established before execution.\n\n'
body+='Prerequisite: ruling/current CLAIMS, complete package manifest and bound scripts support statement 1 authorization/identity; local_readings and STEP1 support pre-launch conditions; '
body+='approval stdout/after and driver stderr/after support statement 1 exit outcomes; STOP and runtime inventory support statement 2 stopped state. '
body+='Background: GATE/WALK/EVIDENCE/delta and superseded CLAIMS. Tools: saved step0, step1, server_readonly, plan_and_run and this report writer. '
body+='The lexical session-derived base is records/PREREQUISITE_BASE.json; full calls retain exact commands. Nested file reads omitted by lexical scanning are covered by step0.stdout manifest checks and SCRIPT_IDENTITIES. '
body+='Server commands and observation times are 00_nvidia/01_readonly.before/after.json and their complete stdout/stderr files; driver SSH records are listed in RUNTIME_INVENTORY. '
body+='Expected-but-absent prelaunch approval/runtime entries are backed by local_readings.package_entries; final NATIVE_RESULT absence is backed by recursive runtime inventory, not a remote assertion.\n\n'
body+='## 4. Acceptance plan and observations\n\n'+block(json.loads((R/'PLAN_IDENTITY.json').read_bytes()))+block(json.loads((C/'ACCEPTANCE_PLAN.json').read_bytes()))
body+='\nP1-P4: NOT REACHED. P5: approval script validated initial SHA and number 46, but end-of-N check was not reached; no completion assertion. '
body+='P6: no N prepare or role process was launched by this driver path; guard evidence for a completed N run does not exist. '
body+='No NATIVE_RESULT.json was written; there is no full completion result to reproduce.\n\n'
body+='## 5. Timeline and complete decision lists\n\n'
for name in ('PLAN_IDENTITY','approval.before','approval.after','driver.before','driver.after'):
 body+=block(dict(record=name,value=json.loads((R/(name+'.json')).read_bytes())))
body+=block(dict(stages=[str(p) for p in stages],decision_files=decisions,controller_post_files=posts,native_results=[str(p) for p in native]))
body+='\n## 6. Identity and tool scan\n\n'+block(identities)
body+='\nNo deletion, overwrite move, process termination, manual remote write or formal-log write. Approval creation and driver-created local runtime records were authorized. '
body+='No subagents. Scope limited to named files, this task and own session. All matched calls follow without sampling.\n\n'+block(matches)
body+='\n## 7. Artifact hashes\n\n'
files=list(p for p in C.rglob('*') if p.is_file())+runtime+[P/'APPROVAL_N_R2C_01.json']
for p in sorted(files):body+='- ['+str(p)+']('+p.as_posix()+'): `'+sha(p)+'`\n'
report=B/'REPORT_CL286_CL579D_LAUNCH_STOP.md';write(report,body)
save(R/'report.after.json',dict(script_sha256=sha(__file__),unchanged=sha(__file__)==before,report_sha256=sha(report)))
manifest=B/'SHA256SUMS_CL286_CL579D_LAUNCH_STOP.txt'
files=list(p for p in C.rglob('*') if p.is_file())+runtime+[P/'APPROVAL_N_R2C_01.json',report]
write(manifest,''.join(sha(p)+'  '+p.as_posix()+'\n' for p in sorted(files)))
delivery=dict(report=str(report),sha256=sha(report),manifest=str(manifest),manifest_sha256=sha(manifest))
save(R/'DELIVERY.json',delivery);print(json.dumps(delivery))
