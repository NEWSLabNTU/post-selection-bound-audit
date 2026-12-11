"""Validate retained S11 pin timing and scope extracts, without executing S11 code."""
from pathlib import Path
import json,hashlib,re
OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[2]
S11=ROOT/'cl286_noise_controls_execution/c849/s11_main_local_01'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
calls={s:json.loads((OUT/f'{s}_calls.json').read_bytes()) for s in ('hq','matrix','tables')}
hq={v['line']:v for v in calls['hq'].values()}
pins=json.loads((S11/'records/PRE_RUN_PINS.json').read_bytes())
launch=json.loads((S11/'records/positive/COMMAND.json').read_bytes())
res={'pin_checks':{n:sha(S11/n)==h for n,h in pins.items()},'launch_pin_checks':{n:pins[n]==h for n,h in launch['harness_pins'].items()},'raw_extract_checks':{},'timing':[],'execution_calls':[],'post_failure_mutations':[],'opaque_communications':[]}
for n in (13773,13794,13802,13812,13817,13822,13843,13849,13859,13871):
 res['timing'].append({'hq_line':n,'timestamp':hq[n]['timestamp']})
res['ordered_pre_run_changes']=all(hq[a]['timestamp']<hq[b]['timestamp'] for a,b in zip((13773,13794,13802,13812),(13794,13802,13812,13817)))
res['pins_returned_before_run']=max(x['line'] for x in hq[13812]['returns'])<13817
for s,cc in calls.items():
 old=json.loads((S11/f'scope/final_01/{s}.json').read_bytes())
 raw=Path(old['source']).read_bytes().splitlines(keepends=True)
 ids={n for v in old['tool_calls'].values() for n in (v['line'],v.get('output_line')) if n}
 res['raw_extract_checks'][s]=(S11/f'scope/final_01/{s}_raw.jsonl').read_bytes()==b''.join(raw[n-1] for n in sorted(ids))
 for v in cc.values():
  a=v['arguments']
  if v['tool'] in ('followup_task','send_message') and 'gAAAA' in a:res['opaque_communications'].append(f"{s}:{v['line']}")
  if v['tool']=='exec' and 'exec_command' in a and re.search(r'python(?:\.exe)?[^\n]{0,200}',a,re.I):
   res['execution_calls'].append({'stream':s,'line':v['line'],'arguments_sha256':hashlib.sha256(a.encode()).hexdigest()})
  if v['timestamp']>hq[13817]['timestamp'] and 'apply_patch' in a:
   res['post_failure_mutations'].append({'stream':s,'line':v['line'],'arguments_sha256':hashlib.sha256(a.encode()).hexdigest()})
res['note']='Execution index is a candidate locator only; ALL_ARGUMENTS.md and full generated scripts were manually read. Encrypted agent message payloads cannot be semantically decoded from these records.'
(OUT/'LINEAGE_CHECKS.json').write_text(json.dumps(res,indent=2),encoding='utf8')
print(json.dumps(res,indent=2))
