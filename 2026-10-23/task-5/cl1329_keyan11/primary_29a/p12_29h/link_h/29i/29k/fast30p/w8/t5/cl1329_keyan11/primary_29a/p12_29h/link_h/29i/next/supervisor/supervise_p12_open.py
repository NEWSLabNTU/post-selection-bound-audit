"""One local worker per authorized owner. Only the admin projection crosses the pipe."""
import json
import math
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
NEXT = HERE.parent
sys.path.insert(0, str(NEXT))
import measured_next as meter

CELLS = ('Wayformer', 'AutoBot')
WORLDS = tuple(k for k, _ in meter.w.ORDER)
LABELS = ('total', 'read', 'project-and-draw') + tuple(
    w + '/' + step for w in WORLDS for step in ('generate', 'fit-combine', 'fixed', 'profile'))
FLAG = '--p12-meter-worker'


def _entry(cell):
    if cell == 'Wayformer':
        return meter.wayformer
    if cell == 'AutoBot':
        sys.path.insert(0, str(NEXT / 'stage_r2'))
        from autobot_next_r2 import autobot
        return autobot
    raise ValueError('cell')


def _number(v, integer=False):
    if type(v) is int and v >= 0:
        return v
    if not integer and type(v) is float and math.isfinite(v) and v >= 0:
        return v
    return None


def _project(report, successful):
    """Only trusted meter slots. Anything missing or malformed keeps the receipt incomplete."""
    stages = report.get('stages')
    if type(stages) is not dict:
        stages = {}
    missing, failed, out = [], [], {}
    for key in LABELS:
        row = stages.get(key)
        if type(row) is not dict:
            missing.append(key)
            continue
        elapsed = _number(row.get('seconds'))
        peak = _number(row.get('tree_peak_rss_bytes'), True)
        misses = _number(row.get('misses'), True)
        samples = _number(row.get('samples'), True)
        good = row.get('status') == 'ok'
        if not good:
            failed.append(key)
        if elapsed is None or not peak or not samples or misses is None:
            missing.append(key)
        out[key] = dict(seconds=elapsed, tree_peak_rss_bytes=peak, misses=misses,
                        samples=samples, status='ok' if good else 'failed')
    lost = _number(report.get('sample_misses'), True)
    completed = report.get('completed')
    if completed not in [list(WORLDS[:i]) for i in range(len(WORLDS)+1)]:
        completed = []
    valid = (successful and report.get('terminal') == 'pending-external-exit'
             and report.get('failure_class', True) is None and report.get('failed_stages') == []
             and report.get('unmeasured') == [] and set(stages) == set(LABELS)
             and lost == 0 and all(r['misses'] == 0 for r in out.values()))
    return dict(stages=out, sample_misses=lost, unmeasured=missing, failed_stages=failed,
                completed=completed, terminal='pending-external-exit',
                resource_error=None if report.get('resource_error', True) is None else True,
                failure_class=None if valid else True)


def worker(cell, owner):
    """Child only. owner(run) calls run(its_reader) once and retains the result in that process."""
    if cell not in CELLS or sys.argv[1:] != [FLAG, cell]:
        return 1
    # Keep one private admin channel. Python and native prints cannot join its record.
    fd = os.dup(1)
    with open(os.devnull, 'wb') as sink:
        os.dup2(sink.fileno(), 1)
        os.dup2(sink.fileno(), 2)
    admin = os.fdopen(fd, 'wb')
    report = {}
    calls = 0
    returned = False
    ok = False

    def run(reader):
        nonlocal calls, returned
        calls += 1
        if calls != 1:
            raise RuntimeError('consumed')
        result = _entry(cell)(reader, report)
        returned = True
        return result

    try:
        with meter.link.paired_h.prestart(workers=8):
            owner(run)
        ok = calls == 1 and returned
    except BaseException:
        ok = False
    with admin as stream:
        stream.write(json.dumps(_project(report, ok), allow_nan=False, separators=(',', ':')).encode('ascii'))
    return 0 if ok else 1


def _decode(buf):
    def unique(pairs):
        d = dict(pairs)
        if len(d) != len(pairs):
            raise ValueError('duplicate')
        return d
    try:
        obj = json.loads(buf, object_pairs_hook=unique)
        if type(obj) is not dict:
            return {}
        return obj
    except (ValueError, RecursionError, UnicodeError):
        return {}


def _finish(buf, code):
    # Restore only the minimum state needed by the original after_wait. No caller text survives.
    clean = _project(_decode(buf), True)
    receipt = meter.after_wait(clean, code)
    rows = {name:{k:r[k] for k in ('seconds','tree_peak_rss_bytes','misses','status')}
            for name,r in clean['stages'].items()}
    return dict(terminal=receipt['terminal'], worker_exit=receipt['worker_exit'],
                stages=rows, sample_misses=clean['sample_misses'], unmeasured=clean['unmeasured'],
                failed_stages=clean['failed_stages'])


def supervise(cell, worker_entry):
    """Caller supplies its single fixed, reviewed worker script. No dispatch, retry or data here."""
    if cell not in CELLS:
        raise ValueError('cell')
    script = Path(worker_entry)
    if not script.is_absolute() or script.suffix != '.py':
        raise ValueError('entry')
    try:
        done = subprocess.run([sys.executable, '-I', '-B', str(script), FLAG, cell],
                              stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                              check=False)
    except OSError:
        return dict(terminal='incomplete', worker_exit=None, stages={}, sample_misses=None,
                    unmeasured=list(LABELS), failed_stages=[])
    return _finish(done.stdout, done.returncode)
