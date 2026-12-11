"""Reconstruct S12 exact executor interval without replaying operations."""
from pathlib import Path
import json,hashlib
O=Path(__file__).resolve().parent;T=O.parents[2];D=T/'cl286_noise_controls_execution/c849/s12_main_local_01';OLD=D/'scope/final_01'
sha=lambda b:hashlib.sha256(b).hexdigest()
oldhq=json.loads((OLD/'hq.json').read_bytes());start=oldhq['start_utc'];hqpath=Path(oldhq['source'])
hqlines=hqpath.read_bytes().splitlines(keepends=True)
final=[]
for i,b in enumerate(hqlines,1):
 x=json.loads(b);p=x.get('payload',{})
 if x.get('timestamp','')>=start and p.get('role')=='assistant' and p.get('phase')=='final_answer' and '64530a57846f621676c349b7b793d7ee2f57e234e94caf1b0ab4beed2218cfa9' in str(p):final.append((i,x['timestamp']))
assert len(final)==1,final
endline,end=final[0];result={'start':start,'end':end,'final_hq_line':endline,'streams':{},'snapshot_checks':[]};chunks=[]
extras={'tables':T/'cl286_noise_controls_execution/c849/s11_main_local_01/scope/final_01/tables.json'}
for name in ('hq','matrix','tables','remote'):
 old=json.loads((OLD/(name+'.json')).read_bytes()) if name in ('hq','matrix') else None
 source=Path(old['source']) if old else (Path(json.loads(extras[name].read_bytes())['source']) if name=='tables' else Path('C:/Users/12254/.codex/sessions/2026/12/01/rollout-2026-12-01T01-21-21-01a22d79-b7d3-7bc0-b1cf-bce7a7c7151a.jsonl'))
 raw=source.read_bytes().splitlines(keepends=True);calls={};last=0
 for n,b in enumerate(raw,1):
  x=json.loads(b);t=x.get('timestamp','');p=x.get('payload',{})
  if t>end:continue
  last=n
  if t<start or x.get('type')!='response_item':continue
  typ=p.get('type');cid=p.get('call_id')
  if typ in ('function_call','custom_tool_call'):
   calls[cid]={'line':n,'timestamp':t,'tool':p['name'],'arguments':p.get('arguments',p.get('input','')),'raw_sha256':sha(b),'returns':[]}
  elif typ in ('function_call_output','custom_tool_call_output') and cid in calls:calls[cid]['returns'].append({'line':n,'raw_sha256':sha(b),'payload':p})
 if old:
  obs={k:v for k,v in calls.items() if v['line']<=old['tail_line']}
  selected=[]
  for n,b in enumerate(raw[:old['tail_line']],1):
   x=json.loads(b)
   if x.get('timestamp','')>=start and x.get('type')=='response_item' and x.get('payload',{}).get('type') in ('function_call','custom_tool_call','function_call_output','custom_tool_call_output'):selected.append(b)
  result['snapshot_checks'].append({'stream':name,'count':len(obs),'arguments_match':set(obs)==set(old['tool_calls']) and all(v['arguments']==old['tool_calls'][k]['args'] for k,v in obs.items()),'raw_match':b''.join(selected)==(OLD/(name+'_raw.jsonl')).read_bytes()})
 result['streams'][name]={'source':str(source),'last_line':last,'prefix_sha256':sha(b''.join(raw[:last])),'calls':len(calls),'missing_returns':[v['line'] for v in calls.values() if not v['returns']],'post_snapshot':[v['line'] for v in calls.values() if old and v['line']>old['tail_line']]}
 with (O/(name+'_calls.json')).open('x',encoding='utf8') as f:json.dump(calls,f,indent=2,ensure_ascii=False)
 for c in calls.values():chunks.append(f"## {name}:{c['line']} {c['tool']} {c['timestamp']}\n```\n{c['arguments']}\n```\n")
result['calls']=sum(x['calls'] for x in result['streams'].values())
with (O/'RESULT.json').open('x',encoding='utf8') as f:json.dump(result,f,indent=2)
with (O/'ALL_ARGUMENTS.md').open('x',encoding='utf8') as f:f.write('\n'.join(chunks))
print(json.dumps(result,indent=2))
