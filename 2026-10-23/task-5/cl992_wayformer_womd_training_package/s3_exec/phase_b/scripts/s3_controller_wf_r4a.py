#!/usr/bin/env python3
"""CL992-S3 phase B step 6 controller (142): all 100 raw roots once, under the accepted resource rules.

Derived from CL211 full_code/controller.py (1e2e1b9f...): per-root DONE.json in the cache root, resume skips DONE roots,
00008 first and alone, then its determinism check against the step-5 copies, then the others.  Changes: writer runs
are s3_run_shard.sh (S3_RUN=full); up to N concurrent runs instead of CL211's one; the rules of acceptance 7ff9cd05:
  - start N=4 (section 1); every check_s seconds one reading -> s3_throttle.decide():
      PAUSE (disk below the line or memory below the reserve) -> start nothing until a reading is clear;
      REDUCE -> N = N-1 (one fewer per breach window), pause at N=0, never back up; running roots are never killed;
        at N=0 the controller exits (PAUSED_AT_ZERO) once its running roots have finished, for the executor to report;
      STOP_NO_BASELINE (MTR active, no baseline) -> stop: start nothing, let running roots finish, exit;
      HOLD_CL807_BASELINE (a CL807 seed-07/08 folder appeared and no CL807 baseline is set) -> start nothing until
        the config's cl807_baseline_file exists (written by the executor after measuring per ruling S1), then reload;
  - before each start: avail - root cap above the /tmp3 line, and MemAvailable above the reserve;
  - a writer run that fails -> stop (start nothing, let the others finish); a root directory without DONE.json at
    start-up -> stop (X3: a partial root is never overwritten or resumed);
  - pausing that does not restore (nothing running, reading still PAUSE) -> stop.
Every reading, action and N goes to throttle.jsonl; every start/finish to status.jsonl; exit.json at the end.
r3 (copy of s3_controller_wf.py 5d37080f...; supplement 02 3b9f17f6, owner ruling 2026-12-06 19:40):
  - CL807 CPU-gate hold (supplement 02 section 1): before every start, and at every reading, s3_throttle_r3's gate
    reader scans /proc for a python process with the cpu-shard operation (markers from config cl807_gate.markers);
    while one runs, nothing new starts and running roots finish (start_checks.jsonl: HOLD_CL807_GATE / CL807_GATE_CLEAR;
    throttle.jsonl: gate_hold).  The actions of decide() are unchanged and still apply during the hold (supplement 02
    section 2: rule unchanged).  The single-process fallback gate does not hold (supplement 02 section 1 item 3).
  - CL807 production: seed_pattern from config (production_s20261007_r1 / production_s20261008_r1 on 142); folder_case
    defaults to sensitive (owner: the name rule covers lower-case _s only).
  - --gate-once (lzf, before a root): exit 0 CONTINUE with no gate shard; 8 a hold (gate shard running, or
    HOLD_CL807_BASELINE): the caller waits and asks again; 7 anything else (stop).
  - --gate-shards-once: the gate scan alone; exit 0 none running, 8 running (gate_shards.jsonl).
r4 (copy of s3_controller_wf_r3.py a9b2dd0e...; reviews 8ec47730 (prep 02) and 854bb367 (prep 03)); imports s3_throttle_r4:
  - CL807 object from s3_throttle_r4.cl807_state / cl807_row: F1 (producing = a committed window pair under a production
    root's data_production), F2 (ended = an exit record under the seed's attempt not older than its latest commit), F5
    (the current share's pace over the part of the trailing hour in which it has been committing; config
    cl807.min_commits, required).  Baselines: one file per seed folder in cl807_baseline_dir, read at every reading;
    while a producing seed has no file, HOLD_CL807_BASELINE.  Optional cl807.attempts {seed folder: attempt dir} and
    cl807.exit_records.
  - 4.2 exemption: every gate scan (reading, start check, --gate-shards-once) is appended to the shared log
    gate_scans_log; a reading is exempt from the MTR slowdown rule from the first scan that finds a shard until
    gate_exempt_s (default 3600) after the first scan that finds none (s3_throttle_r4.gate_window).  Each throttle row
    carries mtr_exempt, gate_window and mtr_compare; the action is s3_throttle_r4.decide_r4 (decide() unchanged).
  - --gate-seed-clear EPOCH REASON: writes the first row of a new gate_scans_log, a seed row for a gate that ended before
    the log existed (the first clear scan at EPOCH); refused when the log already holds rows.
r4a (copy of s3_controller_wf_r4.py eb06a774..., which stays as delivered; reviewer record 033e4d7f (prep 04 review 02)
on the owner's ruling of 2026-12-06 that the CL807 commit rate is recorded and does not act during phase B); imports
s3_throttle_r4a:
  - the action of every reading (step 6 and --gate-once) is s3_throttle_r4a.decide_r4a: decide() on the row after the
    4.2 exemption and without its CL807 object.  So HOLD_CL807_BASELINE and a REDUCE from the CL807 rate no longer
    occur; the throttle row still carries the CL807 object built as in r4 (cl807_state / cl807_row: F1, F2, F5, X4, X5),
    with baseline null for a seed without a baseline file, and cl807.min_commits decides only whether a rate is recorded.
  - unchanged: PAUSE (disk, memory), STOP_NO_BASELINE and REDUCE from MTR with the 4.2 exemption, the CL807 CPU-gate hold
    at step 6 and the exit 8 of --gate-once / --gate-shards-once on a running gate shard.  The branches for
    HOLD_CL807_BASELINE are left in place and can no longer be reached.
usage: python -B s3_controller_wf_r4a.py CONFIG.json [--gate-once | --gate-shards-once | --gate-seed-clear EPOCH REASON]
"""
import hashlib, json, os, pathlib, subprocess, sys, time
from datetime import datetime
import s3_throttle_r4a as T


