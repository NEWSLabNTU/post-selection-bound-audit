"""CL470: bounded metadata observer and explicitly authorized live ionice change.

Prefix MODE='adjust' or MODE='sample' before executing over existing native SSH.
No workload source/configuration writes, process signals, or payload reads.
"""
import json
import os
from pathlib import Path
import subprocess
import time

RUN = '20261120T181959-1795169999241916000'
ROOT = Path('/home/thsxw/cl131/cl286_rehearsal241_02')
DIRECTORY = ROOT / 'preflight_runs' / RUN
EXPECTED = dict(pid=347998, uid=1000090, start_ticks='553451564',
                session=347998, boot_id='f109deb2-a488-4e80-afaa-480cf6c65d59')
result = dict(mode=MODE, run_id=RUN, started_epoch=time.time(), events=[], changes=[])


def command(argv):
    completed = subprocess.run(argv, capture_output=True, text=True, timeout=45)
    item = dict(argv=argv, rc=completed.returncode, stdout=completed.stdout,
                stderr=completed.stderr, at=time.time())
    if completed.returncode:
        result['failed_command'] = item
        raise RuntimeError('command failed: ' + repr(argv))
    return item


def identity(pid, tid=None):
    proc = Path('/proc', str(pid))
    task = proc if tid is None else proc / 'task' / str(tid)
    row = (task / 'stat').read_text().rsplit(')', 1)[1].split()
    return dict(pid=pid, tid=pid if tid is None else tid, uid=task.stat().st_uid,
                parent_pid=int(row[1]), session=int(row[3]), state=row[0],
                start_ticks=row[19], nice=int(row[16]),
                boot_id=Path('/proc/sys/kernel/random/boot_id').read_text().strip())


def check_original():
    launch = json.loads((DIRECTORY / 'launch.json').read_bytes())
    actual = identity(EXPECTED['pid'])
    assert all(actual[k] == v and launch[k] == v for k, v in EXPECTED.items()), 'original process identity mismatch'
    assert launch['run_id'] == RUN and launch['generation'] == 1, 'run/generation mismatch'
    assert actual['state'] != 'Z', 'original worker is zombie'
    return actual


def targets():
    check_original()
    pending = [EXPECTED['pid']]
    seen = set()
    found = {}
    while pending:
        pid = pending.pop()
        if pid in seen:
            continue
        seen.add(pid)
        process = identity(pid)
        assert process['uid'] == EXPECTED['uid'] and process['session'] == EXPECTED['session'], 'descendant ownership mismatch'
        assert process['boot_id'] == EXPECTED['boot_id'] and int(process['start_ticks']) >= int(EXPECTED['start_ticks'])
        for task in sorted(Path('/proc', str(pid), 'task').iterdir(), key=lambda p: int(p.name)):
            tid = int(task.name)
            current = identity(pid, tid)
            assert current['uid'] == EXPECTED['uid'] and current['session'] == EXPECTED['session']
            found[tid] = current
            pending.extend(int(value) for value in (task / 'children').read_text().split())
    return found


def unchanged(record):
    current = identity(record['pid'], record['tid'])
    assert all(current[k] == record[k] for k in ('pid', 'tid', 'uid', 'start_ticks', 'session', 'boot_id', 'nice')), 'target identity/nice changed'
    return current


def snapshot():
    found = targets()
    ios = {}
    for pid in sorted({row['pid'] for row in found.values()}):
        ios[str(pid)] = {key: int(value) for key, value in
                         (line.split(': ') for line in Path('/proc', str(pid), 'io').read_text().splitlines())}
    heartbeat = json.loads((DIRECTORY / 'heartbeat.json').read_bytes())
    terminal = DIRECTORY / 'terminal.json'
    return dict(epoch=time.time(), monotonic=time.monotonic(), process=check_original(),
                targets=list(found.values()), process_io=ios,
                read_bytes=sum(value['read_bytes'] for value in ios.values()),
                rchar=sum(value['rchar'] for value in ios.values()),
                phase=heartbeat.get('phase'), generation=heartbeat.get('generation'),
                heartbeat_at=heartbeat.get('at'),
                terminal=json.loads(terminal.read_bytes()) if terminal.exists() else None,
                completed_steps=[letter for letter in 'abcdefghij' if (DIRECTORY / (letter + '.json')).is_file()])


try:
    assert MODE in ('adjust', 'sample')
    if MODE == 'adjust':
        # Required order: nvidia-smi must precede checking or changing the worker.
        result['gpu_before'] = command(['nvidia-smi'])
        result['events'].append('nvidia-smi completed before process inspection')
    result['before'] = snapshot()
    known = targets()
    result['ionice_before'] = {str(tid): command(['ionice', '-p', str(tid)]) for tid in sorted(known)}
    if MODE == 'adjust':
        print(json.dumps(dict(event='before_mutation', evidence=result)), flush=True)
        changed = set()
        for attempt in range(3):
            for tid in sorted(known):
                if tid in changed:
                    continue
                row = known[tid]
                unchanged(row)
                action = command(['ionice', '-c2', '-n7', '-p', str(tid)])
                result['changes'].append(dict(identity=row, command=action))
                changed.add(tid)
                unchanged(row)
            current = targets()
            for tid in sorted(current):
                if tid in known:
                    unchanged(known[tid])
            if set(current).issubset(changed):
                known = current
                break
            for tid in sorted(set(current) - set(known)):
                result['ionice_before'][str(tid)] = command(['ionice', '-p', str(tid)])
            known = current
        else:
            raise RuntimeError('target set did not stabilize within bounded passes')
    result['ionice_after'] = {str(tid): command(['ionice', '-p', str(tid)]) for tid in sorted(known)}
    if MODE == 'adjust':
        assert all('best-effort: prio 7' in value['stdout'] for value in result['ionice_after'].values()), 'ionice verification mismatch'
    result['after'] = snapshot()
    assert all(identity(row['pid'], row['tid'])['nice'] == row['nice'] for row in known.values())
    result['success'] = True
except Exception as exc:
    result['success'] = False
    result['error'] = type(exc).__name__ + ': ' + str(exc)
finally:
    result['finished_epoch'] = time.time()
    print(json.dumps(dict(event='result', evidence=result)), flush=True)
if not result['success']:
    raise SystemExit(2)
