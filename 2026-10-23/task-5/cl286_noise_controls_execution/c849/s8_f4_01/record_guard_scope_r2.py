"""Preserve this branch's S8 guard diff, rollout metadata and original preview error."""
from pathlib import Path
import difflib
import hashlib
import json

root=Path(__file__).resolve().parent
records=root/'records'
old=root.parent/'s7_f4_01/f4_guard.py'
new=root/'f4_guard.py'
if False:  # already written by v1; retained original
    f.writelines(difflib.diff_bytes(difflib.unified_diff,old.read_bytes().splitlines(True),
                                    new.read_bytes().splitlines(True),b'S7/f4_guard.py',b'S8/f4_guard.py'))
log=Path('C:/Users/12254/.codex/sessions/2026/12/01/rollout-2026-12-01T01-21-26-01a22d79-cc29-75a1-ba68-f33dba416cfc.jsonl')
calls={}
preview=None
with log.open('rb') as stream:
    for n,raw in enumerate(stream,1):
        event=json.loads(raw)
        if event.get('type')!='response_item':
            continue
        payload=event['payload']
        key=payload.get('call_id')
        if payload.get('type') in ('function_call','custom_tool_call'):
            args=payload.get('input',payload.get('arguments',''))
            if calls or 'S8 空设备和保护路径' in args:
                calls[key]=dict(line=n,tool=payload['name'],arguments=args)
                if "F4a.stderr.txt' -Tail 22" in args:
                    preview=key
        elif payload.get('type') in ('function_call_output','custom_tool_call_output') and key in calls:
            result=payload.get('output','')
            if not isinstance(result,str): result=json.dumps(result,ensure_ascii=False)
            calls[key].update(output_line=n,output_sha256=hashlib.sha256(result.encode()).hexdigest())
            if key==preview:
                with (records/'GUARD_PREPARATION_RAW_OUTPUT.txt').open('x',encoding='utf-8') as f:
                    f.write(result)
with (records/'GUARD_BRANCH_TOOL_SCOPE.json').open('x',encoding='utf-8') as f:
    json.dump(dict(source=str(log),calls=calls,through='this scan'),f,ensure_ascii=False,indent=2)