def now_s():
    return datetime.now().astimezone().isoformat(timespec='seconds')


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(8388608), b''):
            h.update(b)
    return h.hexdigest()


class Ctl:
    def __init__(self, cfg):
        self.c = cfg
        self.w = pathlib.Path(cfg['wroot'])
        self.d = pathlib.Path(cfg['controller_dir'])
        (self.d / 'console').mkdir(parents=True, exist_ok=True)
        (self.d / 'control').mkdir(parents=True, exist_ok=True)
        assert sha(cfg['shard_list']) == cfg['shard_list_sha256'], 'STOP: shard list digest'
        self.shards = [l.strip() for l in open(cfg['shard_list'], encoding='utf-8') if l.strip() and not l.startswith('#')]
        assert len(self.shards) == cfg['expect_n'] and len(set(self.shards)) == len(self.shards)
        self.lines = cfg['lines']
        self.n = cfg['initial_processes']
        self.running = {}
        self.stop_reason = None
        self.hold = False
        self.paused = False
        self.baselines = json.load(open(cfg['baselines'], encoding='utf-8'))
        self.last_check = None
        self.gate_hold = False
        self.scans_log = pathlib.Path(cfg['gate_scans_log'])
        self.exempt_s = float(cfg.get('gate_exempt_s', 3600))

    def gate_summary(self, where='start'):
        """One gate scan, appended to the shared gate_scans_log (r4, 4.2 window)."""
        g = self.c.get('cl807_gate') or {}
        res = T.cl807_gate_reading(g.get('proc', '/proc'), tuple(g.get('markers', ['cpu-shard'])))
        out = dict(running=res['running'], pids=[x['pid'] for x in res['shards']], first_argv=res['shards'][0]['argv'] if res['shards'] else None,
                   epoch=time.time())
        self.scans_log.parent.mkdir(parents=True, exist_ok=True)
        with open(self.scans_log, 'a', encoding='utf-8') as f:
            f.write(json.dumps(dict(epoch=out['epoch'], running=out['running'], pids=out['pids'], where=where, t=now_s()), sort_keys=True) + '\n')
        return out

    def scans(self):
        rows, bad = T.jsonl(self.scans_log) if self.scans_log.is_file() else ([], 0)
        if bad:
            raise ValueError('gate_scans_log has %d unreadable rows' % bad)
        return rows

    def set_gate(self, g, where):
        """Record every change of the CL807 gate state in start_checks.jsonl, from a reading or from a start check."""
        if g['running'] != self.gate_hold:
            self.log('start_checks.jsonl', dict(action='HOLD_CL807_GATE' if g['running'] else 'CL807_GATE_CLEAR', gate=g, where=where, n=self.n, running=sorted(self.running)))
        self.gate_hold = g['running']

    def log(self, name, obj):
        obj = dict(obj, t=now_s())
        with open(self.d / name, 'a', encoding='utf-8') as f:
            f.write(json.dumps(obj, sort_keys=True, default=str) + '\n')
        print(name, json.dumps(obj, sort_keys=True, default=str), flush=True)

    def root(self, s):
        return self.w / 'cache_raw' / ('training-' + s)

    def rundir(self, s):
        return self.w / 'logs' / 'full' / s

    # ---------------------------------------------------------------- readings
    def resources(self):
        o = self.c.get('resource_override')  # stand-in rehearsal only; absent from the 142 config
        if o:
            return json.load(open(o, encoding='utf-8'))
        st = os.statvfs(self.c['tmp3_mount'])
        mem = None
        for line in open('/proc/meminfo'):
            if line.startswith('MemAvailable:'):
                mem = int(line.split()[1]) * 1024
        return dict(tmp3_avail=st.f_bavail * st.f_frsize, mem_avail=mem)

    def reading(self):
        r = self.resources()
        g = self.gate_summary('reading')  # r4: first, so the row's gate scan is in the log before the row is written
        r['cl807_gate'] = g
        r['mtr_exempt'], r['gate_window'] = T.gate_window(self.scans(), g['epoch'], self.exempt_s)
        m = self.c['mtr']
        mr = T.mtr_reading(m['timing'], m['end_record'], m.get('lineage'), m.get('pid'), m.get('cmd_contains', []),
                           m.get('alive_override'), m.get('expect_ino'), m.get('expect_dev'), m.get('hours', 1.0))
        if mr['status'] == 'STOP':
            self.stop_reason = 'STOP_MTR_INODE ' + mr.get('reason', '')
        win = mr.get('window') or {}
        r['mtr'] = dict(active=mr.get('active'), baseline=(self.baselines.get('mtr') or {}).get('median_interval_s'),
                        median=win.get('median_interval_s') if win.get('intervals') else None, intervals=win.get('intervals'),
                        timing_age_s=mr.get('timing_age_s'), end_record=mr.get('run_end_record_exists'))
        r['mtr_compare'] = T.mtr_compare(r['mtr'])
        k = self.c['cl807']
        bl = T.load_baselines(self.c['cl807_baseline_dir'])
        st = T.cl807_state(k['base'], k['seed_pattern'], bl, k.get('attempts'), None, k.get('hours', 1.0), k.get('folder_case', 'sensitive'),
                           tuple(k.get('exit_records', T.EXIT_RECORDS)), int(k['min_commits']))
        r['cl807'] = dict(T.cl807_row(st, bl), seed_folders=st['seed_folders'], hidden=st['hidden'],
                          committed={sf: v['committed'] for sf, v in st['seeds'].items()})
        return r

    def check(self):
        self.last_check = time.monotonic()
        try:
            r = self.reading()
            act = T.decide_r4a(r, self.lines)
        except Exception as exc:  # a reader that cannot read: start nothing until a later reading succeeds
            self.hold = True
            self.log('reading_errors.jsonl', dict(error='%s: %s' % (type(exc).__name__, exc), n=self.n, running=sorted(self.running)))
            return
        if act == 'REDUCE':
            self.n = max(self.n - 1, 0)
        elif act == 'STOP_NO_BASELINE':
            self.stop_reason = self.stop_reason or 'STOP_NO_BASELINE'
        self.hold = act == 'HOLD_CL807_BASELINE'
        self.paused = act == 'PAUSE'
        self.set_gate(r['cl807_gate'], 'reading')
        if self.paused and not self.running:
            self.stop_reason = self.stop_reason or 'STOP_PAUSE_NOT_RESTORED'
        self.log('throttle.jsonl', dict(r, action=act, n=self.n, running=sorted(self.running), stop=self.stop_reason, gate_hold=self.gate_hold))

    # ---------------------------------------------------------------- runs
    def can_start(self):
        if self.stop_reason or self.hold or self.paused or len(self.running) >= self.n:
            return False
        self.set_gate(self.gate_summary('start'), 'start')  # supplement 02 section 1: read right before every start
        if self.gate_hold:
            return False
        r = self.resources()
        ok = r['tmp3_avail'] - self.c['root_cap'] > self.lines['tmp3_line'] and r['mem_avail'] > self.lines['mem_reserve']
        if not ok:
            self.paused = True
            if not self.running:
                self.stop_reason = 'STOP_PAUSE_NOT_RESTORED'
            self.log('start_checks.jsonl', dict(r, action='PAUSE_AT_START', root_cap=self.c['root_cap'], n=self.n, running=sorted(self.running), stop=self.stop_reason))
        return ok

    def start(self, s):
        env = dict(os.environ, S3_RUN='full', S3_SHARD=s)
        f = open(self.d / 'console' / (s + '.log'), 'xb')
        p = subprocess.Popen(self.c['run_cmd'], env=env, stdout=f, stderr=subprocess.STDOUT)
        self.running[s] = (p, f)
        self.log('status.jsonl', dict(shard=s, event='start', pid=p.pid, n=self.n))

    def reap(self):
        for s, (p, f) in list(self.running.items()):
            rc = p.poll()
            if rc is None:
                continue
            f.close()
            del self.running[s]
            res = None
            try:
                res = json.load(open(self.rundir(s) / 'pilot_result.json', encoding='utf-8'))
            except (OSError, ValueError):
                pass
            if rc != 0 or not res or res.get('status') != 'PASS':
                self.stop_reason = self.stop_reason or 'STOP_SHARD %s rc=%s' % (s, rc)
                self.log('status.jsonl', dict(shard=s, event='fail', exit_code=rc))
                continue
            done = dict(shard=s, status='DONE', samples=res['samples'], h5_sha256=res['h5_sha256'], file_list_sha256=res['file_list_sha256'],
                        preprocess_skipped=res['preprocess_skipped'], converted=res['converted'])
            assert sha(self.root(s) / '0.h5') == res['h5_sha256'] and sha(self.root(s) / 'file_list.pkl') == res['file_list_sha256']
            with open(self.root(s) / 'DONE.json', 'x') as g:
                json.dump(done, g, indent=2)
            self.log('status.jsonl', dict(done, event='done'))

    def recover(self, s):
        try:
            ex = json.load(open(self.rundir(s) / 'pipeline_exit.json', encoding='utf-8'))
            res = json.load(open(self.rundir(s) / 'pilot_result.json', encoding='utf-8'))
        except (OSError, ValueError):
            return
        if ex.get('exit_code') != 0 or res.get('status') != 'PASS':
            return
        if sha(self.root(s) / '0.h5') != res['h5_sha256'] or sha(self.root(s) / 'file_list.pkl') != res['file_list_sha256']:
            return
        done = dict(shard=s, status='DONE', samples=res['samples'], h5_sha256=res['h5_sha256'], file_list_sha256=res['file_list_sha256'],
                    preprocess_skipped=res['preprocess_skipped'], converted=res['converted'], recovered=True)
        with open(self.root(s) / 'DONE.json', 'x') as g:
            json.dump(done, g, indent=2)
        self.log('status.jsonl', dict(done, event='recovered_done'))

    def determinism_00008(self):
        ok = True
        for side in self.c['p7_copies']:
            cmd = self.c['p7_check_cmd'] + ['--root-a', side, '--root-b', str(self.root('00008'))]
            with open(self.d / ('p7_full_vs_%s.txt' % pathlib.Path(side).parts[-3]), 'ab') as fo:
                rc = subprocess.call(cmd, stdout=fo, stderr=subprocess.STDOUT)
            self.log('status.jsonl', dict(shard='00008', event='p7_full_vs_copy', copy=side, exit_code=rc))
            ok = ok and rc == 0
        if ok:
            with open(self.gate, 'x') as g:
                json.dump(dict(status='PASS', copies=self.c['p7_copies'], t=now_s()), g)
        else:
            self.stop_reason = self.stop_reason or 'STOP_DETERMINISM_FULL'

    def run(self):
        t0 = time.monotonic()
        self.gate = self.d / 'determinism_00008.json'
        for s in self.shards:  # a finished run whose DONE.json was not written (controller gone): verified, then recorded
            if self.rundir(s).exists() and not (self.root(s) / 'DONE.json').is_file():
                self.recover(s)
        partial = [s for s in self.shards if self.rundir(s).exists() and not (self.root(s) / 'DONE.json').is_file()]
        if partial:
            self.stop_reason = 'STOP_PARTIAL_ROOT %s' % partial
        order = ['00008'] + [s for s in self.shards if s != '00008']
        pending = [s for s in order if not (self.root(s) / 'DONE.json').is_file()]
        self.log('status.jsonl', dict(event='controller_start', pending=len(pending), n=self.n, stop=self.stop_reason))
        self.check()
        while True:
            self.reap()
            if not self.gate.is_file() and not self.stop_reason and (self.root('00008') / 'DONE.json').is_file():
                self.determinism_00008()
            if time.monotonic() - self.last_check >= self.c['check_s']:
                self.check()
            if self.n == 0 and pending and not self.running:
                self.stop_reason = self.stop_reason or 'PAUSED_AT_ZERO'
            if self.stop_reason and not self.running:
                break
            if not pending and not self.running:
                break
            while pending and self.can_start():
                if not self.gate.is_file() and (self.running or pending[0] != '00008'):
                    break  # 00008 runs alone and passes its determinism check before any other root starts
                self.start(pending.pop(0))
            time.sleep(self.c['poll_s'])
        done = [s for s in self.shards if (self.root(s) / 'DONE.json').is_file()]
        ex = dict(elapsed_seconds=round(time.monotonic() - t0, 1), done=len(done), of=len(self.shards), stop=self.stop_reason,
                  n_final=self.n, resources=self.resources(), ended=now_s())
        with open(self.d / 'exit.json', 'w') as f:
            json.dump(ex, f, indent=2)
        self.log('status.jsonl', dict(event='controller_exit', **ex))
        return 0 if len(done) == len(self.shards) and not self.stop_reason else 4


