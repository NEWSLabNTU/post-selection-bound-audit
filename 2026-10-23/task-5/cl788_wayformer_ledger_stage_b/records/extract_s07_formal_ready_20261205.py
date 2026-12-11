"""Extract same-seed usable formal references from the single stored target readback."""
from pathlib import Path
from hashlib import sha256
import json

task=Path(__file__).resolve().parents[1]
rawpath=task/'records/S07_STATUS_ETA_20261205_02_RAW.txt'
raw=rawpath.read_bytes()
if sha256(raw).hexdigest()!='1d24b357460ff69627c886ab8361b4b076381a12be00ba3acd0e645ac036c583':raise ValueError('saved target readback differs')
lines=raw.decode('utf-16' if raw.startswith((b'\xff\xfe',b'\xfe\xff')) else 'utf-8-sig').splitlines()
def event(tag):
    rows=[json.loads(s.split(' ',1)[1]) for s in lines if s.startswith(tag+' ')]
    if len(rows)!=1:raise ValueError('ambiguous source event: '+tag)
    return rows[0]
status=event('CL788_S07_SCOPE_PROGRESS');eta=event('CL788_S07_STATUS_ETA')
records=status['records'];ready=records['S07_FORMAL_READY.json'];step=records['formal.step.json'];complete=records['formal/COMPLETE.json']['record']
actual_index=records['formal/INDEX.json'];actual_header=records['formal/HEADER.json'];final=records['final_checkpoint.json']
assert ready['seed']==step['seed']==final['seed']==20261007
assert step['status']=='completed' and step['rc']==0 and step['gpu']['status']=='pass'
assert actual_index['sha256']==ready['formal']['sha256']==step['ledger']['sha256']==complete['ledger_sha256']
assert actual_header['sha256']==ready['header']['sha256'] and ready['card']==step['gpu']['card']
assert complete['windows']==2915 and complete['actions']==step['gpu']['actions']==2563170
pairpath=task.parent/'cl858_handoff_wayformer_review_4/wayformer_posttraining/PAIR_INPUT_BINDINGS.json';pairraw=pairpath.read_bytes()
if sha256(pairraw).hexdigest()!='c0d18ea83d2421f579cf30f270bf1137475fe74cdc74a61592b22d7d6170bdcb':raise ValueError('same-seed binding differs')
pair=json.loads(pairraw)['seeds']['20261007']
assert (final['path'],final['sha256'])==(pair['checkpoint_142']['path'],pair['checkpoint_142']['sha256'])
out=dict(schema='cl788-s07-formal-available-readback-v1',observed_at=status['at'],scope='formal ledger available; certificate/comparison/access pending',
 source_readback=dict(path=str(rawpath),sha256=sha256(raw).hexdigest(),ssh_call=2131),
 seed=20261007,checkpoint=pair['checkpoint_142'],training_config_sha256=pair['training_config_sha256'],
 formal_index=dict(path=actual_index['path'],sha256=actual_index['sha256'],bytes=actual_index['bytes']),
 formal_header=actual_header,formal_complete=records['formal/COMPLETE.json'],formal_step=step,
 formal_ready_target_path='/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/S07_FORMAL_READY.json',
 formal_ready_target_contents=ready,certificate_state=eta['certificate_attempts'],certificate_index=None,packing=None,disposition=None,
 cross_checks='Actual formal INDEX hash equals ready/step/COMPLETE binding; HEADER and device match; completed windows/actions match; checkpoint matches seed07 input binding.',
 note='This is an extracted readback snapshot. It is not a byte-copy of the target ready file and does not grant later scoring/truth access.')
target=task/'records/S07_FORMAL_AVAILABLE_BINDINGS_20261205.json'
with target.open('x',encoding='utf-8',newline='\n') as f:json.dump(out,f,sort_keys=True,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps(dict(output=str(target),sha256=sha256(target.read_bytes()).hexdigest(),formal_index=out['formal_index'],formal_complete=complete,formal_wall_actions_per_second=2563170/step['gpu']['wall_seconds']),sort_keys=True))
