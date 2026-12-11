"""CL510-authorized fresh tool-call scan plus stop report; no inventory retry."""
from pathlib import Path
from datetime import datetime
import hashlib,json,re
from ops import C,P,T,R,sha,save
session=Path(r'C:\Users\12254\.codex\sessions\2026\11\19\rollout-2026-11-19T18-51-17-01a1f36e-a5a2-7350-bebc-94cd46eba177.jsonl')
marker='18cdc491b548ec655154bb78adbacf20df7ae63d339db6662f5b908118cfe957'
raw=session.read_bytes();end=raw.rfind(b'\n')+1;raw=raw[:end]
entries=[json.loads(line) for line in raw.splitlines()]
fallback=datetime.fromisoformat('2026-11-22T20:30:00+08:00').timestamp()
def epoch(e):return datetime.fromisoformat(e['timestamp'].replace('Z','+00:00')).timestamp()
boundaries=[]
for index,e in enumerate(entries):
    p=e.get('payload',{})
    is_message=(e.get('type')=='response_item' and p.get('type')=='message') or (e.get('type')=='event_msg' and p.get('type') in ('agent_message','user_message'))
    if is_message and marker in json.dumps(p) and epoch(e)>=fallback:boundaries.append(index)
if boundaries:
    start=boundaries[0];basis='first message containing the authorized digest at or after 20:30+08'
else:
    start=next(i for i,e in enumerate(entries) if epoch(e)>=fallback);basis='authorized time fallback: 2026-11-22T20:30:00+08:00'
calls=[]
for e in entries[start:]:
    p=e.get('payload',{})
    if e.get('type')=='response_item' and p.get('type') in ('custom_tool_call','function_call'):
        calls.append(dict(ordinal=e.get('ordinal'),timestamp=e['timestamp'],name=p.get('name'),call_id=p.get('call_id'),input=p.get('input',p.get('arguments'))))
patterns={
 'delete':r'(?i)(?<![\w])(?:rm|rmdir|Remove-Item)(?![\w])',
 'move':r'(?i)(?<![\w])(?:mv|Move-Item)(?![\w])',
 'signals':r'(?i)(?<![\w])(?:kill|pkill|killall|Stop-Process|taskkill)(?![\w])',
 'potential_overwrite':r'(?i)\b(?:Set-Content|Out-File|Copy-Item)\b|\.write_(?:text|bytes)\s*\(|\.open\s*\([\x27\x22](?:w|wb)[\x27\x22]|\*\*\* (?:Update|Delete) File:',
 'new_script':r'\*\*\* Add File:.*\.(?:py|ps1)'}
matches=[]
for call in calls:
    hit=[key for key,pattern in patterns.items() if re.search(pattern,str(call['input']))]
    if hit:matches.append(dict(categories=hit,raw_call=call))
scan=dict(source=str(session),basis=basis,start_timestamp=entries[start]['timestamp'],start_ordinal=entries[start].get('ordinal'),end_timestamp=entries[-1]['timestamp'],end_ordinal=entries[-1].get('ordinal'),prefix_bytes=end,prefix_sha256=hashlib.sha256(raw).hexdigest(),tool_call_count=len(calls),matched_calls=len(matches),patterns=patterns,matches=matches,scope='All recorded tool inputs, including nested tools inside exec; excludes outputs and reasoning. Lexical matches include quoted code and scanner definitions. This delivery invocation is included; subsequent operations in it only create new report/records.')
save(R/'CL510_TOOL_SCAN.json',scan)
with (R/'CL510_TOOL_CALLS_RAW.jsonl').open('x',encoding='utf-8') as stream:
    for call in calls:stream.write(json.dumps(call,ensure_ascii=True)+'\n')
rows=[json.loads(line) for line in (R/'precheck_cl510.stdout.txt').read_text(encoding='utf-8').splitlines() if line.strip()]
before=json.loads((R/'precheck_cl510.before.json').read_bytes());after=json.loads((R/'precheck_cl510.after.json').read_bytes())
report=T/'REPORT_CL286_AMENDMENT_04_REVISION_07_CL510_STOP.md'
parts=[(C/'STOP_TEMPLATE.md').read_text(encoding='utf-8'),'\nActual comparisons: '+str(len(rows))+'; equal: '+str(sum(row['match'] for row in rows))+'.\n',json.dumps(rows,ensure_ascii=False,indent=2),'\nScript SHA-256 before/after:\n',json.dumps(dict(before=before,after=after),ensure_ascii=False,indent=2),'\nRaw inventory refusal:\n',(R/'inventory.stdout.txt').read_text(encoding='utf-8-sig',errors='replace'),(R/'inventory.stderr.txt').read_text(encoding='utf-8-sig',errors='replace'),'\nDestructive-command scan scope:\n',json.dumps({k:v for k,v in scan.items() if k!='matches'},ensure_ascii=False,indent=2),'\nExact matched tool-call inputs follow. Matches are not claims of execution: proposed SCP/mkdir/remote checks were not reached. New script/report/record creation is separately identifiable; no workload resume or signals were issued. No previous delivered file was intentionally updated. Pattern words inside report/scanner source are not executed deletion commands.\n',json.dumps(matches,ensure_ascii=False,indent=2),'\nReporting script SHA-256: ',sha(__file__),'\nThe enclosing record_run.py records script digests in records/delivery_cl510.before.json and delivery_cl510.after.json. No further tool calls are planned before delivery.\n']
with report.open('x',encoding='utf-8',newline='\n') as f:f.write(''.join(parts))
save(R/'CL510_STOP_MANIFEST.json',dict(report=str(report),sha256=sha(report),evidence={p.name:sha(p) for p in sorted(R.iterdir()) if p.is_file() and not p.name.startswith('delivery_cl510.')}))
print(json.dumps(dict(report=str(report),sha256=sha(report),comparisons=len(rows),scan_basis=basis,scanned_calls=len(calls),matched_calls=len(matches))))
