import json,sys
from datetime import datetime,timedelta,timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
T5=next(p for p in HERE.parents if (p/'cl131_post_seed2_tools').is_dir())
n=int(sys.argv[1]);readback=HERE/f'RECOVERY_READBACK_{n}.json';v=json.loads(readback.read_bytes())
assert v['all_entry_code_unchanged'] and v['config_and_canonical_binding_equal']
assert v['native_end'] is None and v['serial_exit'] is None
assert v['last_step']['epoch']==4 and v['last_step']['global_step']>5703
assert v['runtime_tmpdir']==['/home/thsxw/mtr_formal_241/fr8/s20261006/tmp']
old_eta=json.loads((HERE.parents[1]/'FIRST_SEED_ETA.json').read_bytes())
remaining=37-(v['last_step']['batch_idx']+1)/7602
seconds=remaining*old_eta['reference_training_seconds']+37*old_eta['prior_observed_NAS_copy_reference_seconds']
eta={'observed_utc':v['observed_utc'],'reference_complete_epoch':3,'reference_training_seconds':old_eta['reference_training_seconds'],
 'remaining_epoch_equivalents':remaining,'remaining_reference_seconds':seconds,
 'estimated_finish_Taipei':(datetime.fromisoformat(v['observed_utc'])+timedelta(seconds=seconds)).astimezone(timezone(timedelta(hours=8))).isoformat(),
 'known_interruption':'a0006 lost incomplete epoch 4 at microbatch 7400/7602; a0007 startup adapter failure had zero updates; elapsed time is retained in this observed-time anchor.',
 'limitations':['Recent complete-epoch production-rate projection, not deadline acceptance.','Future NAS waiting, shared load and checkpoint publication overhead remain uncertain.','The original CUDA timeout root cause remains unconfirmed.']}
(HERE/'FIRST_SEED_ETA.json').write_bytes((json.dumps(eta,indent=2,sort_keys=True)+'\n').encode())
p=T5/'cl829_mtr_formal_training_entry/exec/CURRENT_WOMD_241_NAS.json';current=json.loads(p.read_bytes())
current.update(observed_utc=v['observed_utc'],status='running_after_cuda_recovery',server_work_root='/home/thsxw/mtr_formal_241/fr8',
 server_package_root='/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery8',server_serial_pid=v['serial_launch']['pid'],
 active_attempt='cl829-mtr-womd-s20261006-a0008',active_training_pid=v['launch']['pid'],verified_last_step=v['last_step'],last_complete_epoch=3,
 status_script=str(HERE/'read_current.sh'),status_readback=str(readback),first_seed_eta_record=str(HERE/'FIRST_SEED_ETA.json'),first_seed_eta_stale=False,
 cuda_recovery_readback=str(readback),cuda_root_cause='unconfirmed; CUDA launch timeout reported before NAS archival',
 own_startup_fault='a0007 AF_UNIX path too long, zero updates; corrected private runtime root to fr8')
for attempt in ('a0006','a0007'):
    if attempt not in current['historical_attempts_preserved']:current['historical_attempts_preserved'].append(attempt)
p.write_bytes((json.dumps(current,indent=2,ensure_ascii=False)+'\n').encode())
print(json.dumps({'observed_utc':v['observed_utc'],'last_step':v['last_step'],'runtime_tmpdir':v['runtime_tmpdir'],'ETA':eta},indent=2,sort_keys=True))
