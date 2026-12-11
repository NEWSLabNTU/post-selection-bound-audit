from pathlib import Path
import hashlib,json,time
C=Path(__file__).resolve().parent
path=C/'WORKING_STATE.json'
state=json.loads(path.read_bytes())
latest=max((C/'remote_checks').glob('light_[0-9]*.stdout.txt'),key=lambda p:p.name)
observation=json.loads(latest.read_bytes())
row=next(r for r in observation['runs'] if r['run_id']==state['current_run_id'])
state.update(updated_local=time.strftime('%Y-%m-%dT%H:%M:%S%z'),last_read_GB=row['read_GB'],
             last_phase=row['phase'],last_observation=str(latest),
             function_proof_sha256=hashlib.sha256((C/'ALL_FUNCTION_DIGESTS.json').read_bytes()).hexdigest(),
             final_candidate_checks=str(C.parent/'amendment04_revision06_clean_checks'),
             final_candidate_remote_root='/home/thsxw/cl131/cl286_rehearsal241_03',
             final_candidate_local_root='D:/Codex/r242/cl286_noise_controls_execution',
             final_candidate_staged=True,final_candidate_required_runs_started=False)
state['interruption']='Two observed SSH/banner timeouts; only recorded local controller/SSH processes stopped. No remote signal. User reported recovery; both attaches retained the original remote identity. Network/server cause not established.'
path.write_text(json.dumps(state,indent=2)+'\n',encoding='utf-8')
print(json.dumps(dict(run_id=row['run_id'],phase=row['phase'],read_GB=row['read_GB'],latest=str(latest),terminal=row['terminal'])))