def gate_once(cfg):
    """One reading with the step-6 rules for a one-process step (the lzf repack): exit 0 on CONTINUE with no CL807
    gate shard running; 8 on a hold (gate shard running, or HOLD_CL807_BASELINE); 7 on anything else."""
    c = Ctl(dict(cfg, controller_dir=cfg['gate_dir']))
    try:
        r = c.reading()
        act = T.decide_r4a(r, c.lines)
    except Exception as exc:
        c.log('reading_errors.jsonl', dict(error='%s: %s' % (type(exc).__name__, exc), step='lzf'))
        return 7
    gate = r['cl807_gate']['running']
    c.log('throttle.jsonl', dict(r, action=act, n=1, step='lzf', stop=c.stop_reason, gate_hold=gate))
    if c.stop_reason or act not in ('CONTINUE', 'HOLD_CL807_BASELINE'):
        return 7
    return 8 if (gate or act == 'HOLD_CL807_BASELINE') else 0


def gate_shards_once(cfg):
    """The CL807 gate scan alone, before each lzf root, and by hand before steps 4, 5 and 7 and before P10 once r4 is
    deployed: exit 0 none running, 8 running.  The scan also goes to the shared gate_scans_log."""
    c = Ctl(dict(cfg, controller_dir=cfg['gate_dir']))
    g = c.gate_summary('gate-shards-once')
    c.log('gate_shards.jsonl', dict(g, step='lzf'))
    return 8 if g['running'] else 0


