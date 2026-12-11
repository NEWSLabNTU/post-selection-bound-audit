"""Execute the existing B3 r5 begin/completed operations; never launch a role."""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import time

ROOT = Path(r'D:\Codex\2026-10-23\task-5')
TASK = ROOT / 'cl286_noise_controls_execution'
SIGNALS = ROOT / 'cl286_run_signal'
LOG = ROOT / 'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'
ROLES = ['A1', 'A2', 'A3'] + [r + str(i) for i in range(1, 7) for r in ('B', 'C')]

def now():
    return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat()

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write_new(path, value):
    with path.open('x', encoding='utf8') as stream:
        json.dump(value, stream, indent=2, sort_keys=True)
        stream.write('\n')
        stream.flush()
        os.fsync(stream.fileno())

def ended(directory):
    try:
        d = json.loads((directory / 'ENDED.json').read_bytes())
        if d['line'] != 'CL286' or d['attempt'] != directory.name or d['state'] != 'ended' or not d['ended_at']:
            return False
        if type(d['log_after']['bytes']) is not int or d['log_after']['bytes'] < 0 or len(d['log_after']['sha256']) != 64:
            return False
        entries = d['cl286_entries']
        if d['reason'] == 'completed':
            return (len(entries) == 15 and {x['role'] for x in entries} == set(ROLES)
                    and len({x['number'] for x in entries}) == 15
                    and all(type(x['number']) is int and x['number'] > 0 and len(x['after_sha256']) == 64 for x in entries))
        if d['reason'] == 'terminated':
            return bool(d['ruling']['path']) and len(d['ruling']['sha256']) == 64 and isinstance(entries, list)
        return False
    except (OSError, ValueError, KeyError, TypeError):
        return False

def log_state():
    body = LOG.read_bytes()
    return dict(at=now(), bytes=len(body), sha256=hashlib.sha256(body).hexdigest())

def begin(a):
    if SIGNALS.exists():
        for d in SIGNALS.glob('attempt_*'):
            if (d / 'RUNNING.json').exists() and not ended(d):
                raise RuntimeError('prior B3 attempt remains running: ' + str(d))
    freeze = TASK / 'CODE_FREEZE_CL286_AMENDMENT_04.md'
    bindings = TASK / 'BINDINGS_CL286_TRUTH_v3.json'
    if sha(freeze) != a.freeze_sha or sha(bindings) != a.bindings_sha or sha(a.ruling) != a.ruling_sha:
        raise ValueError('B3 launch identities differ')
    directory = SIGNALS / a.attempt
    directory.mkdir(parents=True, exist_ok=False)
    write_new(directory / 'RUNNING.json', dict(line='CL286', attempt=a.attempt, state='running',
        created_at=now(), release_freeze_sha256=a.freeze_sha, bindings_sha256=a.bindings_sha,
        launch_ruling=dict(path=str(a.ruling.resolve()), sha256=a.ruling_sha), writer='CL286 executor launch step'))
    time.sleep(120)
    first = log_state()
    write_new(directory / 'LOG_FIRST.json', first)
    time.sleep(60)
    second = log_state()
    write_new(directory / 'LOG_BEFORE.json', dict(first=first, second=second))
    if (first['bytes'], first['sha256']) != (second['bytes'], second['sha256']):
        raise RuntimeError('B3 log changed; RUNNING retained')
    print(json.dumps(dict(passed=True, attempt=a.attempt, log_before=second)), flush=True)

def complete(a):
    directory = SIGNALS / a.attempt
    running = json.loads((directory / 'RUNNING.json').read_bytes())
    if running['line'] != 'CL286' or running['attempt'] != a.attempt or (directory / 'ENDED.json').exists():
        raise ValueError('B3 attempt identity or disposition differs')
    if a.exit_file.read_text().strip() != '0':
        raise ValueError('controller did not return zero')
    evidence = a.evidence.resolve()
    if not evidence.is_relative_to((TASK / 'truth_run_01').resolve()):
        raise ValueError('wrong production evidence directory')
    session = json.loads((evidence / 'controller_session.json').read_bytes())
    if (session['freeze_sha256'] != running['release_freeze_sha256']
            or session['bindings_sha256'] != running['bindings_sha256']
            or session['mode'] != 'truth' or session['run_id'] != 'truth_run_01'):
        raise ValueError('controller session differs from B3 running identity')
    publication = json.loads((evidence / 'publication.json').read_bytes())
    if publication['sha256'] != sha(evidence / 'REPORT_CL286.md'):
        raise ValueError('published report identity differs')
    entries = []
    for role in ROLES:
        ack = json.loads((evidence / (role + '.json')).read_bytes())
        if ack['role'] != role or type(ack['number']) is not int or ack['number'] <= 0:
            raise ValueError('invalid role acknowledgement')
        entries.append({k: ack[k] for k in ('role', 'number', 'after_sha256')})
    if len({x['number'] for x in entries}) != 15:
        raise ValueError('duplicate journal numbers')
    value = dict(line='CL286', attempt=a.attempt, state='ended', ended_at=now(), reason='completed',
                 ruling=None, cl286_entries=entries, log_after=log_state())
    temporary = directory / 'ENDED.json.writing'
    write_new(temporary, value)
    os.rename(temporary, directory / 'ENDED.json')
    print(json.dumps(value), flush=True)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest='operation', required=True)
    b = sub.add_parser('begin')
    b.add_argument('--freeze-sha', required=True)
    b.add_argument('--bindings-sha', required=True)
    b.add_argument('--ruling', required=True, type=Path)
    b.add_argument('--ruling-sha', required=True)
    e = sub.add_parser('complete')
    e.add_argument('--evidence', required=True, type=Path)
    e.add_argument('--exit-file', required=True, type=Path)
    for command in (b, e):
        command.add_argument('--attempt', required=True)
    a = p.parse_args()
    if not a.attempt.startswith('attempt_') or not a.attempt[len('attempt_'):].isdigit():
        raise ValueError('invalid B3 attempt name')
    (begin if a.operation == 'begin' else complete)(a)

if __name__ == '__main__':
    main()
