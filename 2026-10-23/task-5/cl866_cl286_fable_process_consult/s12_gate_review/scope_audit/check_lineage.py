"""Check pre-run ordering and exact pin and launch identities; no S12 execution."""
from pathlib import Path
import json,hashlib
O=Path(__file__).resolve().parent;D=O.parents[2]/'cl286_noise_controls_execution/c849/s12_main_local_01'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
calls={s:json.loads((O/(s+'_calls.json')).read_bytes()) for s in ('hq','matrix')};hq={v['line']:v for v in calls['hq'].values()}
pins=json.loads((D/'records/PRE_RUN_PINS.json').read_bytes())
out={'pins':{n:sha(D/n)==h for n,h in pins.items()},'launch_pins':{},'timing':[],'opaque_messages':[],'post_integrated_patches':[],'preflight_exit':{},'pre_run_return_before_launch':max(v['line'] for v in hq[14149]['returns'])<14156}
for n in (14030,14038,14049,14071,14081,14093,14134,14143,14149,14156,14185,14215,14224,14230):out['timing'].append(dict(hq_line=n,timestamp=hq[n]['timestamp']))
for mode in ('positive','named_import','forbidden_access','helper_failure','publication','stalled_child'):
 cmd=json.loads((D/'records'/mode/'COMMAND.json').read_bytes());out['launch_pins'][mode]={n:h==pins[n]==sha(D/n) for n,h in cmd['harness_pins'].items()}
for f in ('PREFLIGHT','PREFLIGHT_r2','RUN'):out['preflight_exit'][f]=(D/'records'/(f+'.exit.txt')).read_text(encoding='utf-8-sig').strip()
chunks=[]
for s,cc in calls.items():
 for v in cc.values():
  a=v['arguments']
  if v['tool'] in ('followup_task','send_message') and 'gAAAA' in a:
   out['opaque_messages'].append(s+':'+str(v['line']));a='Encrypted communication payload; target visible in original call.'
  if v['timestamp']>hq[14156]['timestamp'] and 'apply_patch' in a:out['post_integrated_patches'].append(s+':'+str(v['line']))
  chunks.append(f"## {s}:{v['line']} {v['tool']}\n{a}\n")
with (O/'LINEAGE_CHECKS.json').open('x',encoding='utf8') as f:json.dump(out,f,indent=2)
with (O/'READABLE_ARGUMENTS.md').open('x',encoding='utf8') as f:f.write('\n'.join(chunks))
print(json.dumps(out,indent=2))
