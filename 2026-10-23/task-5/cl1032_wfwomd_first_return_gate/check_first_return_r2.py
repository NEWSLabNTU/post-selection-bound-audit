"""Checks for the gate of the CL1028 first return (Wayformer WOMD seed 06). Reads PC files only.

1. Each console / record file of the delivery against the SSH wrapper's own stdout record:
   equal bytes, or equal after dropping the wrapper trailer line '[ssh_log] #N host=... rc=R'
   (line endings normalised). Prints observed next to expected.
2. The two end estimates in ETA_0708.txt recomputed from the numbers on the same lines:
   end = last checkpoint time + (150 - done) * seconds per epoch.
3. Whether the peak of the default batch-128 arm in the Wayformer record equals the peak of pid 1564732
   in the multi-object line's memory log reading.

r2 (supersedes check_first_return.py, kept): run 01 reported END_MEMTEST_console.txt as DIFFERENT. Raw values
showed the console file holds the wrapper's stderr record (one line) before its stdout record. r2 adds the exact
verdict EQUAL_STDERR_PLUS_STDOUT_PLUS_TRAILER (stderr.txt + stdout.txt + trailer, nothing else). No other change.

Usage: python check_first_return_r2.py T5 OUT
"""
import datetime
import hashlib
import json
import os
import re
import sys


def norm(b):
    return b.replace(b'\r\n', b'\n').rstrip(b'\n')


def main(argv):
    t5, out = argv[1], argv[2]
    rec = os.path.join(t5, 'cl992_wayformer_womd_training_package', 's3_exec', 'p6_p7_cl1020', 'records')
    log = os.path.join(t5, 'cl131_post_seed2_tools', 'phase_b', 'ssh_log')
    lines, bad = [], 0
    pairs = [('SWITCH_241_console.txt', '7163'), ('DEPLOY_HANDOVER_console.txt', '7164'),
             ('END_MEMTEST_console.txt', '7166'), ('FIRST_RETURN_241.txt', '7168'),
             ('FIT_IDENTITY_241.txt', '7169'), ('GPU0_STARTS_241.txt', '7170')]
    for name, num in pairs:
        a = open(os.path.join(rec, name), 'rb').read()
        b = open(os.path.join(log, num + '_10.4.42.241', 'stdout.txt'), 'rb').read()
        if a == b:
            verdict = 'IDENTICAL_BYTES'
        else:
            na, nb = norm(a), norm(b)
            m = re.search(rb'\n*\[ssh_log\] #(\d+) host=10\.4\.42\.241 rc=(-?\d+)$', na)
            if m and norm(na[:m.start()]) == nb and m.group(1).decode() == num:
                verdict = 'EQUAL_PLUS_WRAPPER_TRAILER rc=%s' % m.group(2).decode()
            else:
                e = open(os.path.join(log, num + '_10.4.42.241', 'stderr.txt'), 'rb').read()
                if m and m.group(1).decode() == num and norm(na[:m.start()]) == norm(norm(e) + b'\n' + nb):
                    verdict = 'EQUAL_STDERR_PLUS_STDOUT_PLUS_TRAILER rc=%s' % m.group(2).decode()
                else:
                    verdict = 'DIFFERENT'
                    bad += 1
        lines.append('%s vs ssh_log #%s: observed %s expected IDENTICAL_BYTES or EQUAL_PLUS_WRAPPER_TRAILER or EQUAL_STDERR_PLUS_STDOUT_PLUS_TRAILER | record sha256 %s'
                     % (name, num, verdict, hashlib.sha256(a).hexdigest()))
    for raw in open(os.path.join(rec, 'ETA_0708.txt'), encoding='utf-8').read().splitlines():
        m = re.match(r'seed (\d+): (\d+) of 150 checkpoints, last 12-12 (\d\d):(\d\d), (\d+) s per epoch over the last 12, end about (\d\d)-(\d\d) (\d\d):(\d\d)', raw)
        if not m:
            lines.append('ETA line not parsed: %r' % raw)
            bad += 1
            continue
        seed, done, hh, mm, sec, emon, eday, ehh, emm = m.groups()
        last = datetime.datetime(2026, 12, 12, int(hh), int(mm))
        end = last + datetime.timedelta(seconds=(150 - int(done)) * int(sec))
        stated = datetime.datetime(2026, int(emon), int(eday), int(ehh), int(emm))
        diff = abs((end - stated).total_seconds()) / 60.0
        ok = diff <= 1.0
        bad += 0 if ok else 1
        lines.append('seed %s end recomputed %s stated %s difference %.1f min (expected at most 1 min, minute rounding) %s'
                     % (seed, end.strftime('%m-%d %H:%M:%S'), stated.strftime('%m-%d %H:%M'), diff, 'OK' if ok else 'DIFFERENT'))
    peak = None
    for raw in open(os.path.join(rec, 'FIRST_RETURN_241.txt'), encoding='utf-8').read().splitlines():
        if raw.startswith('{') and '"allocator": null' in raw and '"batch": 128' in raw:
            peak = json.loads(raw)['process_peak_mib']
    other = None
    for raw in open(os.path.join(log, '7174_10.4.42.241', 'stdout.txt'), encoding='utf-8').read().splitlines():
        if raw.startswith('1564732 '):
            other = int(raw.split()[1])
    same = peak is not None and peak == other
    bad += 0 if same else 1
    lines.append('default arm process_peak_mib (Wayformer record) %r ; pid 1564732 max MiB (multi-object memory log, ssh_log #7174) %r ; %s'
                 % (peak, other, 'SAME' if same else 'DIFFERENT'))
    lines.append('RESULT %s' % ('ALL_OK' if bad == 0 else 'MISMATCHES %d' % bad))
    text = '\n'.join(lines) + '\n'
    with open(out, 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    sys.stdout.write(text)
    return 0 if bad == 0 else 2


if __name__ == '__main__':
    sys.exit(main(sys.argv))
