"""CL580: release r5 (cycle v2, built by checks/s20_make_rehearse_r5.py from v1).  CL565 A: release r4 against a daemon caught in a loop-error cycle by a hung nvidia-smi, in the isolated world.
usage (through checks/s14_ns_run_v2.sh): s19_rehearse_release_cycle_v1.py
World change of this run only: the stand-in nvidia-smi hangs (exec sleep 100) on every query, so the daemon's smi() times out after 60 s
(formal_daemon_v3_2.py:75), card_state() raises (:79-88), the round is logged as a loop error and the daemon sleeps 120 s (:390-391).
`nvidia-smi -L` still answers at once (the switch scripts and the release call it).  Expectations fixed here, before the first run:
  1. migrate r2, stop r2 and start r4 succeed (start r4 sees the first waiting line at 8 s, before the first loop error);
  2. for about 450 s (at least two cycles) the release is sent every 15 s: every send is refused (rc 3), none releases;
  3. the measured delay of each loop-error line after the waiting line just before it is printed; at least two are measured; any delay
     above 140 s is a difference (CL565 A: then stop and report; the 150 s is not adjusted here);
  4. daemon with a child: right after a new waiting line, while the hung nvidia-smi is the daemon's child, a waiting line stamped 200 s ago
     is appended and the release sent: refused with 'never asleep without a child'.  (Done last, so that the appended line is not measured.)
Signals only inside this namespace (w.end_all)."""
import datetime
import time

import s14_world_lib_v3 as w

P = w.products(20)
REL = 'remote/release_hold_r5.sh'
WAIT = ' conditions A(lzf sums)=False B(gate1)=True'
HANG = '#!/bin/sh\ncase "$*" in\n  *query*) exec sleep 100 ;;\n  *) echo "GPU 0: stand-in"; echo "GPU 1: stand-in" ;;\nesac\nexit 0\n'
bad, n = [], [0]
t0 = time.time()


def item(name, ok, seen=''):
    n[0] += 1
    print('%s [%6.1f s] %-70s | observed %s' % ('OK  ' if ok else 'DIFF', time.time() - t0, name, str(seen)[:400]), flush=True)
    if not ok:
        bad.append(name)


def stamp_of(line):
    return datetime.datetime.strptime(line.split(' ', 1)[0], '%Y-%m-%dT%H:%M:%S%z').timestamp()


def log_lines():
    return [x for x in w.read(w.NEWLOG).splitlines() if x.strip()]


w.fresh(prods=P)
for rel in ('remote/migrate_v3_2_r2.sh', 'remote/stop_v3_1_r2.sh'):
    rc, lines = w.send(rel)
    item('%s -> rc 0' % rel, rc == 0, lines[-1:])
w.put('/opt/stub/nvidia-smi', HANG, 0o755)
rc, lines = w.send('remote/start_v3_2_r4.sh')
item('start r4 with the hung stub -> STARTED_V32', rc == 0 and bool(lines) and lines[-1].startswith('STARTED_V32'), lines[-1:])

sends = []
end = time.time() + 450
while time.time() < end:
    rc, lines = w.send(REL)
    newest = (log_lines() or [''])[-1]
    sends.append((round(time.time() - t0, 1), rc, (lines or [''])[-1][:110], newest[:80]))
    time.sleep(15)
for s in sends:
    print('SEND at %6.1f s rc=%s last=%r newest_log_line=%r' % s, flush=True)
item('every release during the cycle was refused (rc 3), none released', bool(sends) and all(s[1] == 3 and s[2].startswith('RELEASE_REFUSED') for s in sends),
     '%d sends; rc %s' % (len(sends), sorted({s[1] for s in sends})))

lines = log_lines()
delays = [stamp_of(b) - stamp_of(a) for a, b in zip(lines, lines[1:]) if a.endswith(WAIT) and ' loop error ' in b]
print('DELAYS loop error after the waiting line before it (s): %s' % delays, flush=True)
item('at least two cycles measured, every delay at most 140 s', len(delays) >= 2 and max(delays) <= 140, delays)

seen = len([x for x in lines if x.endswith(WAIT)])
deadline = time.time() + 300
while time.time() < deadline and len([x for x in log_lines() if x.endswith(WAIT)]) == seen:
    time.sleep(0.5)
time.sleep(1.0)
old = time.strftime('%Y-%m-%dT%H:%M:%S%z', time.localtime(time.time() - 200))
w.append(w.NEWLOG, '%s%s\n' % (old, WAIT))
rc, out = w.send(REL)
item('daemon with a child (the hung nvidia-smi) and a 200 s old waiting line: refused, never asleep without a child',
     rc == 3 and bool(out) and out[-1].startswith('RELEASE_REFUSED') and 'never asleep without a child' in out[-1], (rc, out[-1:]))
w.end_all()
print('RELEASE_CYCLE items=%d differences=%d %s' % (n[0], len(bad), bad), flush=True)
raise SystemExit(1 if bad else 0)
