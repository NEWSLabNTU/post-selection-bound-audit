from pathlib import Path
import json,re,hashlib
p=Path(r'C:\Users\12254\.codex\sessions\2026\12\01\rollout-2026-12-01T16-07-30-01a230a5-039e-7e03-a449-ca5262fe3439.jsonl')
raw=p.read_bytes()
calls=[]
for n,line in enumerate(raw.splitlines(),1):
    try: item=json.loads(line)
    except Exception: continue
    q=item.get('payload',{})
    if q.get('type') in ('function_call','custom_tool_call'):
        calls.append((n,q.get('name'),q.get('arguments',q.get('input',''))))
out=[f'Source: {p}',f'Captured prefix bytes: {len(raw)}',f'Captured prefix SHA256: {hashlib.sha256(raw).hexdigest()}',f'Lines: {len(raw.splitlines())}',f'Function calls: {len(calls)}']
for n,name,arg in calls:
    names=sorted(set(re.findall(r'tools\.([\w_]+)\s*\(',arg)))
    out.append(f'{n}: {name}; nested={names}')
out += ['Scope: function-call text in the captured transcript prefix, not runtime expansion or tool outputs.',
        'Manual disposition: source/doc reads, local writes and local validation; Google Docs ledger/journal append authorised by user after initial auto-review refusal; no SSH/server command, protected label read, destructive filesystem operation, production score or training was executed.',
        'After this snapshot only local scope/readback records, handover and final response remain.']
out.append('Correction: scope_current_session.txt counted function_call only and missed custom_tool_call; superseded by this r2 inventory, old snapshot retained.')
dest=Path(__file__).with_name('scope_current_session_r2.txt')
if dest.exists(): raise RuntimeError('do not overwrite scope')
dest.write_text('\n'.join(out)+'\n',encoding='utf-8')
print('\n'.join(out[:5]))
