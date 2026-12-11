"""Read-only reconstruction of the exact S11 interval; never replay commands."""
from pathlib import Path
import json,hashlib,collections
ROOT=Path(__file__).resolve().parents[3]
OLD=ROOT/'cl286_noise_controls_execution/c849/s11_main_local_01/scope/final_01'
OUT=Path(__file__).resolve().parent
START='2026-12-01T18:05:40.513Z'
END='2026-12-01T18:17:21.033Z'
sha=lambda b:hashlib.sha256(b).hexdigest()
result={'start':START,'end':END,'streams':{},'snapshot_checks':[]}
rows=[]
for name in ('hq','matrix','tables','remote'):
 old=json.loads((OLD/f'{name}.json').read_bytes()) if name!='remote' else None
 source=Path(old['source']) if old else Path('C:/Users/12254/.codex/sessions/2026/12/01/rollout-2026-12-01T01-21-21-01a22d79-b7d3-7bc0-b1cf-bce7a7c7151a.jsonl')
 raw=source.read_bytes().splitlines(keepends=True);calls={};last=0
 for n,line in enumerate(raw,1):
  x=json.loads(line);t=x.get('timestamp','');p=x.get('payload',{})
  if t>END:continue
  last=n
  if t<START or x.get('type')!='response_item':continue
  typ=p.get('type');cid=p.get('call_id')
  if typ in ('function_call','custom_tool_call'):
   calls[cid]={'line':n,'timestamp':t,'tool':p['name'],'arguments':p.get('arguments',p.get('input','')),'raw_sha256':sha(line),'returns':[]}
  elif typ in ('function_call_output','custom_tool_call_output') and cid in calls:
   calls[cid]['returns'].append({'line':n,'raw_sha256':sha(line),'payload':p})
 if old:
  observed={k:v for k,v in calls.items() if v['line']<=old['tail_line']}
  result['snapshot_checks'].append({'stream':name,'count':len(observed),'arguments_match':set(observed)==set(old['tool_calls']) and all(v['arguments']==old['tool_calls'][k]['args'] for k,v in observed.items())})
 result['streams'][name]={'source':str(source),'last_line':last,'prefix_sha256':sha(b''.join(raw[:last])),'calls':len(calls),'post_snapshot':[v['line'] for v in calls.values() if old and v['line']>old['tail_line']],'missing_returns':[v['line'] for v in calls.values() if not v['returns']]}
 (OUT/f'{name}_calls.json').write_text(json.dumps(calls,ensure_ascii=False,indent=2),encoding='utf8')
 for cid,v in calls.items():
  rows.append(f"## {name}:{v['line']} {v['tool']} {v['timestamp']}\n```\n{v['arguments']}\n```\n")
result['total_calls']=sum(v['calls'] for v in result['streams'].values())
(OUT/'ALL_ARGUMENTS.md').write_text('\n'.join(rows),encoding='utf8')
(OUT/'RESULT.json').write_text(json.dumps(result,indent=2),encoding='utf8')
print(json.dumps(result,indent=2))
