"""Record the actual resume proof and current pointer after a real production update."""
import hashlib
import json
import math
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
T5=next(p for p in HERE.parents if (p/'cl131_post_seed2_tools').is_dir())
number=int(sys.argv[1])
path=HERE/f'CURRENT_RETRY_READBACK_{number}.json'
state=json.loads(path.read_bytes())
active=state['seeds'][0]
step=json.loads(active['last_step'])
assert step['epoch']==4 and step['global_step']>=5703
assert active['exit'] is None and active['end_record'] is None
assert active['binding_config_sha256']=='62db9531ad516569962af558c6aa42f1116d3b300ee781918c9e359822ffefcb'
assert active['loaded_config_sha256']==active['config_sha256']=='6d3853b21dfb8103a4d96a23c8d2ce5a49efcf84af34893549705469ee332eeb'
assert active['entry_code_sha256']['mtr_runtime.py']=='272b2b2ba1197093ecde28139e8d28e42f7f011024e0af8cc3dfa759eb995b5f'
assert any(e['kind']=='rng_restored' and e['at_completed_epoch']==3 for e in active['restored_and_archive_events'])
assert state['parent_end']['terminal_state']=='controlled_stopped' and state['parent_end']['completed_epochs']==3
assert state['parent_checkpoint']['nas_receipt_equal'] and state['parent_checkpoint']['source_bytes']==state['parent_checkpoint']['nas_bytes']
verification={'observed_utc':state['observed_utc'],'native_step':step,'resumed_from_completed_epoch':3,
 'canonical_science_binding_equal':True,'config_and_loaded_archive_code_equal':True,'native_rng_restoration_observed':True,
 '241_checkpoint_and_NAS_copy_retained':state['parent_checkpoint'],'prior_epochs_recomputed':False,
 'archive_wait_window_for_latest_checkpoint_seconds':max(7200,math.ceil(2*state['parent_checkpoint']['source_bytes']/(128*1024))+600),
 'new_publisher_first_archive_observed':any(e['kind']=='nas_archive_complete' for e in active['restored_and_archive_events']),
 'outage_simulation_run':False,'noninteractive_NAS_transport_reauthentication_confirmed':False,
 'readback':str(path),'readback_sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
(HERE/'RECOVERY_VERIFICATION.json').write_bytes((json.dumps(verification,indent=2,sort_keys=True)+'\n').encode())
reference=state['epoch3_timing']['training_span_seconds']
remaining=37-(step['batch_idx']+1)/7602
copy_reference=json.loads((HERE.parent/'ETA_FIRST_SEED.json').read_bytes())['reference_mounted_copy_seconds_each_epoch']
seconds=remaining*reference+37*copy_reference
eta={'observed_utc':state['observed_utc'],'reference_complete_epoch':3,'reference_training_seconds':reference,
 'remaining_epoch_equivalents':remaining,'remaining_NAS_publications':37,'prior_observed_NAS_copy_reference_seconds':copy_reference,
 'estimated_remaining_seconds':seconds,'estimated_finish_Taipei':(datetime.fromisoformat(state['observed_utc'])+timedelta(seconds=seconds)).astimezone(timezone(timedelta(hours=8))).isoformat(),
 'limitations':['Conditional production-rate projection, not a deadline acceptance.','Future shared load, checkpoint serialization/accounting and new full-file archive readback overhead remain unmeasured.','NAS outages and archival waiting extend this time.']}
(HERE/'FIRST_SEED_ETA.json').write_bytes((json.dumps(eta,indent=2,sort_keys=True)+'\n').encode())
pointer=T5/'cl829_mtr_formal_training_entry/exec/CURRENT_WOMD_241_NAS.json'
current=json.loads(pointer.read_bytes())
current.update(observed_utc=state['observed_utc'],server_work_root='/home/thsxw/mtr_formal_241/formal_training_nas_retry_20261205',
 server_package_root='/home/thsxw/mtr_formal_241/evo_nas_retry_20261205',server_serial_pid=state['serial_launch']['pid'],
 active_attempt=active['attempt_id'],active_training_pid=active['launch']['pid'],verified_last_step=step,
 status_script=str(HERE/'read_retry_current.sh'),status_readback=str(path),first_seed_eta_record=str(HERE/'FIRST_SEED_ETA.json'),
 nas_retry_verification=str(HERE/'RECOVERY_VERIFICATION.json'),archive_transport_limit='Application waits/reopens/resumes partial transfers. Full mount disconnection may require authenticated restoration; 241 checkpoint retained, no epoch recomputation.')
if 'a0005' not in current['historical_attempts_preserved']:current['historical_attempts_preserved'].append('a0005')
pointer.write_bytes((json.dumps(current,indent=2,ensure_ascii=False)+'\n').encode())
print(json.dumps(verification,indent=2,sort_keys=True))
print(json.dumps(eta,indent=2,sort_keys=True))
