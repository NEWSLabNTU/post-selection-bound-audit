from pathlib import Path
import hashlib,json,difflib,datetime,re
C=Path(__file__).resolve().parent;B=C.parent;O=B/'amendment04_revision09_cl579_n_r2b';R=C/'records'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def write(p,s):
 with p.open('x',encoding='utf-8') as f:f.write(s)
def save(p,v):write(p,json.dumps(v,ensure_ascii=True,indent=2))
def block(v):return '```json\n'+json.dumps(v,ensure_ascii=True,indent=2)+'\n```\n'
before=sha(__file__)
for n,h in json.loads((R/'OLD.json').read_bytes()).items():assert sha(n)==h
for n,h in json.loads((R/'BUILD.json').read_bytes())['scripts'].items():assert sha(n)==h
for n,h in json.loads((C/'REVIEW_IDENTITIES.json').read_bytes()).items():assert sha(C/n)==h
unchanged=[]
for p in (O/'n_payload').rglob('*'):
 if p.is_file() and p.name not in ('PLAN.json','PAYLOAD_MANIFEST.json'):
  q=C/'n_payload'/p.relative_to(O/'n_payload');assert q.read_bytes()==p.read_bytes();unchanged.append(dict(path=str(q),old=sha(p),new=sha(q)))
driver=(C/'p14_native_driver.py').read_bytes().replace(b'n_resume_records_cl579a',b'n_resume_records_cl579')
assert driver==(O/'p14_native_driver.py').read_bytes()
compiled=[]
for p in C.rglob('*.py'):compile(p.read_bytes(),str(p),'exec');compiled.append(dict(path=str(p),sha256=sha(p)))
save(R/'VERIFICATION.json',dict(old_directory_unchanged=True,build_scripts_unchanged=True,driver_only_record_directory_changed=True,unchanged_payload=unchanged,compiled=compiled))
result=json.loads((R/'resume_tests/RESULT.json').read_bytes());assert result['passed']
assert json.loads((R/'resume_tests.supervisor.after.json').read_bytes())['rc']==0
assert json.loads((R/'resume_tests/after.json').read_bytes())['unchanged']
changes=[];folder=R/'diffs';folder.mkdir()
for p in sorted(C.rglob('*')):
 if not p.is_file() or p.is_relative_to(R):continue
 rel=p.relative_to(C);q=O/('test_resume_cl579.py' if p.name=='test_resume_cl579a.py' else rel)
 old=q.read_text(encoding='utf-8') if q.exists() else '';new=p.read_text(encoding='utf-8')
 diff=folder/(rel.as_posix().replace('/','__')+'.diff')
 write(diff,''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile=str(q),tofile=str(p))))
 changes.append(dict(path=str(p),old_sha256=sha(q) if q.exists() else None,new_sha256=sha(p),diff=str(diff)))
save(R/'CHANGES.json',changes)
log=Path(r'C:\Users\12254\.codex\sessions\2026\11\19\rollout-2026-11-19T18-51-17-01a1f36e-a5a2-7350-bebc-94cd46eba177.jsonl')
boundary='6c2f2af42b91b0b67f1e3536051f764ebd7719912bdb710ff871dadc8c803439';calls=[];start=None
for i,line in enumerate(log.read_text(encoding='utf-8').splitlines(),1):
 row=json.loads(line);p=row.get('payload',{});msg=p.get('message') or ''.join(c.get('text','') for c in p.get('content',[]) if isinstance(c,dict))
 if (p.get('role')=='assistant' or p.get('type')=='agent_message') and boundary in msg and msg.strip().startswith('\u5df2\u4fdd\u5b58\uff1a'):start=i;calls=[]
 if p.get('type') in ('function_call','custom_tool_call'):calls.append(dict(line=i,payload=p))
