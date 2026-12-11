"""Preserve finalizer failure and deliver stop evidence; no validation retry."""
from pathlib import Path
from datetime import datetime, timezone, timedelta
import hashlib, json, re

C = Path(__file__).resolve().parent
P = C.parent
T = P.parent
R = C / 'records'

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def save(path, value):
    with Path(path).open('x', encoding='utf-8') as stream:
        json.dump(value, stream, ensure_ascii=True, indent=2)

def indent(value):
    return '\n'.join('    ' + line for line in value.splitlines())

session = Path(r'C:\Users\12254\.codex\sessions\2026\11\19\rollout-2026-11-19T18-51-17-01a1f36e-a5a2-7350-bebc-94cd46eba177.jsonl')
raw = session.read_bytes()
size = raw.rfind(b'\n') + 1
raw = raw[:size]
entries = [json.loads(line) for line in raw.splitlines()]
marker = '18cdc491b548ec655154bb78adbacf20df7ae63d339db6662f5b908118cfe957'
fallback = datetime.fromisoformat('2026-11-22T20:30:00+08:00').timestamp()

def epoch(entry):
    return datetime.fromisoformat(entry['timestamp'].replace('Z', '+00:00')).timestamp()

found = []
for index, entry in enumerate(entries):
    payload = entry.get('payload', {})
    message = (entry.get('type') == 'response_item' and payload.get('type') == 'message') or (entry.get('type') == 'event_msg' and payload.get('type') in ('agent_message', 'user_message'))
    if message and marker in json.dumps(payload) and epoch(entry) >= fallback:
        found.append(index)
start = found[0] if found else next(i for i, entry in enumerate(entries) if epoch(entry) >= fallback)
basis = 'first message containing CL510-authorized digest' if found else 'CL510-authorized 2026-11-22T20:30:00+08:00 fallback'
calls = []
shells = {}
for entry in entries[start:]:
    payload = entry.get('payload', {})
    if entry.get('type') == 'response_item' and payload.get('type') in ('custom_tool_call', 'function_call'):
        calls.append(dict(ordinal=entry.get('ordinal'), timestamp=entry['timestamp'], name=payload.get('name'), call_id=payload.get('call_id'), input=payload.get('input', payload.get('arguments'))))
    item = payload.get('item', {})
    if entry.get('type') == 'event_msg' and item.get('type') == 'CommandExecution':
        shells[item['id']] = dict(id=item['id'], command=item.get('command'), status=item.get('status'))
patterns = {
    'rm/remove': r'(?i)(?<![\w])(?:rm|rmdir|Remove-Item)(?![\w])',
    'mv/move': r'(?i)(?<![\w])(?:mv|Move-Item)(?![\w])',
    'kill': r'(?i)(?<![\w])(?:kill|pkill|killall|Stop-Process|taskkill)(?![\w])',
    'overwrite candidate': r'(?i)\b(?:Set-Content|Out-File|Copy-Item)\b|\.write_(?:text|bytes)\s*\(|\.open\s*\([\x27\x22](?:w|wb)[\x27\x22]|\*\*\* (?:Update|Delete) File:',
    'new check/script write': r'\*\*\* Add File:.*\.(?:py|ps1)'
}
matches = []
for call in calls:
    hit = [name for name, pattern in patterns.items() if re.search(pattern, str(call['input']))]
    if hit:
        matches.append(dict(categories=hit, raw_call=call))
scan = dict(source=str(session), basis=basis, start_ordinal=entries[start].get('ordinal'), start_time=entries[start]['timestamp'], end_ordinal=entries[-1].get('ordinal'), end_time=entries[-1]['timestamp'], prefix_bytes=size, prefix_sha256=hashlib.sha256(raw).hexdigest(), tool_call_count=len(calls), matched_calls=len(matches), command_execution_count=len(shells), patterns=patterns, matches=matches, command_executions=list(shells.values()), scope='All saved tool inputs since the CL510-authorized boundary, including nested tools in exec; excludes outputs and reasoning. Lexical matches include quoted text and unexecuted scanner definitions. This stop-report invocation is captured if already flushed at prefix cutoff. Later actions in this invocation only create exclusive new stop evidence/report files. No further workload actions or tools are planned before delivery.')
save(R / 'FINALIZATION_STOP_TOOL_SCAN.json', scan)
with (R / 'FINALIZATION_STOP_TOOL_CALLS_RAW.jsonl').open('x', encoding='utf-8') as stream:
    for call in calls:
        stream.write(json.dumps(call, ensure_ascii=True) + '\n')

