"""Independent bounded raw-rollout reconstruction; no execution of recorded commands."""
from pathlib import Path
import json,hashlib,re,collections
ROOT=Path(__file__).resolve().parents[2]
OLD=ROOT/'s10_dispatch/local_records'
OUT=Path(__file__).resolve().parent
START='2026-12-01T16:38:00Z'
END='2026-12-01T17:43:47.783Z'
def sha(b):return hashlib.sha256(b).hexdigest()
result={'streams':{},'snapshot_checks':[],'extract_checks':[]}
allcalls={}
for name in ('hq','remote','matrix','tables'):
 old=json.loads((OLD/'final_02'/f'{name}.json').read_bytes()); start=old['start_utc'];source=Path(old['source'])
 raw=source.read_bytes().splitlines(keepends=True);calls={};last=0
 for n,line in enumerate(raw,1):
  x=json.loads(line);t=x.get('timestamp','');p=x.get('payload',{})
  if t>END:continue
  last=n
  if t<start or x.get('type')!='response_item':continue
  typ=p.get('type');cid=p.get('call_id')
  if typ in ('function_call','custom_tool_call'):
   args=p.get('arguments',p.get('input',''))
   calls[cid]={'line':n,'timestamp':t,'tool':p['name'],'arguments':args,'raw_sha256':sha(line),'returns':[]}
  elif typ in ('function_call_output','custom_tool_call_output') and cid in calls:
   calls[cid]['returns'].append({'line':n,'raw_sha256':sha(line),'payload':p})
 allcalls[name]=calls
 for snapshot in ('final_01','final_02'):
  prior=json.loads((OLD/snapshot/f'{name}.json').read_bytes())
  observed={k:v for k,v in calls.items() if v['line']<=prior['tail_line']}
  equal=set(observed)==set(prior['tool_calls']) and all(v['arguments']==prior['tool_calls'][k]['args'] for k,v in observed.items())
  result['snapshot_checks'].append({'stream':name,'snapshot':snapshot,'expected':len(prior['tool_calls']),'observed':len(observed),'arguments_match':equal})
 result['streams'][name]={'source':str(source),'start_utc':start,'end_utc':END,'last_line':last,'prefix_sha256':sha(b''.join(raw[:last])),'calls':len(calls),'after_final02':[v['line'] for v in calls.values() if v['line']>old['tail_line']], 'tool_counts':dict(collections.Counter(v['tool'] for v in calls.values())),'missing_returns':[v['line'] for v in calls.values() if not v['returns']]}
 (OUT/f'{name}_calls.json').write_text(json.dumps(calls,ensure_ascii=False,indent=2),encoding='utf8')
 if name=='hq':
  for row in json.loads((OLD/'final_02/EXTRACT_INDEX.json').read_bytes()):
   result['extract_checks'].append({'line':row['original_line'],'match':sha(raw[row['original_line']-1])==row['sha256'] and raw[row['original_line']-1]==(OLD/'final_02'/row['file']).read_bytes()})
result['total_calls']=sum(v['calls'] for v in result['streams'].values())
result['snapshot_total']=sum(x['observed'] for x in result['snapshot_checks'] if x['snapshot']=='final_02')
result['snapshot_delta']=result['snapshot_total']-sum(x['observed'] for x in result['snapshot_checks'] if x['snapshot']=='final_01')
result['post_cutoff_calls']=result['total_calls']-result['snapshot_total']
# Store all execution-bearing arguments in full; no regex silently drops dynamic calls.
rows=[]
for name,calls in allcalls.items():
 for cid,v in calls.items():
  a=v['arguments']
  if 'tools.exec_command' in a or 'tools.apply_patch' in a:
   rows.append(f"## {name}:{v['line']} {cid}\n```javascript\n{a}\n```\n")
(OUT/'EXECUTION_ARGUMENTS.md').write_text('\n'.join(rows),encoding='utf8')
result['all_snapshot_matches']=all(x['arguments_match'] for x in result['snapshot_checks'])
result['all_extract_matches']=all(x['match'] for x in result['extract_checks'])
(OUT/'RESULT.json').write_text(json.dumps(result,indent=2),encoding='utf8')
print(json.dumps(result,indent=2))
