"""CL800 monitoring judge (own tool): reads the saved stdout of one remote/s800_poll.sh call and a local state file and
applies dispatch r2 section 3 step 4 / section 4 and annex r6 section 4:
  - identity groups F1_d00_G_direct_main_k00 / F1_d00_P_del_del_k00, latest try: S = /proc/uptime at the first poll
    whose stderr.log shows `section 3 start`; a group is "open" if its process is alive with the start marker and
    neither `section 3 complete` nor a `section 3 failed` marker;
    (a) watchdog present (an s07_watchdog.py process whose first argument is the group pid), open, now - S > 3705 -> STOP_A
    (b) watchdog absent, open: now - S > 60 -> REPORT_B (once; keep polling); now - S > 3600 -> STOP_B
    complete marker seconds - start marker seconds > 3600 -> noted as `section3_over_limit` (record "未算出")
  - driver_rc.txt present: 0 -> DONE_RC0, else STOP_RC; no driver process, no launcher and no rc file -> STOP_NODRIVER
  - any try outcome oom -> STOP_OOM; DF avail < 5e9 bytes -> STOP_DISK
  - cadence: identity phase not over -> 60 s once either live identity group shows its second `system` mark or later,
    else 300 s; identity phase over -> 1800 s
  - tries that have ended and were not reported before -> NEWEND lines (for the access log "读后登记")
Prints JUDGE lines and a last line `VERDICT <v> NEXT <s>`; exit 0 continue, 3 stop, 4 driver done with rc 0.
judge(text, state) is pure apart from updating `state`.
usage: python -I -B judge_poll.py STATE_JSON POLL_STDOUT"""
import json
import os
import re
import sys

IDENT = ('F1_d00_G_direct_main_k00', 'F1_d00_P_del_del_k00')
LIMIT_A, LIMIT_B_REPORT, LIMIT_B_STOP, S3_LIMIT = 3705.0, 60.0, 3600.0, 3600.0
MIN_DF = 5 * 10 ** 9
MARK = re.compile(r'^\[cl739\] (.*?)\s+(-?\d+\.\d) s  maxrss')


def parse(text):
    p = {'uptime': None, 'procs': [], 'rc': None, 'tries': {}, 'groups': {}, 'stderr': {}, 'df': None, 'end': False,
         'stages': {}}
    cur = None
    for ln in text.splitlines():
        if ln.startswith('UPTIME ') and p['uptime'] is None:
            p['uptime'] = float(ln.split()[1])
        elif ln.startswith('PROC ') and not ln.startswith('PROC_count'):
            f = ln[5:].split()
            p['procs'].append({'pid': f[0], 'ppid': f[1], 'args': f[3:]})
        elif ln.startswith('DRIVER_RC present'):
            p['rc'] = ln.split(None, 2)[2].strip() if len(ln.split()) > 2 else ''
        elif ln.startswith('GROUP '):
            f = ln.split()
            p['groups'][f[1]] = {'outcome': f[3] if len(f) > 3 else None}
        elif ln.startswith('TRY '):
            m = re.match(r'TRY (\S+) (\S+) pid (\S+) gpu (\S+) start (\S+) end (\S+) rc (\S+) outcome (\S+)', ln)
            if m:
                g, t, pid, gpu, st, en, rc, oc = m.groups()
                p['tries'].setdefault(g, []).append({'try': t, 'pid': pid, 'gpu': gpu, 'start': st, 'end': en,
                                                     'rc': rc, 'outcome': oc})
        elif ln.startswith('STAGE ') and 'end_present' in ln:
            f = ln.split()
            p['stages'][f[1]] = f[3] == 'True'
        elif ln.startswith('STDERR_FILE '):
            path = ln.split()[1]
            parts = path.split('/')
            cur = (parts[-3], parts[-2])
            p['stderr'][cur] = []
        elif ln.startswith('STDERR | ') and cur:
            p['stderr'][cur].append(ln[9:])
        elif ln.startswith('DF_avail_bytes '):
            v = ln.split()[1]
            p['df'] = int(v) if v.isdigit() else None
        elif ln == '=== end':
            p['end'] = True
    return p


def marks(lines):
    out = []
    for ln in lines:
        m = MARK.match(ln)
        if m:
            out.append((m.group(1).strip(), float(m.group(2))))
    return out


