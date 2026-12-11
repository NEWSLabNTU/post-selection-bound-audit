#!/usr/bin/env python3
"""CL680 P3: parse a saved run_measured record (measure.json + samples.jsonl) and report every P3 item.

Required items (dispatch CL678 P3): start/end (server clock), build processes, priority (niceness observed in the
child samples and the runner's ionice), CPU user and system seconds, peak memory, product bytes and file count,
machine load at start and end.  Missing items are reported by name; the verdict is PASS only if none is missing.
--selftest: the real record must PASS; an in-memory copy without 'cpu_system_seconds' must report it missing.
usage: python p3_parse.py RECORD_DIR [--selftest]
"""
import copy
import json
import sys
from pathlib import Path

REQUIRED = ('start', 'end', 'wall_seconds', 'build_processes', 'runner_nice', 'ionice_runner', 'cpu_user_seconds',
            'cpu_system_seconds', 'max_rss_kb', 'product_bytes', 'product_files', 'loadavg_start', 'loadavg_end',
            'exit_code', 'timed_out')


def parse(record, samples):
    missing = [k for k in REQUIRED if k not in record or record[k] in (None, '')]
    nices = sorted({s['nice'] for s in samples if 'nice' in s})
    hwm = max((s.get('VmHWM', 0) for s in samples), default=0)
    if not nices:
        missing.append('child_nice_samples')
    return missing, nices, hwm


def show(record, samples, label):
    missing, nices, hwm = parse(record, samples)
    print('== %s' % label)
    for k in REQUIRED:
        print('P3_ITEM %s = %r' % (k, record.get(k, '<MISSING>')))
    loads = [float(s['loadavg'][0]) for s in samples]
    print('P3_ITEM child_nice_observed = %r (samples %d)' % (nices, len(samples)))
    print('P3_ITEM child_VmHWM_kb_max_sampled = %d' % hwm)
    if loads:
        print('P3_ITEM load1_during min=%.2f max=%.2f' % (min(loads), max(loads)))
    print('P3_MISSING', missing)
    status = 'PASS' if not missing else 'FAIL'
    print('P3 %s %s' % (label, status))
    return status


def main(argv):
    d = Path(argv[1])
    record = json.loads((d / 'measure.json').read_text(encoding='utf-8'))
    samples = [json.loads(l) for l in (d / 'samples.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()]
    s1 = show(record, samples, 'real')
    if '--selftest' in argv:
        cut = copy.deepcopy(record)
        del cut['cpu_system_seconds']
        s2 = show(cut, samples, 'without_cpu_system_seconds')
        ok = s1 == 'PASS' and s2 == 'FAIL'
        print('P3_SELFTEST real=%s cut=%s expected PASS/FAIL -> %s' % (s1, s2, 'OK' if ok else 'BAD'))
        return 0 if ok else 1
    return 0 if s1 == 'PASS' else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv))
