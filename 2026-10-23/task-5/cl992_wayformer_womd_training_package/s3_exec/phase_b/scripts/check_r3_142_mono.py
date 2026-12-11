# CL992-S3 phase B r3, plan row G4: reads the stdout of the read-only 142 run built by make_r3_check_142.py and decides
# whether the MTR timing file's end_s follows the host's monotonic clock, so that mtr-clean-hour can map CL807 receipt
# times (server wall clock) onto end_s with wall_minus_mono.  Test: the wall time of the mtr reader's last row,
# last_row.end_s + wall_minus_mono (from the mtr-clean-hour run), against the timing file's mtime read in the same mtr
# run; |d| <= TOL_S.  This holds through evaluation and checkpoint pauses, since both sides date the last row written.
# Verdicts: MONO_OK (MTR active, |d| <= TOL_S), MONO_FAIL (MTR active, |d| > TOL_S), MTR_INACTIVE (the MTR rule lapses,
# plan r2 section 3; G4 not needed).  Also requires every LOADED line to carry the expected module digest.
# usage: python -I -B check_r3_142_mono.py STDOUT EXPECTED_SHA256      exit 0 for MONO_OK or MTR_INACTIVE, else 3
#        python -I -B check_r3_142_mono.py --selftest                  must-pass and single-field must-fail stand-ins
import json, re, sys
from datetime import datetime

TOL_S = 10.0  # stamp() has one-second resolution; the mtr reader stats the file before it reads the rows (a row
#               appended in between makes last_row later than the mtime by the read time, a few seconds)


def parse(text):
    loaded = re.findall(r'^LOADED s3_throttle_r3 ([0-9a-f]{64})$', text, re.M)
    objs = [json.loads(l.split(' ', 1)[1]) for l in text.splitlines() if l.startswith('S3_THROTTLE ')]
    gate = next((o for o in objs if o.get('kind') == 'cl807_gate'), None)
    mtr = next((o for o in objs if o.get('kind') == 'mtr'), None)
    clean = next((o for o in objs if 'wall_minus_mono' in o), None)
    return loaded, gate, mtr, clean


def decide(text, expect):
    loaded, gate, mtr, clean = parse(text)
    out = dict(loaded=loaded, loaded_ok=len(loaded) == 3 and all(x == expect for x in loaded))
    if gate is not None:
        out.update(gate_running=gate['running'], gate_pids=[s['pid'] for s in gate['shards']])
    if mtr is None or clean is None:
        out['verdict'] = 'INCOMPLETE'
        return out
    out.update(mtr_status=mtr.get('status'), process_alive=mtr.get('process_alive'), end_record=mtr.get('run_end_record_exists'),
               active=mtr.get('active'), ino=mtr.get('ino'), timing_mtime=mtr.get('timing_mtime'),
               mtr_last_end_s=(mtr.get('last_row') or {}).get('end_s'), mtr_window=mtr.get('window'),
               clean_status=clean.get('status'), now_wall=clean.get('now_wall'), now_mono=clean.get('now_mono'),
               wall_minus_mono=clean.get('wall_minus_mono'), clean_last_end_s=clean.get('last_end_s'),
               hour=(clean.get('hour_start_wall'), clean.get('hour_end_wall')),
               hour_median=(clean.get('window') or {}).get('median_interval_s'),
               prior_medians=[p.get('median_interval_s') for p in clean.get('prior_hours', [])])
    if not mtr.get('active'):
        out['verdict'] = 'MTR_INACTIVE'
        return out
    d = out['mtr_last_end_s'] + clean['wall_minus_mono'] - datetime.fromisoformat(mtr['timing_mtime']).timestamp()
    out['d_s'] = round(d, 3)
    out['verdict'] = 'MONO_OK' if abs(d) <= TOL_S else 'MONO_FAIL'
    return out


def standin(end_s_last, mtime_iso, off):
    sha = 'a' * 64
    rows = ['LOADED s3_throttle_r3 ' + sha] * 3
    rows.append('S3_THROTTLE ' + json.dumps(dict(kind='cl807_gate', running=False, shards=[])))
    rows.append('S3_THROTTLE ' + json.dumps(dict(kind='mtr', status='OK', process_alive=True, run_end_record_exists=False,
                                                 active=True, ino=83100216, timing_mtime=mtime_iso, last_row=dict(end_s=end_s_last))))
    rows.append('S3_THROTTLE ' + json.dumps(dict(status='OK', now_wall='x', now_mono=end_s_last + 3.0, wall_minus_mono=off,
                                                 last_end_s=end_s_last)))
    return '\n'.join(rows) + '\n', sha


def selftest():
    off = 1761900000.0                      # wall minus mono of a host up about 36 days
    mono_last = 3100000.0
    mtime = datetime.fromtimestamp(mono_last + off + 0.4).astimezone().isoformat(timespec='seconds')
    t, sha = standin(mono_last, mtime, off)
    a = decide(t, sha)
    t2, _ = standin(mono_last + off, mtime, off)  # single field: end_s written on the wall clock
    b = decide(t2, sha)
    t3, _ = standin(mono_last, mtime, off)
    c = decide(t3, 'b' * 64)                      # single field: a module digest other than the expected one
    ok = a['verdict'] == 'MONO_OK' and a['loaded_ok'] and b['verdict'] == 'MONO_FAIL' and not c['loaded_ok']
    print('SELFTEST pass-case %s d=%s | fail-case %s d=%s | digest-case loaded_ok=%s -> %s'
          % (a['verdict'], a.get('d_s'), b['verdict'], b.get('d_s'), c['loaded_ok'], 'PASS' if ok else 'FAIL'))
    return 0 if ok else 3


def main():
    if sys.argv[1:] == ['--selftest']:
        return selftest()
    text = open(sys.argv[1], encoding='utf-8', errors='backslashreplace').read()
    out = decide(text, sys.argv[2])
    print('G4', json.dumps(out, sort_keys=True))
    good = out['loaded_ok'] and out['verdict'] in ('MONO_OK', 'MTR_INACTIVE')
    print('RESULT G4 %s' % ('PASS' if good else 'FAIL'))
    return 0 if good else 3


if __name__ == '__main__':
    sys.exit(main())
