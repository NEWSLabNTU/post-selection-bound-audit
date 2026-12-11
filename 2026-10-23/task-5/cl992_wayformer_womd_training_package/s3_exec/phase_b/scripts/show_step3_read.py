"""Summarise the stdout of step3_baseline_read_142.sh (own tooling).
usage: python -I -B show_step3_read.py STDOUT [--b0 SECONDS]
Prints: the gate reading; the 16 shard lines; the mtr-clean-hour result (status, hour, use_b0, wall_minus_mono, window and
prior-hour medians); the latest-hour mtr reading with d = last end_s + wall_minus_mono - timing mtime (the G4 quantity,
|d| <= 10 s); and each B0HOUR reading mapped to the server wall clock with wall_minus_mono.  --b0: the receipt's B0, to
print the ratio of the k=0 reading to it.  Nothing is decided here; the baseline rule is applied in the go supplement."""
import argparse, json
from datetime import datetime, timedelta, timezone

ap = argparse.ArgumentParser()
ap.add_argument('stdout')
ap.add_argument('--b0', type=float)
a = ap.parse_args()
TZ = timezone(timedelta(hours=8))


def w(t):
    return datetime.fromtimestamp(t, TZ).isoformat(timespec='seconds')


sec, rows, b0k = None, [], None
for s in open(a.stdout, encoding='utf-8', errors='replace'):
    s = s.rstrip('\n')
    if s.startswith('== '):
        sec = s[3:]
    elif s.startswith('B0HOUR k='):
        b0k = int(s.split()[1][2:])
    if s.startswith('S3_THROTTLE '):
        rows.append((sec, b0k if sec and sec.startswith('mtr: the B0') else None, json.loads(s.split(' ', 1)[1])))
    elif s.startswith(('CLOCK', 'SHARD', 'S07_GATE_END', 'GATE_RC', 'MCH_', 'MTR_RC', 'B0HOUR_RC', 'MERGE ')):
        print(s[:240])

gate = [r for x, _, r in rows if x == 'gate']
mch = [r for x, _, r in rows if x == 'mtr-clean-hour']
lat = [r for x, _, r in rows if x == 'mtr latest hour']
b0 = [(k, r) for x, k, r in rows if k is not None]
print('GATE', json.dumps(gate[0] if gate else None))
off = None
if mch:
    m = mch[0]
    off = m.get('wall_minus_mono')
    print('MCH status=%s use_b0=%s hour=%s..%s s07_gate_end=%s wall_minus_mono=%s rows=%s partial=%s ino=%s' % (
        m.get('status'), m.get('use_b0'), m.get('hour_start_wall'), m.get('hour_end_wall'), m.get('s07_gate_end'), off,
        m.get('rows'), m.get('partial_rows'), m.get('ino')))
    if m.get('window'):
        print('MCH window intervals=%s median_interval_s=%s complete=%s' % (
            m['window'].get('intervals'), m['window'].get('median_interval_s'), m['window'].get('complete')))
    for i, p in enumerate(m.get('prior_hours') or [], 1):
        print('MCH prior k=%d %s..%s intervals=%s median_interval_s=%s' % (
            i, w(p['lo_end_s'] + off), w(p['hi_end_s'] + off), p.get('intervals'), p.get('median_interval_s')))
if lat:
    r = lat[0]
    win = r.get('window') or {}
    line = 'MTR_LATEST status=%s active=%s alive=%s end_record=%s rows=%s partial=%s ino=%s timing_mtime=%s' % (
        r.get('status'), r.get('active'), r.get('process_alive'), r.get('run_end_record_exists'), r.get('rows'),
        r.get('partial_rows'), r.get('ino'), r.get('timing_mtime'))
    print(line)
    if win and off is not None:
        print('MTR_LATEST window %s..%s intervals=%s median_interval_s=%s complete=%s' % (
            w(win['lo_end_s'] + off), w(win['hi_end_s'] + off), win.get('intervals'), win.get('median_interval_s'),
            win.get('complete')))
        mt = datetime.fromisoformat(r['timing_mtime']).timestamp()
        d = r['last_row']['end_s'] + off - mt
        print('G4_RECHECK d_s=%.3f (one-second mtime stamp; |d| <= 10 s) -> %s' % (d, 'MONO_OK' if abs(d) <= 10 else 'MONO_FAIL'))
for k, r in b0:
    win = r.get('window') or {}
    if off is None or not win:
        print('B0HOUR k=%d status=%s window=%s' % (k, r.get('status'), win))
        continue
    extra = ''
    if k == 0 and a.b0 and win.get('median_interval_s'):
        extra = ' ratio_to_b0=%.4f' % (win['median_interval_s'] / a.b0)
    print('B0HOUR k=%d status=%s %s..%s intervals=%s median_interval_s=%s complete=%s%s' % (
        k, r.get('status'), w(win['lo_end_s'] + off), w(win['hi_end_s'] + off), win.get('intervals'),
        win.get('median_interval_s'), win.get('complete'), extra))
