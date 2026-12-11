from pathlib import Path
import json,hashlib,re,sys
D=Path(__file__).resolve().parent
source=Path('C:/Users/12254/.codex/sessions/2026/11/24/rollout-2026-11-24T18-17-28-01a20be8-89b2-7193-bcf0-693a18d388ca_01a20d0f-7cae-7722-825b-57295984723b.jsonl')
lines=source.read_text(encoding='utf-8').splitlines()
start=None;records=[]
for number,line in enumerate(lines,1):
 obj=json.loads(line);p=obj.get('payload',{})
 if start is None and obj.get('type')=='response_item' and p.get('type') in ('function_call','custom_tool_call') and '核对 S5 并接续本地回归' in str(p):start=number
 if start is not None and obj.get('type')=='response_item' and p.get('type') in ('function_call','custom_tool_call','function_call_output','custom_tool_call_output'):
  records.append(dict(line=number,timestamp=obj.get('timestamp'),payload=p))
if start is None:raise SystemExit('exact S5 start marker absent')
dest=D/('scope_'+sys.argv[1]);dest.mkdir()
(dest/'tool_records.json').write_text(json.dumps(records,indent=2,ensure_ascii=False),encoding='utf-8')
calls=[r for r in records if r['payload']['type'] in ('function_call','custom_tool_call')]
flags=[]
for r in calls:
 p=r['payload'];code=str(p.get('arguments',p.get('input','')))
 hits=[x for x in ['ssh','Remove-Item','rm -','rmdir','Stop-Process','kill ','git push','FORBID'] if x.lower() in code.lower()]
 if hits:flags.append(dict(line=r['line'],call_id=p.get('call_id'),hits=hits,note='Lexical flags, not executable-action findings; source strings and citations included. Inspect tool_records for context.'))
(dest/'lexical_flags.json').write_text(json.dumps(flags,indent=2),encoding='utf-8')
summary=dict(source=str(source),start_line=start,end_line=len(lines),direct_calls=len(calls),returns=len(records)-len(calls),flags=len(flags),scope='Main-session direct tool requests and returns since exact S5 start marker; excludes agent sidechain, future report/gate calls, dynamic subprocess IO not recorded by direct tools. Suite observations and separate agent scan supply additional evidence. This is not a complete OS-level file audit.')
(dest/'summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
print(json.dumps(summary))
