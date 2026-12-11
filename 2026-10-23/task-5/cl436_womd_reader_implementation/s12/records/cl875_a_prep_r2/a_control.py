"""Controller classifications and child-side administrative measurements for A."""
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import subprocess
from threading import Event, Thread

from build_a_release import sha

SEEDS = (20261006, 20261007, 20261008)
PHASES = tuple(map(str, SEEDS)) + ('joint',)
REFERENCE_BYTES = 12 * 2**30


def inspect_root(root):
    p = root / 'run'
    markers = tuple(s for s in SEEDS if os.path.lexists(p / f'ACCESS_{s}.jsonl'))
    state = p / 'STATUS.json'
    states = json.loads(state.read_bytes())['seeds'] if os.path.lexists(state) else {}
    return {'access': markers, 'states': states, 'uncertain_state': os.path.lexists(p / 'STATUS.json.tmp'),
            'stop': os.path.lexists(p / 'STOP.json'), 'release': os.path.lexists(p / 'RELEASE.json')}


def refusal(before, after, history, prior_identity_claim):
    """Read a bounded per-entry history alongside both root snapshots and the external registry."""
    if any(r['access'] for r in (before, after)):
        return 'stop_run_after_access'
    if prior_identity_claim or any(
            r['states'] or r['uncertain_state'] or r['stop'] or r['release'] for r in (before, after)):
        return 'occupied_evaluation'
    expected = [['entry', 'exit'], ['entry', 'existence_begin', 'existence_result', 'exit']]
    if [e['event'] for e in history] not in expected:
        return 'claim_or_evidence_uncertain'
    if [r['ordinal'] for r in history] != list(range(1, len(history) + 1)):
        return 'claim_or_evidence_uncertain'
    identity = ('step', 'seed', 'run_root', 'pid', 'mode')
    if any(tuple(r[k] for k in identity) != tuple(history[0][k] for k in identity) for r in history):
        return 'claim_or_evidence_uncertain'
    end = history[-1]
    if (end['state'] == 'stopped' and end['exit_code'] == 4 and end['clean_refusal'] is True
            and end['category'] != 'attempt_consumed'):
        return 'invocation_refused_before_claim'
    return 'claim_or_evidence_uncertain'


def consume_refusal(root, before, history_path, prior_identity_claim, record):
    try:
        after = inspect_root(root)
        history = [json.loads(line) for line in history_path.read_text(encoding='utf-8').splitlines()]
        disposition = refusal(before, after, history, prior_identity_claim)
    except (KeyError, TypeError, OSError, ValueError):
        disposition = 'claim_or_evidence_uncertain'
    record(disposition)
    return disposition


def proc_memory(pid):
    """Read the two kernel counters for this child only, in Linux KiB."""
    values = {}
    for line in Path(f'/proc/{pid}/status').read_text(encoding='ascii').splitlines():
        name, _, value = line.partition(':')
        if name in ('VmRSS', 'VmHWM'):
            n, unit = value.split()
            if unit != 'kB':
                raise ValueError('unexpected proc memory unit')
            values[name] = int(n)
    return values if len(values) == 2 else None


def observe_child(argv, cwd, env, capture, sample_log, interval):
    """Single direct Linux child, sampled externally and reaped exactly once with wait4."""
    if not hasattr(os, 'wait4') or type(interval) is not int or interval < 1:
        raise ValueError('Linux wait4 and positive signed interval required')
    stop = Event()
    errors = []
    with capture.open('xb') as out, sample_log.open('x', encoding='utf-8') as samples:
        child = subprocess.Popen(argv, cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=out,
                                 stderr=subprocess.STDOUT, start_new_session=True)

        def sample():
            try:
                while not stop.is_set():
                    try:
                        values = proc_memory(child.pid)
                    except (FileNotFoundError, ProcessLookupError):
                        return
                    if values is not None:
                        row = dict(time=datetime.now(timezone.utc).isoformat(), pid=child.pid, **values)
                        samples.write(json.dumps(row, sort_keys=True) + '\n')
                        samples.flush()
                    stop.wait(interval)
            except (OSError, ValueError) as exc:
                errors.append(type(exc).__name__)

        sampler = Thread(target=sample)
        sampler.start()
        try:
            pid, status, usage = os.wait4(child.pid, 0)
            child.returncode = os.waitstatus_to_exitcode(status)
        finally:
            stop.set()
            sampler.join()
        samples.flush()
        os.fsync(samples.fileno())
    return {'pid': pid, 'exit_code': child.returncode, 'wait4_maxrss_kib': usage.ru_maxrss,
            'rss_sample_interval_seconds': interval, 'samples_sha256': sha(sample_log), 'sampling_errors': errors}


def memory_summary(receipt, sample_log, interval):
    if (type(interval) is not int or interval < 1 or receipt['rss_sample_interval_seconds'] != interval
            or receipt['sampling_errors'] != [] or type(receipt['pid']) is not int or receipt['pid'] <= 0
            or type(receipt['wait4_maxrss_kib']) is not int or receipt['wait4_maxrss_kib'] <= 0
            or sha(sample_log) != receipt['samples_sha256']):
        raise ValueError('external RSS binding')
    samples = [json.loads(line) for line in sample_log.read_text(encoding='utf-8').splitlines()]
    if not samples:
        raise ValueError('no external RSS samples')
    maxima = {f: 0 for f in ('VmRSS', 'VmHWM')}
    for row in samples:
        if set(row) != {'time', 'pid', *maxima} or row['pid'] != receipt['pid'] or not row['time']:
            raise ValueError('external RSS sample identity')
        for f in maxima:
            if type(row[f]) is not int or row[f] < 0:
                raise ValueError('external RSS sample unit or value')
            maxima[f] = max(maxima[f], row[f])
    counters = {'wait4_peak': receipt['wait4_maxrss_kib'], **maxima}
    return {'sample_count': len(samples), 'interval_seconds': interval, 'reference_bytes': REFERENCE_BYTES,
            'counters': {k: {'bytes': v * 1024, 'delta_from_reference_bytes': v * 1024 - REFERENCE_BYTES}
                         for k, v in counters.items()}}
