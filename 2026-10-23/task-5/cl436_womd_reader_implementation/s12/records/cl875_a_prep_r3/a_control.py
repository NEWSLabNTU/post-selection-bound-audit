"""Controller classifications and child-side administrative measurements for A."""
from dataclasses import dataclass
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
UNCERTAIN = 'claim_or_evidence_uncertain'


@dataclass(frozen=True)
class ChildInvocation:
    """Launch arguments and reap receipt, captured by the controller."""
    root: Path
    phase: str
    mode: str
    pid: int
    exit_code: int

    def history_identity(self):
        if (not self.root.is_absolute() or self.phase not in PHASES or self.mode not in ('standin', 'real')
                or type(self.pid) is not int or self.pid <= 0 or type(self.exit_code) is not int):
            raise ValueError('invalid controller invocation')
        joint = self.phase == 'joint'
        return {'run_root': str(self.root.resolve()), 'step': 'joint' if joint else 'seed',
                'seed': None if joint else int(self.phase), 'mode': self.mode, 'pid': self.pid}


def inspect_root(root):
    root = root.resolve()
    p = root / 'run'
    markers = tuple(s for s in SEEDS if os.path.lexists(p / f'ACCESS_{s}.jsonl'))
    state = p / 'STATUS.json'
    states = json.loads(state.read_bytes())['seeds'] if os.path.lexists(state) else {}
    return {'run_root': str(root), 'access': markers, 'states': states,
            'uncertain_state': os.path.lexists(p / 'STATUS.json.tmp'),
            'stop': os.path.lexists(p / 'STOP.json'), 'release': os.path.lexists(p / 'RELEASE.json')}


def refusal(invocation, before, after, history, prior_identity_claim):
    """Classify bounded history against the controller's independent launch and reap evidence."""
    identity = invocation.history_identity()
    if any(r['run_root'] != identity['run_root'] for r in (before, after)):
        return UNCERTAIN
    if any(r['access'] for r in (before, after)):
        return 'stop_run_after_access'
    if prior_identity_claim is True or any(
            r['states'] or r['uncertain_state'] or r['stop'] or r['release'] for r in (before, after)):
        return 'occupied_evaluation'
    if prior_identity_claim is not False:
        return UNCERTAIN
    expected = [['entry', 'exit'], ['entry', 'existence_begin', 'existence_result', 'exit']]
    if [e['event'] for e in history] not in expected:
        return UNCERTAIN
    if [r['ordinal'] for r in history] != list(range(1, len(history) + 1)):
        return UNCERTAIN
    if any(type(r[k]) is not type(v) or r[k] != v for r in history for k, v in identity.items()):
        return UNCERTAIN
    end = history[-1]
    if (end['state'] == 'stopped' and type(end['exit_code']) is int
            and end['exit_code'] == invocation.exit_code == 4 and end['clean_refusal'] is True
            and end['category'] != 'attempt_consumed'):
        return 'invocation_refused_before_claim'
    return UNCERTAIN


def consume_refusal(invocation, before, history_path, prior_identity_claim, record):
    try:
        after = inspect_root(invocation.root)
        history = [json.loads(line) for line in history_path.read_text(encoding='utf-8').splitlines()]
        disposition = refusal(invocation, before, after, history, prior_identity_claim)
    except (KeyError, TypeError, OSError, ValueError):
        disposition = UNCERTAIN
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
