"""One-shot GPU1 handoff requested by the owner; exits after submitting a0003."""
import hashlib
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent


def stamp():
    return datetime.now(timezone.utc).isoformat()


def save(name, value):
    with (HERE / name).open('x', encoding='utf-8') as stream:
        json.dump(value, stream, indent=2, sort_keys=True)
        stream.flush()
        os.fsync(stream.fileno())


def pair_state(item):
    proc = Path('/proc') / str(item['pid'])
    try:
        fields = (proc / 'stat').read_text().rsplit(')', 1)[1].split()
        active = int(fields[19]) == item['start_ticks'] and fields[0] != 'Z'
    except FileNotFoundError:
        active = False
    result = {'arm': item['arm'], 'pid': item['pid'], 'original_process_active': active}
    if active:
        return result
    path = Path(item['end_record_path'])
    if not path.is_file():
        raise RuntimeError(item['arm'] + ' ended without its normal completion record')
    end = json.loads(path.read_bytes())
    if not (end.get('terminal_state') == 'finished'
            and end.get('target_epochs') == item['target_epochs']
            and end.get('completed_epochs') == item['target_epochs']
            and end.get('run_id') == item['run_id']):
        raise RuntimeError(item['arm'] + ' has not reached its bound normal terminal state')
    result['normal_completion'] = end
    return result


def main():
    raw = (HERE / 'QUEUE_SPEC.json').read_bytes()
    spec = json.loads(raw)
    launcher = (HERE / 'start_a0003_gpu1.sh').read_bytes()
    if hashlib.sha256(launcher).hexdigest() != spec['start_script_sha256']:
        raise RuntimeError('The queued startup bytes differ from their binding')
    save('queue_launch.json', {'observed_utc': stamp(), 'pid': os.getpid(),
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'spec_sha256': hashlib.sha256(raw).hexdigest(),
        'start_script_sha256': spec['start_script_sha256'],
        'target_gpu_uuid': spec['gpu_uuid'], 'waiting_for': spec['pairs']})
    rc = 1
    outcome = {'state': 'not_started'}
    try:
        while True:
            states = [pair_state(item) for item in spec['pairs']]
            observation = {'observed_utc': stamp(), 'pairs': states}
            if any(item['original_process_active'] for item in states):
                observation['state'] = 'waiting_for_pair'
            else:
                text = subprocess.check_output(['nvidia-smi', '-i', spec['gpu_uuid'],
                    '--query-gpu=uuid,pci.bus_id,memory.free', '--format=csv,noheader,nounits'], text=True).strip()
                uuid, bus, free = [part.strip() for part in text.split(',')]
                if uuid != spec['gpu_uuid'] or bus != spec['gpu_bus_id']:
                    raise RuntimeError('The selected GPU identity changed')
                observation.update(gpu_uuid=uuid, gpu_bus_id=bus, gpu_free_mib=int(free))
                if int(free) >= spec['minimum_free_mib']:
                    observation['state'] = 'conditions_met'
                    save('queue_start_conditions.json', observation)
                    print('CL829_GPU1_QUEUE', json.dumps(observation, sort_keys=True), flush=True)
                    environment = dict(os.environ, CL829_GPU_WAIT_PID=str(os.getpid()))
                    rc = subprocess.run(['/usr/bin/bash', '--noprofile', '--norc', '-s'],
                        input=launcher, cwd='/home/thsxw', env=environment).returncode
                    outcome = {'state': 'launch_submitted' if rc == 0 else 'startup_failed',
                               'startup_return_code': rc}
                    break
                observation['state'] = 'waiting_for_gpu_memory'
            print('CL829_GPU1_QUEUE', json.dumps(observation, sort_keys=True), flush=True)
            time.sleep(spec['poll_seconds'])
    except BaseException as exc:
        outcome = {'state': 'queue_failed', 'error_type': type(exc).__name__, 'error': str(exc)}
        print('CL829_GPU1_QUEUE_ERROR', json.dumps(outcome, sort_keys=True), file=sys.stderr, flush=True)
    save('queue_exit.json', {**outcome, 'exit_code': rc, 'observed_utc': stamp()})
    return rc


if __name__ == '__main__':
    raise SystemExit(main())