names = [
    'final_delivery.before.json', 'final_delivery.after.json',
    'final_delivery.stdout.txt', 'final_delivery.stderr.txt',
    'COMPLETED_COLLECTION.json', 'LOCAL_COMPLETION_RECONCILIATION.json',
    'AUDIT_PASSED.json', 'FULL_SYSCALL_AUDIT.json',
    'PROTECTION_AFTER_CL510.json', 'FINAL_FUNCTION_DIGESTS.json',
    'REAL_MODE_SOURCE_RANGES.json', 'FINAL_ATTACH_OPERATIONS.json',
    'FINAL_TOOL_CALL_SCAN_CL511.json', 'FINAL_TOOL_CALLS_RAW_CL511.jsonl'
]
identities = {str(R / name): sha(R / name) for name in names}
for name in ('finalize_report.py', 'FINAL_REPORT_TEMPLATE.md', 'FINALIZATION_STOP_NOTE.md', 'delivery_finalization_stop.py', 'record_run.py'):
    identities[str(C / name)] = sha(C / name)
for rel in ('cl507_cl286_rev07_resume/PROMPT_CL286_REV07_RESUME.md', 'cl510_cl286_formal_log_ruling/RULING_CL286_FORMAL_LOG_AND_RESUME.md', 'cl511_cl286_local_inventory_ruling/RULING_CL286_LOCAL_PROCESS_INVENTORY.md'):
    path = T.parent / rel
    identities[str(path)] = sha(path)
before = json.loads((R / 'final_delivery.before.json').read_bytes())
after = json.loads((R / 'final_delivery.after.json').read_bytes())
collection = json.loads((R / 'COMPLETED_COLLECTION.json').read_bytes())
run = collection['runs'][0]
run_excerpt = {key: run[key] for key in ('run_id', 'started', 'ended', 'terminal', 'passed', 'steps', 'launch_history', 'truth_sentinel_calls', 'development_h5_opens', 'development_gets')}
failure = dict(script=str(C / 'finalize_report.py'), recorded_before_sha=before['scripts'][str(C / 'finalize_report.py')], recorded_after_sha=after['scripts'][str(C / 'finalize_report.py')], rc=after['rc'], script_set_unchanged=after['unchanged'], report_exists=(T / 'REPORT_CL286_AMENDMENT_04_REVISION_07_FINAL_20261122.md').exists(), final_manifest_exists=(R / 'FINAL_DELIVERY_MANIFEST.json').exists())
parts = [(C / 'FINALIZATION_STOP_NOTE.md').read_text(encoding='utf-8'), '\n\nSaved at: ' + datetime.now(timezone(timedelta(hours=8))).isoformat(), '\n\nFailure record:\n\n', indent(json.dumps(failure, ensure_ascii=False, indent=2)), '\n\nFirst raw stderr (unchanged):\n\n', indent((R / 'final_delivery.stderr.txt').read_text(encoding='utf-8', errors='replace')), '\n\nCompleted run evidence (saved data only):\n\n', indent(json.dumps(run_excerpt, ensure_ascii=False, indent=2))]
for name in ('LOCAL_COMPLETION_RECONCILIATION.json', 'AUDIT_PASSED.json', 'PROTECTION_AFTER_CL510.json'):
    parts.extend(['\n\n' + str(R / name) + ':\n\n', indent((R / name).read_text(encoding='utf-8'))])
parts.extend(['\n\nEvidence SHA-256:\n\n', indent(json.dumps(identities, ensure_ascii=False, indent=2)), '\n\nDestructive-command scan scope and all exact lexical matches (not claims of execution):\n\n', indent(json.dumps(scan, ensure_ascii=False, indent=2)), '\n\nReporting script SHA-256: ' + sha(__file__), '\n\nThe enclosing unchanged record_run.py saves delivery_finalization_stop.before.json and delivery_finalization_stop.after.json, including script digests and exit status. No failed validation is rerun. The original finalizer, its first outputs, prior delivered reports and candidate code remain unchanged. Stop after this delivery.\n'])
report = T / 'REPORT_CL286_AMENDMENT_04_REVISION_07_CL511_FINALIZATION_STOP.md'
with report.open('x', encoding='utf-8', newline='\n') as stream:
    stream.write(''.join(parts))
manifest = dict(report=str(report), sha256=sha(report), evidence=identities, tool_scan_sha256=sha(R / 'FINALIZATION_STOP_TOOL_SCAN.json'), raw_calls_sha256=sha(R / 'FINALIZATION_STOP_TOOL_CALLS_RAW.jsonl'), status='stopped_on_report_assembly_assertion', no_workload_retry=True)
save(R / 'FINALIZATION_STOP_MANIFEST.json', manifest)
print(json.dumps(dict(report=str(report), sha256=manifest['sha256'], status=manifest['status'], scanned_calls=len(calls), matched_calls=len(matches))))
