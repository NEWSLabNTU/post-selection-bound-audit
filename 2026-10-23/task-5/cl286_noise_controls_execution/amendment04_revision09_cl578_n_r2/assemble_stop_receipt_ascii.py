"""Write the mandatory stopped-state record. No failed test or assembler retry."""
from pathlib import Path
import datetime,difflib,hashlib,json,re
C=Path(__file__).resolve().parent
B=C.parent
O=B/'amendment04_revision09_cl568_n_r1'
R=C/'records'
REPORT=B/'REPORT_CL286_CL578_N_R2_STOP.md'
SUMS=B/'SHA256SUMS_CL286_CL578_N_R2_STOP.txt'
LOG=Path(r'C:\Users\12254\.codex\sessions\2026\11\19\rollout-2026-11-19T18-51-17-01a1f36e-a5a2-7350-bebc-94cd46eba177.jsonl')
BOUNDARY='9cfb6ec443e12cb7edb17f2907e49d482d8525b32a51dccad81a17d5cadc6d48'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p):return json.loads(Path(p).read_bytes())
def write(p,text):
    with p.open('x',encoding='utf-8',newline='\n') as f:f.write(text)
def save(p,obj):write(p,json.dumps(obj,ensure_ascii=True,indent=2)+'\n')
def link(p):
    p=Path(p)
    return '['+str(p)+']('+p.as_posix()+')'
def block(obj):return '```json\n'+json.dumps(obj,ensure_ascii=True,indent=2)+'\n```'
stamp=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat()
before=sha(__file__)
save(R/'stop_assembly.before.json',dict(at=stamp,script_sha256=before))
identities=[]
for name,wanted in load(R/'R1_BASELINE.json').items():
    observed=sha(name)
    identities.append(dict(path=name,expected=wanted,observed=observed))
    assert observed==wanted
for row in load(R/'FOUNDATION.json')['checks']:
    observed=sha(row['path'])
    assert observed==row['expected']
for name,wanted in load(C/'REVIEW_IDENTITIES.json').items():
    assert sha(C/name)==wanted
save(R/'FINAL_PRESERVATION.json',dict(unchanged=True,r1=identities))
compiled=[]
for p in sorted(C.rglob('*.py')):
    compile(p.read_bytes(),str(p),'exec')
    compiled.append(dict(path=str(p),sha256=sha(p)))
save(R/'STATIC_COMPILE_FINAL.json',dict(files=compiled,imports=False,N_executed=False))
out=(R/'resume_tests.supervisor.stdout.txt').read_text(encoding='utf-8')
observations=[json.loads(line) for line in out.splitlines() if line.startswith('{')]
first_error=(R/'resume_tests.supervisor.stderr.txt').read_text(encoding='utf-8')
assert [r['case'] for r in observations]==list('abcdefgh')
assert 'stage chain conflict' in first_error
stage_order=load(R/'STAGE_ORDER_RAW.json')
calls=[]
outputs=[]
bounds=[]
with LOG.open(encoding='utf-8') as f:
    for i,line in enumerate(f,1):
        row=json.loads(line)
        p=row.get('payload',{})
        assistant=(p.get('type')=='message' and p.get('role')=='assistant')
        assistant=assistant or p.get('type')=='agent_message'
        message=p.get('message') or ''.join(
            c.get('text','') for c in p.get('content',[]) if isinstance(c,dict))
        if assistant and BOUNDARY in message and message.strip().startswith('\u5df2\u4fdd\u5b58\uff1a'):
            bounds.append(i)
        if p.get('type') in ('function_call','custom_tool_call'):
            calls.append(dict(line=i,timestamp=row.get('timestamp'),payload=p))
        if p.get('type') in ('function_call_output','custom_tool_call_output'):
            outputs.append(dict(line=i,timestamp=row.get('timestamp'),payload=p))
assert bounds
start=bounds[-1]
calls=[row for row in calls if row['line']>start]
assert 'assemble_stop_receipt_ascii.py' in json.dumps(calls[-1])
errors=[row for row in outputs if row['line']>start and any(
    token in str(row['payload'].get('output','')) for token in ('SyntaxError','stage chain conflict'))]
save(R/'FIRST_TOOL_ERRORS.json',errors)
pattern=re.compile(
    r'\b(?:rm|rmdir|mv|kill|taskkill|Stop-Process|Remove-Item|Move-Item|Set-Content|Out-File)\b'
    r'|unlink|os\.(?:rename|replace|_exit)|write_(?:text|bytes)|apply_patch|exec_command|\.py\b',re.I)
matches=[row for row in calls if pattern.search(json.dumps(row['payload']))]
scope=dict(source=str(LOG),boundary_line=start,boundary_sha256=BOUNDARY,
           last_line=calls[-1]['line'],calls=len(calls),matched=len(matches),
           server_connections=0,subagents_used=False)
