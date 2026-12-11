"""Record the single scope violation and exact current-chat tool calls; no retry."""
from pathlib import Path
from datetime import datetime,timezone,timedelta
import hashlib,json,re,sys,traceback
C=Path(__file__).resolve().parent;T=C.parent;R=C/'records'
def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def encoded(value):return (json.dumps(value,ensure_ascii=True,indent=2)+'\n').encode('utf-8')
def save(path,value):
    with path.open('xb') as stream:stream.write(encoded(value))
def indent(text):return '\n'.join('    '+line for line in text.splitlines())

def main():
    sources={
        T.parent/'cl534_server_first_and_three_rulings/NOTE_02_r2_SELF_RESOLVED_AND_WHERE_TO_RUN.md':'60a5cb6e65fa358902889cb0ec8019656a3e90bde565a94dc0e6de9b8329a185',
        T.parent/'cl527_check_discipline_v3/DISPATCH_CHECK_DISCIPLINE_v3.md':'e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9'
    }
    comparisons=[]
    for path,expected in sources.items():
        actual=sha(path)
        comparisons.append(dict(path=str(path),expected=expected,actual=actual,equal=actual==expected))
        assert actual==expected,comparisons[-1]
    prior_report=T/'REPORT_CL286_AMENDMENT_04_REVISION_08.md'
    prior_sha='82044d1bafe041d11e1eacfc563eb32ac70d7b6e2c031c0940c393b4be4833d0'
    assert sha(prior_report)==prior_sha
    session=Path(r'C:\Users\12254\.codex\sessions\2026\11\19\rollout-2026-11-19T18-51-17-01a1f36e-a5a2-7350-bebc-94cd46eba177.jsonl')
    raw=session.read_bytes();end=raw.rfind(b'\n')+1;raw=raw[:end]
    entries=[json.loads(line) for line in raw.splitlines()]
    boundaries=[]
    for index,entry in enumerate(entries):
        p=entry.get('payload',{})
        message=(entry.get('type')=='response_item' and p.get('type')=='message') or (entry.get('type')=='event_msg' and p.get('type') in ('agent_message','user_message'))
        if message and prior_sha in json.dumps(p):boundaries.append(index)
    assert boundaries,'previous delivered report boundary missing'
    start=boundaries[0]
    calls=[]
    for entry in entries[start:]:
        p=entry.get('payload',{})
        if entry.get('type')=='response_item' and p.get('type') in ('custom_tool_call','function_call'):
            calls.append(dict(ordinal=entry.get('ordinal'),timestamp=entry['timestamp'],name=p.get('name'),call_id=p.get('call_id'),input=p.get('input',p.get('arguments'))))
    patterns={
        'delete':r'(?i)(?<![\w])(?:rm|rmdir|Remove-Item)(?![\w])',
        'move':r'(?i)(?<![\w])(?:mv|Move-Item)(?![\w])',
        'signals':r'(?i)(?<![\w])(?:kill|pkill|killall|Stop-Process|taskkill)(?![\w])',
        'overwrite':r'(?i)\b(?:Set-Content|Out-File|Copy-Item)\b|\.write_(?:text|bytes)\s*\(|\*\*\* (?:Update|Delete) File:',
        'new script/write':r'\*\*\* Add File:.*\.(?:py|ps1)|\.open\s*\([\x27\x22](?:x|xb|w|wb)[\x27\x22]',
        'filename traversal':r'rg --files',
        'report invocation':r'record_scope_stop\.py'
    }
    matches=[]
    for call in calls:
        hit=[name for name,pattern in patterns.items() if re.search(pattern,str(call['input']))]
        if hit:matches.append(dict(categories=hit,raw_call=call))
    scan=dict(source=str(session),basis='first message containing last delivered revision08 report SHA',start_time=entries[start]['timestamp'],start_ordinal=entries[start].get('ordinal'),end_time=entries[-1]['timestamp'],end_ordinal=entries[-1].get('ordinal'),prefix_bytes=end,prefix_sha256=hashlib.sha256(raw).hexdigest(),tool_call_count=len(calls),matched_calls=len(matches),patterns=patterns,matches=matches,scope='Only this single known chat log, all tool-call inputs since prior delivery through the complete-line prefix read during this stop-report invocation; outputs/reasoning excluded. Lexical matches include report text and scanner definitions, not only executed commands. Later operations in this invocation only write exclusive new stop-report evidence and print hashes. No further tools planned before delivery.')
    report=T/'REPORT_CL286_NOTE02_R2_SCOPE_STOP_20261123.md'
    note=C/'SCOPE_STOP_NOTE.md'
    body=note.read_text(encoding='utf-8')+'\n\nRecorded at '+datetime.now(timezone(timedelta(hours=8))).isoformat()+'\n\nTwo authority digest comparisons:\n\n'+indent(json.dumps(comparisons,ensure_ascii=False,indent=2))+'\n\nPrior delivered revision08 report SHA-256, unchanged: '+sha(prior_report)+'\n\nReporting script SHA-256: '+sha(__file__)+'\n\nScope-note SHA-256: '+sha(note)+'\n\nTool-call scan and exact raw matches:\n\n'+indent(json.dumps(scan,ensure_ascii=False,indent=2))+'\n\nAll raw inputs are also preserved in records/TOOL_CALLS_RAW.jsonl. The enclosing script records its before/after SHA and stdout/stderr under records. Stopped for review; no search retry.\n'
    artifacts={R/'AUTHORITY_DIGESTS.json':encoded(comparisons),R/'TOOL_CALL_SCAN.json':encoded(scan),R/'TOOL_CALLS_RAW.jsonl':''.join(json.dumps(call,ensure_ascii=True)+'\n' for call in calls).encode('utf-8'),report:body.encode('utf-8')}
    manifest=dict(report=str(report),sha256=hashlib.sha256(artifacts[report]).hexdigest(),status='stopped_on_recursive_filename_search_outside_named_scope',scope_violation_commands=1,other_task_paths_displayed=13,server_connected=False,report_script_sha256=sha(__file__),prior_report_sha256=sha(prior_report),scan_sha256=hashlib.sha256(artifacts[R/'TOOL_CALL_SCAN.json']).hexdigest())
    artifacts[R/'STOP_MANIFEST.json']=encoded(manifest)
    for path in artifacts:assert not path.exists(),str(path)
    for path,data in artifacts.items():
        with path.open('xb') as stream:stream.write(data)
    print(json.dumps(dict(report=str(report),sha256=sha(report),status=manifest['status'],scanned_tool_calls=len(calls))))

if __name__=='__main__':
    R.mkdir(exist_ok=False)
    before={str(path):sha(path) for path in (Path(__file__),C/'SCOPE_STOP_NOTE.md')}
    save(R/'delivery.before.json',dict(files=before))
    rc=1
    with (R/'delivery.stdout.txt').open('x',encoding='utf-8') as out,(R/'delivery.stderr.txt').open('x',encoding='utf-8') as err:
        old_out,old_err=sys.stdout,sys.stderr
        sys.stdout,sys.stderr=out,err
        try:
            main();rc=0
        except BaseException:
            traceback.print_exc()
        finally:
            sys.stdout,sys.stderr=old_out,old_err
    after={path:sha(path) for path in before}
    save(R/'delivery.after.json',dict(rc=rc,files=after,unchanged=before==after))
    print(json.dumps(dict(rc=rc,scripts_unchanged=before==after)))
    print((R/('delivery.stdout.txt' if rc==0 else 'delivery.stderr.txt')).read_text(encoding='utf-8'))
    if rc or before!=after:raise SystemExit(rc or 2)
