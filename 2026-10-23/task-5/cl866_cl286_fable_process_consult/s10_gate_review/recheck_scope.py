"""Independently rederive delegated recorded-call claims, without running recorded commands."""
from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parent;S=R/'scope_audit';O=R.parent/'s10_dispatch/local_records'
rows=[]
def check(n,a,e):rows.append(dict(name=n,observed=a,expected=e,match=a==e))
sha=lambda b:hashlib.sha256(b).hexdigest()
result=json.loads((S/'RESULT.json').read_bytes());total=0;polls=[]
for name,meta in result['streams'].items():
 raw=Path(meta['source']).read_bytes().splitlines(keepends=True);cut=meta['last_line'];check(name+' prefix',sha(b''.join(raw[:cut])),meta['prefix_sha256'])
 calls={}
 for n,line in enumerate(raw[:cut],1):
  d=json.loads(line);p=d.get('payload',{});cid=p.get('call_id')
  if d.get('timestamp','')<meta['start_utc'] or d['type']!='response_item':continue
  if p.get('type') in ('function_call','custom_tool_call'):
   calls[cid]=dict(line=n,tool=p['name'],arguments=p.get('arguments',p.get('input','')),returns=[])
  elif p.get('type') in ('function_call_output','custom_tool_call_output') and cid in calls:calls[cid]['returns'].append(dict(line=n,payload=p))
 saved=json.loads((S/(name+'_calls.json')).read_bytes());check(name+' IDs',sorted(calls),sorted(saved))
 for cid,v in calls.items():
  check(name+':'+str(v['line']),v,{k:saved[cid][k] for k in ('line','tool','arguments')}|{'returns':[{'line':x['line'],'payload':x['payload']} for x in saved[cid]['returns']]})
  if 'tools.write_stdin' in v['arguments']:polls.append(v['arguments'])
 check(name+' count',len(calls),meta['calls']);total+=len(calls)
 for snap in ('final_01','final_02'):
  old=json.loads((O/snap/(name+'.json')).read_bytes());match=True
  for cid,v in old['tool_calls'].items():
   match &= calls[cid]['arguments']==v['args']
   if 'output_line' in v:
    p=json.loads(raw[v['output_line']-1])['payload'];body=p.get('output','');body=body if isinstance(body,str) else json.dumps(body,ensure_ascii=False)
    match &= sha(body.encode())==v['output_sha']
  check(name+snap+' args/returns',match,True)
check('calls',total,223)
out=dict(passed=all(x['match'] for x in rows),checks=rows,poll_call_count=len(polls))
with (R/'SCOPE_RECHECK.json').open('x',encoding='utf8') as f:json.dump(out,f,ensure_ascii=False,indent=2)
print(json.dumps(dict(passed=out['passed'],checks=len(rows),total=total,failed=[x['name'] for x in rows if not x['match']])))