save(R/'TOOL_SCAN_CL578.json',dict(scope=scope,matches=matches))
write(R/'ALL_TOOL_CALLS_CL578.jsonl',''.join(json.dumps(row)+'\n' for row in calls))
diffroot=R/'final_diffs'
diffroot.mkdir()
changes=[]
for p in sorted(p for p in C.rglob('*') if p.is_file() and not p.is_relative_to(R)):
    rel=p.relative_to(C)
    q=O/('approve_n_r1.py' if rel.as_posix()=='approve_n_r2.py' else rel)
    old=q.read_text(encoding='utf-8') if q.exists() else ''
    new=p.read_text(encoding='utf-8')
    diff=diffroot/(rel.as_posix().replace('/','__')+'.diff')
    write(diff,''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),
          fromfile=str(q) if q.exists() else '/dev/null',tofile=str(p))))
    changes.append(dict(path=str(p),old_sha256=sha(q) if q.exists() else None,
                        new_sha256=sha(p),equal=q.exists() and q.read_bytes()==p.read_bytes(),diff=str(diff)))
save(R/'SOURCE_DIFFS_FINAL.json',changes)
body=['# CL578: N r2 stopped after first restart-test failure', '',
      'Timestamp (UTC+08:00): '+stamp, '',
      '**NOT ACCEPTED; DO NOT LAUNCH.** No repair or rerun of the failed test was performed.', '',
      'The mandatory substitute test passed cases a-h, then stopped while reloading the stage journal for case i.',
      'Case j, the three required negatives, and the later supplementary checks were not executed.',
      'This is not a 10/10 or 13/13 result.', '',
      'The first error is in the delivered draft implementation, not merely a test parser:',
      'Journal.put uses time.time_ns plus a random UUID for filenames; Journal reload sorts filenames.',
      'The validated and negative1 records received the same time prefix 01795414973145446900.',
      'Lexical UUID order placed negative1 before its predecessor validated, causing a previous-hash conflict.',
      'Raw records and their hashes are attached below. They were not modified.', '',
      'CL578 sections 4 and 5 require preserving the first output and stopping after a test mismatch.',
      'Please rule on a new revision before repair. A possible repair is to recover a unique complete',
      'previous-hash chain, rejecting branches/gaps, or use an exclusively committed monotonic sequence.',
      'Neither proposal has been implemented; all original test expectations remain unchanged.', '',
      '## Authorization and identities', '',
      'CL578 SHA-256: e1185bafa6fadf8eae312455be15c49a9b80fdfa8bc04b7e97d212806500a98c.',
      'Foundation checks: 58 (brief 1, r1 review 37, named scripts 2, original candidate 18).',
      'r1 was preserved byte-for-byte, including all files in its initial inventory.',
      'The r2 candidate subtree, production configuration, binding, raw expectations, original n_sources',
      'and lock holder were copied without changing their bytes. Final preservation records are included.',
      'No SSH, approval generation, N upload, preparation, or N run occurred in this task.',
      'No formal access journal, real HDF5, confirmation set, or sealed set was read or listed.', '',
      'Draft directory: '+str(C),
      'Planned remote root: /home/thsxw/cl131/cl286_noise_controls_execution/cl578_p14_n_r2_01.',
      'Planned local root: '+str(B/'p14nc578_r2_01')+'.',
      'Planned runtime record directory: n_resume_records. These runtime roots were not launched.', '',
      'The raw expected counts/bytes were read and compared by build_r2.py from the accepted CL562',
      'READONLY_RESULT.json, SHA d65593bd22c39e8968b068459184fae77690602f6dd53df3e8c3001165a8b3c3.',
      'The original 2915/2455 windows, 15 roles, 6 transactions, 58920 slice comparisons, nonempty P32,',
      '1647996 draws/share and 105760269 NPZ bytes per A remain in the unchanged scientific payload.', '',
      '## Intended stage decisions (draft, not fully validated)', '',
      '| Stage | Disk / remote evidence | Intended next action |',
      '|---|---|---|',
      '| a | prepare_N intent/launch/worker; original poll=running | Poll only |',
      '| b | done marker/result SHA; local_ready absent | Fetch/verify; stage and publish local_case |',
      '| c | local_ready, no generation 1 or first_intent | Check window; record first_intent; first launch |',
      '| d | generation 1, no terminal | Production --attach with sequence < 5 acknowledgement patch |',
      '| e | generation 1 ack_timeout, no raw_before | Save timeout; capture raw; confirm gen2 absent |',
      '| f | raw_before present, generation 2 absent | Record continue_intent; --continue once |',
      '| g | generation 2 running | --attach; never resend continue |',
      '| h | generation 2 completed | Validate unique publication session; perform negatives once |',
      '| i | both negatives complete, comparison poll=running | Poll only; TEST DID NOT REACH ACTION |',
      '| j | comparison done/result SHA | Fetch/verify; commit completed; NATIVE_RESULT.json |', '',
      'Stage ambiguity is a stop: unresolved one-shot intent, partial journal, missing raw-before after',
      'generation 2, unfinished negative action, or missing comparator without completion.',
      'Partial records remain; diagnostics use new names. Local fixture staging uses new directories',
      'and a non-replacing publication. Abandoned staging is preserved.', '',
      'The through47 draft calls the production inspect_journal(recover=True), then truncates the copy',
      'by byte offset at entry 48 and verifies entry 47 through existing_receipt and before/after SHA.',
      'It prints the offset and both segment hashes. This behavior has not been run.',
      'Publication selection uses controller_session.action, generation 2 completed status, C1 ack,',
      'exactly one publication.json, and exactly one complete task-report section matching its SHA.',
      'The draft allows appended=False only when the exact full section already exists, covering a',
      'reboot between report append and publication receipt. This change still requires review.', '',
      '## Detached comparison and approval draft', '',
      'The comparison folder reuses exact r1 p14_prepare_control.py and p14_detached_worker.py bytes.',
      'No new Popen/setsid detachment implementation was added, so CL578 section 4 requires no new 241 probe.',
      'The adapter invokes unchanged p14_compare.py; the original worker handles exit/done/result SHA.',
      'Comparison approval requires completed generation 2 and preserves r1 gates except the new-work window.',
      'approve_n_r2.py binds driver/uploader/lock/payload/local helpers; all six CL568 F4 checks remain.',
      'It was only compiled, never executed. The formal-log SHA and last number 46 were not re-read here.', '',
      '## First test output and coverage', '',
      'The real dispatcher, Journal and Driver.perform were used with substituted transport/controller,',
      'materializer and negative bodies. The production N entry was never executed.',
      link(R/'resume_tests/EXPECTED.json'),link(R/'resume_tests.supervisor.stdout.txt'),
      link(R/'resume_tests.supervisor.stderr.txt'),link(R/'resume_tests/after.json'),'',
      block(observations),'','```text',first_error,'```','',
      '## Raw stage-order diagnostic','',link(R/'STAGE_ORDER_RAW.json'),block(stage_order),'',
      '## Separate report-assembly anomaly', '',
      'assemble_stop_report.py failed at direct interpreter startup with a Non-UTF-8 SyntaxError.',
      'The original file is retained. Subsequent raw diagnostics found valid UTF-8, UTF-8 tokenizer',
      'detection, and successful compile(bytes) and compile(text) on the same SHA.',
      'The direct-execution discrepancy is not fully explained; the original assembler was not retried.',
      'This separate ASCII-source writer only records the stopped state and evidence; it does not repair',
      'the implementation, retry the restart tests, or treat those tests as accepted.',
      link(R/'FIRST_TOOL_ERRORS.json'),link(R/'REPORT_ENCODING_RAW.json'),link(R/'REPORT_PARSER_RAW.json'),'',
      '## Static compile and source differences', '',
      str(len(compiled))+' Python files compiled from saved bytes; syntax only, not behavioral acceptance.',
      link(R/'STATIC_COMPILE_FINAL.json'),link(R/'FINAL_PRESERVATION.json'),'',
      '| File | r1 SHA | r2 SHA | Equal / Diff |','|---|---|---|---|']