def judge(text, state):
    p = parse(text)
    say, verdicts = [], []
    if not p['end'] or p['uptime'] is None:
        return ['JUDGE poll output incomplete (no end marker or uptime); poll again'], 'OK', 60
    now = p['uptime']
    S = state.setdefault('S', {})
    reported_b = state.setdefault('reported_b', [])
    seen_end = state.setdefault('ended', [])
    driver_alive = any('cl162.driver_planted' in a for pr in p['procs'] for a in pr['args'])
    launcher_alive = any('launch_driver.sh' in a for pr in p['procs'] for a in pr['args'])
    say.append('JUDGE uptime %.2f driver_alive %s launcher_alive %s rc %s df %s' % (now, driver_alive, launcher_alive,
                                                                                    p['rc'], p['df']))
    phase_active, fast = False, False
    for g in IDENT:
        tr = p['tries'].get(g, [])
        if not tr:
            phase_active = True
            say.append('JUDGE %s not started' % g)
            continue
        t = tr[-1]
        alive = any(pr['pid'] == t['pid'] and any('cl162.run_planted' in a for a in pr['args']) for pr in p['procs'])
        wd = []
        for pr in p['procs']:
            a = pr['args']
            for i, x in enumerate(a):
                if x.endswith('s07_watchdog.py') and i + 1 < len(a) and a[i + 1] == t['pid']:
                    wd.append(pr['pid'])
        mk = marks(p['stderr'].get((g, t['try']), []))
        names = [m[0] for m in mk]
        start = [s for n, s in mk if n == 'section 3 start']
        comp = [s for n, s in mk if n == 'section 3 complete']
        failed = [n for n, s in mk if n.startswith('section 3 failed')]
        key = '%s/%s' % (g, t['try'])
        if start and key not in S:
            S[key] = now
        el = (now - S[key]) if key in S else None
        if alive or p['groups'].get(g, {}).get('outcome') in (None, 'None'):
            phase_active = True
        if alive and (sum(1 for n in names if n.startswith('system ')) >= 2 or 'report written' in names or start):
            fast = True
        say.append('JUDGE %s %s pid %s alive %s watchdog %s marks %d start %s complete %s failed %s S %s now-S %s outcome %s'
                   % (g, t['try'], t['pid'], alive, wd or 'none', len(mk), start[:1], comp[:1], failed[:1],
                      S.get(key), None if el is None else round(el, 2), p['groups'].get(g, {}).get('outcome')))
        if comp and start and comp[0] - start[0] > S3_LIMIT:
            say.append('JUDGE %s section3_over_limit complete-start %.1f s > %d: record "未算出"' % (key, comp[0] - start[0], S3_LIMIT))
        open_ = alive and start and not comp and not failed
        if open_ and el is not None:
            if wd and el > LIMIT_A:
                verdicts.append('STOP_A')
                say.append('JUDGE STOP_A %s watchdog present, alive, now-S %.2f > %.0f' % (key, el, LIMIT_A))
            if not wd:
                if el > LIMIT_B_STOP:
                    verdicts.append('STOP_B')
                    say.append('JUDGE STOP_B %s watchdog absent, alive, no marker, now-S %.2f > %.0f' % (key, el, LIMIT_B_STOP))
                elif el > LIMIT_B_REPORT and key not in reported_b:
                    reported_b.append(key)
                    verdicts.append('REPORT_B')
                    say.append('JUDGE REPORT_B %s 看门狗不在，这一组没有时限 (now-S %.2f > %.0f); keep polling' % (key, el, LIMIT_B_REPORT))
    for g, tr in sorted(p['tries'].items()):
        for t in tr:
            k = '%s/%s' % (g, t['try'])
            if t['end'] not in ('None', None) and k not in seen_end:
                seen_end.append(k)
                say.append('NEWEND %s %s start %s end %s outcome %s gpu %s rc %s' % (g, t['try'], t['start'], t['end'],
                                                                                     t['outcome'], t['gpu'], t['rc']))
            if t['outcome'] == 'oom':
                verdicts.append('STOP_OOM')
    if p['df'] is not None and p['df'] < MIN_DF:
        verdicts.append('STOP_DISK')
    if p['rc'] is not None:
        verdicts.append('DONE_RC0' if p['rc'] == '0' else 'STOP_RC')
    elif not driver_alive and not launcher_alive:
        verdicts.append('STOP_NODRIVER')
    order = ['STOP_RC', 'STOP_NODRIVER', 'STOP_OOM', 'STOP_DISK', 'STOP_A', 'STOP_B', 'DONE_RC0', 'REPORT_B']
    v = next((x for x in order if x in verdicts), 'OK')
    nxt = (60 if fast else 300) if phase_active else 1800
    state['identity_phase_active'] = phase_active
    return say, v, nxt


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    sp, so = sys.argv[1:3]
    state = json.load(open(sp, encoding='utf-8')) if os.path.isfile(sp) else {}
    say, v, nxt = judge(open(so, encoding='utf-8', errors='replace').read(), state)
    tmp = sp + '.partial'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(state, f, indent=1, sort_keys=True)
    os.replace(tmp, sp)
    for s in say:
        print(s)
    print('VERDICT %s NEXT %d' % (v, nxt))
    sys.exit(3 if v.startswith('STOP') else (4 if v == 'DONE_RC0' else 0))
