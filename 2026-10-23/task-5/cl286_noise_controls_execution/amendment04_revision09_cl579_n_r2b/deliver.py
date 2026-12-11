from pathlib import Path
import hashlib,json,difflib,datetime,re
C=Path(__file__).resolve().parent;B=C.parent;O=B/'amendment04_revision09_cl578_n_r2';R=C/'records'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def write(p,s):
 with p.open('x',encoding='utf-8') as f:f.write(s)
def save(p,v):write(p,json.dumps(v,ensure_ascii=True,indent=2))
def block(v):return '```json\n'+json.dumps(v,ensure_ascii=True,indent=2)+'\n```\n'
before=sha(__file__)
for name,h in json.loads((R/'OLD.json').read_bytes()).items():assert sha(name)==h
compiled=[]
for p in C.rglob('*.py'):compile(p.read_bytes(),str(p),'exec');compiled.append(dict(path=str(p),sha256=sha(p)))
save(R/'COMPILE.json',compiled)
changes=[];folder=R/'diffs';folder.mkdir()
for p in sorted(C.rglob('*')):
 if not p.is_file() or p.is_relative_to(R):continue
 rel=p.relative_to(C);q=O/('test_resume.py' if p.name=='test_resume_cl579.py' else rel)
 old=q.read_text(encoding='utf-8') if q.exists() else '';new=p.read_text(encoding='utf-8')
 diff=folder/(rel.as_posix().replace('/','__')+'.diff')
 write(diff,''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile=str(q),tofile=str(p))))
 changes.append(dict(path=str(p),old_sha256=sha(q) if q.exists() else None,new_sha256=sha(p),diff=str(diff)))
save(R/'CHANGES.json',changes)
log=Path(r'C:\Users\12254\.codex\sessions\2026\11\19\rollout-2026-11-19T18-51-17-01a1f36e-a5a2-7350-bebc-94cd46eba177.jsonl')
boundary='6885a83aae3d364b53bd29f0642a8bdf2e093a18cb718a7ede63606869ec15a6';calls=[];start=None
for i,line in enumerate(log.read_text(encoding='utf-8').splitlines(),1):
 row=json.loads(line);p=row.get('payload',{});msg=p.get('message') or ''.join(c.get('text','') for c in p.get('content',[]) if isinstance(c,dict))
 if (p.get('role')=='assistant' or p.get('type')=='agent_message') and boundary in msg and msg.strip().startswith('\u5df2\u4fdd\u5b58\uff1a'):start=i;calls=[]
 if p.get('type') in ('function_call','custom_tool_call'):calls.append(dict(line=i,payload=p))
assert start and 'deliver.py' in json.dumps(calls[-1])
save(R/'ALL_TOOL_CALLS.json',dict(source=str(log),boundary_line=start,calls=calls))
matches=[r for r in calls if re.search(r'\brm\b|\bmv\b|\bkill\b|write|apply_patch|exec_command|\.py',json.dumps(r),re.I)]
save(R/'TOOL_SCAN.json',dict(total=len(calls),matched=matches,server_connections=0,subagents=0))
stdout=(R/'resume_tests.supervisor.stdout.txt').read_text(encoding='utf-8')
stderr=(R/'resume_tests.supervisor.stderr.txt').read_text(encoding='utf-8')
report=B/'REPORT_CL286_CL579_N_R2B_STOP.md'
body='# CL579: N r2b stopped on first test run\n\n'
body+=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat()+'\n\n'
body+='Not accepted; do not launch. Both requested implementation changes were made in a new directory. '
body+='Stage names now use consecutive sequence plus event; reload rejects gaps/duplicates and checks the hash chain. '
body+='Every actual Driver.controller call now checks a fresh remote inventory: generation 1/ack_timeout for launch or held attach; generation 2/completed otherwise.\n\n'
body+='The original test expectations were retained. Required a-j and the three old negative cases reached their expected outcomes; '
body+='the later partial-JSON supplementary assertion failed. The old fixture is named 0001.json. '
body+='The new filename validator rejects it before reaching the incomplete-JSON handler, so the expected new diagnostic file is not created. '
body+='This is a failed compatibility requirement, not a passing test. No code or expectation was changed after execution; no rerun. '
body+='Added k/l/m and gap/duplicate tests occur after that assertion and were NOT executed. '
body+='Please rule on preserving the diagnostic behavior for invalid/truncated records without weakening the original assertion.\n\n'
body+='The additional actual C1 patch test was supplied consistent remote snapshots so it can exercise the new post-call check; '
body+='its expected acknowledged sequences are unchanged. New tests were saved before the run. '
body+='Test before/after hashes and raw outputs are in records/resume_tests and the supervisor files.\n\n'
body+='No SSH, approval generation, upload, preparation or N run. No formal journal, real HDF5, confirmation or sealed data reads. '
body+='All old r2 files were hash-checked unchanged. Scientific payload files were copied as bytes; only two code fixes, new runtime names, identities and test scaffolding changed. '
body+='Planned roots: cl579_p14_n_r2b_01 remotely; p14nc579_r2b_01 locally; n_resume_records_cl579 for driver records.\n\n'
body+='## Raw first-run output\n\n```text\n'+stdout+'\n'+stderr+'\n```\n\n'
body+='## Changes and exact diffs\n\n'+block(changes)
body+='## Scope and destructive scan\n\nAll own-session tool calls after the previous final through this assembly are retained below. '
body+='Actual deletion, overwrite moves, process termination and modifications to old delivered directories: zero. '
body+='New files only; source strings for future operations were not executed. No subagents.\n\n'+block(calls)
body+='## File SHA inventory\n\n'
for p in sorted(C.rglob('*')):
 if p.is_file():body+='- ['+str(p)+']('+p.as_posix()+'): `'+sha(p)+'`\n'
body+='\nFinal manifest additionally covers this report and assembly record; excludes itself and its delivery receipt to avoid circular hashes.\n'
write(report,body);assert sha(__file__)==before
save(R/'ASSEMBLY.json',dict(script_sha256=before,unchanged=True,report_sha256=sha(report),old_r2_unchanged=True,status='STOP'))
manifest=B/'SHA256SUMS_CL286_CL579_N_R2B_STOP.txt'
write(manifest,''.join(sha(p)+'  '+p.as_posix()+'\n' for p in sorted(list(p for p in C.rglob('*') if p.is_file())+[report])))
result=dict(report=str(report),sha256=sha(report),manifest=str(manifest),manifest_sha256=sha(manifest))
save(R/'DELIVERY.json',result);print(json.dumps(result))