def gate_seed_clear(cfg, epoch, reason):
    """r4: the first row of a new gate_scans_log for a gate that ended before the log existed: the epoch of its first
    clear scan, from the executor's hand-scan record named in REASON.  Refused when the log already holds rows."""
    p = pathlib.Path(cfg['gate_scans_log'])
    if p.is_file() and p.stat().st_size > 0:
        print('REFUSED: %s already holds gate scans' % p, flush=True)
        return 2
    p.parent.mkdir(parents=True, exist_ok=True)
    row = dict(epoch=float(epoch), seed_clear=True, running=False, reason=reason, t=now_s())
    with open(p, 'a', encoding='utf-8') as f:
        f.write(json.dumps(row, sort_keys=True) + '\n')
    print('GATE_SEED_CLEAR', json.dumps(row, sort_keys=True), flush=True)
    return 0


if __name__ == '__main__':
    conf = json.load(open(sys.argv[1], encoding='utf-8'))
    mode = sys.argv[2:]
    if mode[:1] == ['--gate-seed-clear'] and len(mode) == 3:
        sys.exit(gate_seed_clear(conf, mode[1], mode[2]))
    sys.exit(gate_once(conf) if mode == ['--gate-once'] else gate_shards_once(conf) if mode == ['--gate-shards-once'] else Ctl(conf).run())