for row in changes:
    body.append('| '+link(row['path'])+' | `'+str(row['old_sha256'])+'` | `'+row['new_sha256']+
                '` | '+str(row['equal'])+' / '+link(row['diff'])+' |')
body+=['','## Tool scope and destructive-command scan','',block(scope),'',
       'All calls since the previous receipt final are retained, including this writer invocation.',
       'No subagents. Searches stayed in named files, this task directory and the own-session log.',
       'Actual deletion, overwrite-move, kill and modifications to the delivered r1 directory: 0.',
       'Draft source contains future SSH/process/non-replacing MoveFileExW operations; these N paths',
       'were not executed. Local substitute fixtures and new records were created only under r2.',
       'All lexical/script matches are reproduced below; source mentions are not evidence of execution.',
       link(R/'ALL_TOOL_CALLS_CL578.jsonl'),link(R/'TOOL_SCAN_CL578.json'),'','## File SHA index','',
       '| Path | SHA-256 |','|---|---|']
for p in sorted(p for p in C.rglob('*') if p.is_file()):
    body.append('| '+link(p)+' | `'+sha(p)+'` |')
body+=['','The final manifest also includes this report and stop_assembly.after.json.',
       'It excludes itself and DELIVERY_CL578.json, which contains the manifest SHA, to avoid cycles.',
       '','## Raw matched calls','']
for row in matches:body+=['Log line '+str(row['line']),'',block(row),'']
write(REPORT,'\n'.join(body)+'\n')
assert sha(__file__)==before
save(R/'stop_assembly.after.json',dict(script_sha256=before,unchanged=True,
     report_sha256=sha(REPORT),status='STOP_TEST_FAILED'))
paths=sorted(set(p for p in C.rglob('*') if p.is_file())|{REPORT})
write(SUMS,''.join(sha(p)+'  '+p.as_posix()+'\n' for p in paths))
delivery=dict(report=dict(path=str(REPORT),sha256=sha(REPORT)),
              manifest=dict(path=str(SUMS),sha256=sha(SUMS),files=len(paths)),
              status='STOP: case i failed; no repair/rerun; awaiting ruling')
save(R/'DELIVERY_CL578.json',delivery)
print(json.dumps(delivery),flush=True)