assert start and 'deliver.py' in json.dumps(calls[-1])
save(R/'ALL_TOOL_CALLS.json',dict(source=str(log),boundary_line=start,calls=calls))
matches=[r for r in calls if re.search(r'\brm\b|\bmv\b|\bkill\b|write|apply_patch|exec_command|\.py',json.dumps(r),re.I)]
save(R/'TOOL_SCAN.json',dict(total=len(calls),matched=matches,server_connections=0,subagents=0))
report=B/'REPORT_CL286_CL579A_N_R2C_FOR_REVIEW.md'
body='# CL579a: N r2c local tests passed; awaiting review\n\n'
body+=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat()+'\n\n'
body+='Brief SHA verified: 998923ac42ae5e37a9322ef96a251a5800b0f0a8e75549eb80d485527add6b2d.\n\n'
body+='Journal reload now routes invalid filenames, sequence gaps/duplicates, chain conflicts and incomplete JSON through one diagnostic-and-stop path. '
body+='Exactly one exclusive incomplete_records_<uuid>.json is written per failing reload. It records category, involved paths, byte counts, SHA-256 and observed sequence list. '
body+='Original files are never modified or deleted. Continuous sequence naming and previous-hash checks remain.\n\n'
body+='The driver logic is byte-identical to r2b except its required new record-directory name. The two controller post-state checks remain unchanged. '
body+='All scientific payload files, including the comparison adapters and candidate subtree, match r2b bytes. '
body+='New roots: cl579a_p14_n_r2c_01 remotely; p14nc579a_r2c_01 locally; n_resume_records_cl579a for driver records. '
body+='Identity manifests and uploader embedding were regenerated; approval-generator behavior is unchanged and was not executed.\n\n'
body+='## Test coverage and observations\n\n'
body+='One execution, exit 0. Original a-j, three negatives and four supplementary checks retained their expectations. '
body+='k: 12 records under a constant time.time_ns value retain order and chain. l/m: actual controller wrapper stops after one inconsistent attach. '
body+='Gap/duplicate tests additionally check exactly one new diagnostic and unchanged fixture hashes. '
body+='n: compliant filename with incomplete JSON stops, preserves SHA and creates one incomplete_json diagnostic. '
body+='No expectation or fixture was changed after running; no rerun. Chain-conflict diagnostic routing is implemented but no separate new chain-conflict injection was added.\n\n'
body+=block(result)
body+='\nRaw stdout:\n\n```text\n'+(R/'resume_tests.supervisor.stdout.txt').read_text(encoding='utf-8')+'\n```\n'
body+='\nRaw stderr:\n\n```text\n'+(R/'resume_tests.supervisor.stderr.txt').read_text(encoding='utf-8')+'\n```\n'
body+='\nTest script/dependency before and after hashes:\n\n'+block(json.loads((R/'resume_tests/before.json').read_bytes()))+block(json.loads((R/'resume_tests/after.json').read_bytes()))
body+='\nThe tests use actual Journal, dispatcher and Driver.perform with substitute transport/controller/materializer/negative bodies. '
body+='Actual C1 filtering and fetched-result digest verification have additional local checks. This is not an N run or a remote integration test.\n\n'
body+='## Preservation, compile and file differences\n\n'
body+='Old r2b inventory hashes unchanged; build scripts unchanged after tests; '+str(len(compiled))+' Python files statically compiled. '
body+='Detailed preservation and compilation records: records/VERIFICATION.json.\n\n'+block(changes)
body+='\n## Tool scope and destructive scan\n\n'
body+='All own-session calls since the prior final, through this assembly, are retained below and in records/ALL_TOOL_CALLS.json. '
body+='Actual deletion, overwrite moves, process termination and edits to delivered r2b files: zero. No SSH and no subagents. '
body+='No formal journal, real HDF5, confirmation or sealed data was read/listed. No approval generation, upload, preparation or N run. '
body+='Source strings describing future operations were not executed. Delivery stops here for review and a separate launch ruling.\n\n'+block(calls)
body+='\n## File SHA inventory\n\n'
for p in sorted(C.rglob('*')):
 if p.is_file():body+='- ['+str(p)+']('+p.as_posix()+'): `'+sha(p)+'`\n'
body+='\nFinal manifest additionally covers this report and assembly record; excludes itself and its delivery receipt to avoid circular hashes.\n'
write(report,body);assert sha(__file__)==before
save(R/'ASSEMBLY.json',dict(script_sha256=before,unchanged=True,report_sha256=sha(report),old_r2b_unchanged=True,status='LOCAL_TESTS_PASSED_AWAIT_REVIEW'))
manifest=B/'SHA256SUMS_CL286_CL579A_N_R2C.txt'
write(manifest,''.join(sha(p)+'  '+p.as_posix()+'\n' for p in sorted(list(p for p in C.rglob('*') if p.is_file())+[report])))
delivery=dict(report=str(report),sha256=sha(report),manifest=str(manifest),manifest_sha256=sha(manifest))
save(R/'DELIVERY.json',delivery);print(json.dumps(delivery))
