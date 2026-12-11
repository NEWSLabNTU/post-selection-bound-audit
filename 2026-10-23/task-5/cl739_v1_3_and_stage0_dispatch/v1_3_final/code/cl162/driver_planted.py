"""CL739 v1.3: the driver of the planted-signal control (addendum 05 s3, family 2 per addendum 06 draft v0.2 s2).

Order: stage 0 -> stage 1 (identity runs of both policies; family 1 draw 1, every level and form) -> identity check
-> B decision -> stage 2 (family 1 draws 2..B zero level, both policies; draw 2 G_direct main 4 Delta) -> L1 and the
stage-3 groups computed by machine from the stage 1-2 outputs -> stage 3 -> the reading (once) -> the conditional
follow-up decision -> follow-up groups -> its reading (once).

The progress log and stdout carry only stage markers, group ids, times, tries, card numbers and exit codes
(PROGRESS_RE); every number computed from gains goes to files (driver/selection_record.json, readout/).  A restart
continues with the next unfinished group: a try whose process is alive is waited for; a try with neither a live
process nor DONE.json is recorded as an engineering failure and the group runs again in a new try directory (the
failed try is kept).  Every group's output directory is new (cl162.run_planted refuses an existing --out).
"""
import argparse
import datetime
import json
import math
import os
import re
import subprocess
import sys
import time

from . import planted as P
from . import readout as RO
from . import report as RP

PROGRESS_RE = re.compile(r'^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d[+-]\d\d:\d\d (STAGE [0-9a-z_]+ (begin|end)|START F\d_d\d\d_[A-Za-z_]+_k\d\d '
                         r'try\d\d gpu[0-9a-z]+|END F\d_d\d\d_[A-Za-z_]+_k\d\d try\d\d rc=-?\d+ '
                         r'(complete|fit_incomplete|engineering_failure|oom)|WAIT gpu|RESUME F\d_d\d\d_[A-Za-z_]+_k\d\d '
                         r'try\d\d|STOP [a-z_0-9]+|EXIT [a-z_]+|DONE)$')
FULL_GRIDS = {'main': (2, 4, 8, 16), 'sparse': (4, 8, 16), 'del': (2, 4, 8), 'neg': (8,)}
B_FULL, B_REDUCED, HOURS_LIMIT = 19, 9, 168.0       # addendum 05 s2 item 8 and s3
POLL_S = 30                                         # poll period of running groups (no time limit attached)
COST_LEVELS_RE = re.compile(r'G_DIRECT_SET_SECONDS=(\d+) P_DEL_SET_SECONDS=(\d+)')
COST_SETS_RE = re.compile(r'TOTAL_UPPER_19 g_sets=(\d+) p_sets=(\d+)')


class Stop(RuntimeError):
    def __init__(self, code):
        super().__init__(code)
        self.code = code


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def read_json(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def write_json(p, obj):
    tmp = p + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(RP.strip_private(obj), f, indent=1, sort_keys=True, ensure_ascii=False, allow_nan=False)
        f.write('\n')
    os.replace(tmp, p)


def one_match(rx, path):
    with open(path, encoding='utf-8') as f:
        hits = rx.findall(f.read())
    if len(hits) != 1:
        raise Stop('cost_file_regex_%d_matches' % len(hits))
    return tuple(int(x) for x in hits[0])


def spec_gid(sp):
    return RO.gid(sp['policy'], sp['family'], sp['draw'], sp['form'], sp['level'])


def S(policy, family, draw, form, level):
    return {'policy': policy, 'family': family, 'draw': draw, 'form': form, 'level': level}


def Z(policy, family, draw):
    return S(policy, family, draw, P.LEVEL0_FORM[policy], 0)


# ================================================================================================ plans (pure)
def plan_stage1(grids, valid):
    g = [Z('G_direct', 1, 0), Z('P_del', 1, 0), Z('G_direct', 1, 1)]
    if valid['main']:
        g += [S('G_direct', 1, 1, 'main', k) for k in grids['main']]
    if valid['sparse']:
        g += [S('G_direct', 1, 1, 'sparse', k) for k in grids['sparse']]
    if valid['main'] and grids.get('neg'):
        g += [S('G_direct', 1, 1, 'neg', P.NEG_K)]
    g += [Z('P_del', 1, 1)]
    if valid['del']:
        g += [S('P_del', 1, 1, 'del', k) for k in grids['del']]
    return g


def plan_stage2(B, grids, valid):
    g = []
    for d in range(2, B + 1):
        g += [Z('G_direct', 1, d), Z('P_del', 1, d)]
    if valid['main'] and 4 in grids['main']:
        g.append(S('G_direct', 1, 2, 'main', 4))
    return g


def plan_stage3(ladders, feasible, existing):
    """s3 stage 3: per ladder with L1, L1 and the level below on draws 2 and 3 (existing groups are not rerun; the
    level below the lowest is the zero level); family 2 (per feasible policy with an L1 of its main form) on its draw
    1: zero level, main-form L1 and the level below."""
    g, seen = [], set(existing)

    def add(sp):
        k = spec_gid(sp)
        if k not in seen:
            seen.add(k)
            g.append(sp)
    for name, pol, form in P.LADDERS:
        lad = ladders.get(name)
        if not lad or lad.get('L1') is None:
            continue
        for d in (2, 3):
            add(S(pol, 1, d, form, lad['L1']))
            b = lad['below']
            add(S(pol, 1, d, form, b) if b else Z(pol, 1, d))
    for name, pol, form in (('G_main', 'G_direct', 'main'), ('P_main', 'P_del', 'del')):
        lad = ladders.get(name)
        if not feasible.get(pol) or not lad or lad.get('L1') is None:
            continue
        add(Z(pol, 2, 1))
        add(S(pol, 2, 1, form, lad['L1']))
        b = lad['below']
        add(S(pol, 2, 1, form, b) if b else Z(pol, 2, 1))
    return g


def plan_followup(B, feasible, existing):
    g = []
    for pol in ('G_direct', 'P_del'):
        if feasible.get(pol):
            g += [Z(pol, 2, d) for d in range(1, B + 1) if spec_gid(Z(pol, 2, d)) not in existing]
    return g


def b_decision(E1_hours, stage1, cost_levels, cost_sets, b_full=B_FULL, b_reduced=B_REDUCED):
    """s3: extrapolated elapsed time of every non-conditional stage = E1 x (nominal work of the upper set counts) /
    (nominal work of stage 1); above 168 h -> B = 9 (reduced).  No gain enters."""
    wg, wp = cost_levels
    ng, np_ = cost_sets
    n1g = sum(1 for sp in stage1 if sp['policy'] == 'G_direct')
    n1p = sum(1 for sp in stage1 if sp['policy'] == 'P_del')
    nom1 = n1g * wg + n1p * wp
    upper = ng * wg + np_ * wp
    ext = E1_hours * upper / nom1
    return {'E1_hours': E1_hours, 'stage1_groups': {'G_direct': n1g, 'P_del': n1p}, 'stage1_nominal_s': nom1,
            'set_seconds': {'G_direct': wg, 'P_del': wp}, 'upper_sets': {'G_direct': ng, 'P_del': np_},
            'upper_nominal_s': upper, 'extrapolated_hours': ext, 'limit_hours': HOURS_LIMIT,
            'B': b_reduced if ext > HOURS_LIMIT else b_full, 'rule': 'B = %d if extrapolated > %g h else %d'
            % (b_reduced, HOURS_LIMIT, b_full)}


def identity_compare(ident_dir_of, ref_dir):
    """s3 identity rule: nested OOF actions and per-outer-fold (T*, tau*) of the identity runs against the first-round
    files of the same name; selection files compared on their nested part only."""
    from .core import SYSTEMS
    rows, same = [], True
    for pol in ('G_direct', 'P_del'):
        out = ident_dir_of.get(pol)
        for sysv in SYSTEMS:
            a_new = os.path.join(out, 'actions', '%s_s%d.csv' % (pol, sysv)) if out else None
            a_ref = os.path.join(ref_dir, 'actions', '%s_s%d.csv' % (pol, sysv))
            s_new = os.path.join(out, 'selection', '%s_s%d.json' % (pol, sysv)) if out else None
            s_ref = os.path.join(ref_dir, 'selection', '%s_s%d.json' % (pol, sysv))
            r = {'policy': pol, 'system': sysv}
            if not (a_new and os.path.isfile(a_new) and os.path.isfile(a_ref)):
                r['actions'] = 'MISSING'
            else:
                with open(a_new, 'rb') as f1, open(a_ref, 'rb') as f2:
                    r['actions'] = 'SAME' if f1.read() == f2.read() else 'DIFF'
            if not (s_new and os.path.isfile(s_new) and os.path.isfile(s_ref)):
                r['selection_nested'] = 'MISSING'
            else:
                jn, jr = read_json(s_new), read_json(s_ref)
                bn = json.dumps(jn.get('nested'), indent=1, sort_keys=True, ensure_ascii=False).encode('utf-8')
                br = json.dumps(jr.get('nested'), indent=1, sort_keys=True, ensure_ascii=False).encode('utf-8')
                r['selection_nested'] = 'SAME' if bn == br else 'DIFF'
                r['oof_actions_sha256'] = 'SAME' if jn.get('oof_actions_sha256') == jr.get('oof_actions_sha256') else 'DIFF'
                r['T_tau_per_fold'] = {'new': [(x['chosen']['T'], x['chosen']['tau']) for x in jn['nested']],
                                       'ref': [(x['chosen']['T'], x['chosen']['tau']) for x in jr['nested']]}
            same &= r['actions'] == 'SAME' and r['selection_nested'] == 'SAME' and r.get('oof_actions_sha256') == 'SAME'
            rows.append(r)
    return {'rows': rows, 'all_same': bool(same), 'rule': 'addendum 05 s3 identity rule'}


def first_round_values(p7_path, p8_path):
    """Real-side values of s4 item 2 from the first-round report files (used only when identity_compare says SAME)."""
    from .core import SYSTEMS

    def num(v):
        if isinstance(v, str):
            return float(v) if v in ('NaN', 'Infinity', '-Infinity') else math.nan
        return float(v)
    p7, p8 = read_json(p7_path), read_json(p8_path)
    out = {}
    for pol in ('G_direct', 'P_del'):
        ent = p7['policies'][pol]
        d = {}
        acted = []
        for s, sysv in enumerate(SYSTEMS):
            ps = ent['per_system'][str(sysv)]
            d[('U', s)] = num(ps['1_U']['value'])
            n = int(ps['2_action_rate_count']['acted'])
            acted.append(n)
            d[('acted_windows', s)] = float(n)
            d[('acted_real_mean', s)] = num(ps['9_real_mean_acted']['value']) if n else math.nan
            if pol == 'G_direct':
                d[('spearman', s)] = num(p8['E_sel'][str(sysv)]['top1']['spearman']['value'])
        d[('U', None)] = num(ent['mean_of_systems']['1_U']['value'])
        d[('acted_windows', None)] = math.fsum(acted) / 3.0
        d[('acted_real_mean', None)] = RP.nan_mean([d[('acted_real_mean', s)] for s in range(3)])
        if pol == 'G_direct':
            d[('spearman', None)] = RP.nan_mean([d[('spearman', s)] for s in range(3)])
        out[pol] = d
    return out


# ================================================================================================ the driver
class Driver:
    def __init__(self, cfg_path):
        self.cfg = read_json(cfg_path)
        c = self.cfg
        self.real = c['mode'] == 'real'
        if c['mode'] not in ('real', 'rehearsal'):
            raise Stop('bad_mode')
        self.root = c['root']
        reh = c.get('rehearsal') or {}
        if self.real and (reh or c.get('budgets')):
            raise Stop('real_mode_has_rehearsal_settings')
        self.grids = {k: tuple(v) for k, v in (reh.get('grids') or FULL_GRIDS).items()}
        self.b_full = int(reh.get('B_full', B_FULL))
        self.b_reduced = int(reh.get('B_reduced', B_REDUCED))
        self.inject = reh.get('inject') or {}
        self.stop_after_launches = reh.get('stop_after_launches')
        self.launches = 0
        for d in ('groups', 'driver', 'readout'):
            os.makedirs(os.path.join(self.root, d), exist_ok=True)
        self.progress_path = os.path.join(self.root, 'driver', 'progress.log')
        self.state_path = os.path.join(self.root, 'driver', 'state.json')
        self.selrec_path = os.path.join(self.root, 'driver', 'selection_record.json')
        self.state = read_json(self.state_path) if os.path.isfile(self.state_path) else {'stages': {}}
        self.selrec = read_json(self.selrec_path) if os.path.isfile(self.selrec_path) else {}

    # ------------------------------------------------------------------ logging (no gain-derived numbers)
    def progress(self, msg):
        line = '%s %s' % (now(), msg)
        if not PROGRESS_RE.match(line):
            raise Stop('progress_line_format')
        with open(self.progress_path, 'a', encoding='utf-8') as f:
            f.write(line + '\n')
        print(line, flush=True)

    def save_state(self):
        write_json(self.state_path, self.state)

    def save_selrec(self):
        write_json(self.selrec_path, self.selrec)

    # ------------------------------------------------------------------ cards
    def mps_running(self):
        if not os.path.isdir('/proc'):
            return False
        for p in os.listdir('/proc'):
            if p.isdigit():
                try:
                    with open('/proc/%s/comm' % p) as f:
                        if 'cuda-mps' in f.read():
                            return True
                except OSError:
                    pass
        return False

    def pick_gpu(self):
        """First-round sharing rule: the card with the most free memory, provided it has at least gpu_min_free_mib."""
        if not self.cfg.get('gpu_check', True):
            return 'cpu'
        if self.mps_running():
            raise Stop('mps_daemon_present')
        r = subprocess.run(['nvidia-smi', '--query-gpu=index,memory.free', '--format=csv,noheader,nounits'],
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=60)
        best = None
        for ln in r.stdout.decode().splitlines():
            idx, free = [x.strip() for x in ln.split(',')]
            if int(free) >= int(self.cfg.get('gpu_min_free_mib', 8192)) and (best is None or int(free) > best[1]):
                best = (idx, int(free))
        return best[0] if best else None

    # ------------------------------------------------------------------ one group
    def gdir(self, g):
        return os.path.join(self.root, 'groups', g)

    def status(self, g):
        p = os.path.join(self.gdir(g), 'STATUS.json')
        return read_json(p) if os.path.isfile(p) else None

    def cmd(self, sp, tdir, gpu, inject):
        c = self.cfg
        a = [c['python'], '-B', '-m', 'cl162.run_planted', '--features', c['features'], '--labels', c['labels'],
             '--object-ids', c['object_ids'], '--matched', c['matched'], '--stat-inference', c['stat_inference'],
             '--out', os.path.join(tdir, 'out'), '--timing', os.path.join(tdir, 'timing.json'), '--delta', c['delta'],
             '--policy', sp['policy'], '--family', str(sp['family']), '--draw', str(sp['draw']), '--form', sp['form'],
             '--level', str(sp['level']), '--threads', str(c.get('threads', 4)),
             '--device', 'cuda' if gpu != 'cpu' else 'cpu']
        if c.get('budgets'):
            a += ['--budgets', c['budgets']]
        if c.get('band_replicates'):
            a += ['--band-replicates', str(c['band_replicates'])]
        for k, flag in (('unlock', '--unlock'), ('addendum05', '--addendum05'), ('freeze_record', '--freeze-record'),
                        ('feasibility_record', '--feasibility-record')):
            if c.get(k):
                a += [flag, c[k]]
        if inject:
            a += ['--test-inject', inject]
        if c.get('nice', True) and os.name == 'posix':
            a = ['nice', '-n', '19'] + a
        return a

    def launch(self, sp, gpu):
        g = spec_gid(sp)
        st = self.status(g) or {'gid': g, 'spec': sp, 'tries': [], 'outcome': None}
        n = len(st['tries']) + 1
        tname = 'try%02d' % n
        tdir = os.path.join(self.gdir(g), tname)
        os.makedirs(tdir, exist_ok=False)
        inject = self.inject.get(g) if n == 1 else None
        env = dict(os.environ)
        env.update(self.cfg.get('env', {}))
        if gpu != 'cpu':
            env['CUDA_VISIBLE_DEVICES'] = gpu
        env['TMPDIR'] = os.path.join(self.root, 'tmp')
        os.makedirs(env['TMPDIR'], exist_ok=True)
        so = open(os.path.join(tdir, 'stdout.log'), 'wb')
        se = open(os.path.join(tdir, 'stderr.log'), 'wb')
        kw = {'start_new_session': True} if os.name == 'posix' else {}
        proc = subprocess.Popen(self.cmd(sp, tdir, gpu, inject), cwd=self.cfg['code_dir'], env=env, stdin=subprocess.DEVNULL,
                                stdout=so, stderr=se, **kw)
        so.close()
        se.close()
        st['tries'].append({'try': tname, 'pid': proc.pid, 'gpu': gpu, 'start': now(), 'inject': inject})
        write_json(os.path.join(self.gdir(g), 'STATUS.json'), st)
        self.progress('START %s %s gpu%s' % (g, tname, gpu))
        self.launches += 1
        return proc

    @staticmethod
    def alive(pid):
        if os.name == 'nt':                          # local unit tests only
            import ctypes
            h = ctypes.windll.kernel32.OpenProcess(0x1000, False, int(pid))
            if not h:
                return False
            code = ctypes.c_ulong()
            ctypes.windll.kernel32.GetExitCodeProcess(h, ctypes.byref(code))
            ctypes.windll.kernel32.CloseHandle(h)
            return code.value == 259
        p = '/proc/%d/cmdline' % pid
        if not os.path.exists(p):
            return False
        try:
            with open(p, 'rb') as f:
                return b'cl162.run_planted' in f.read()
        except OSError:
            return False

    def finish(self, g, rc):
        st = self.status(g)
        t = st['tries'][-1]
        tdir = os.path.join(self.gdir(g), t['try'])
        done = os.path.join(tdir, 'out', 'DONE.json')
        err = b''
        ep = os.path.join(tdir, 'stderr.log')
        if os.path.isfile(ep):
            with open(ep, 'rb') as f:
                err = f.read()[-20000:]
        if os.path.isfile(done):
            d = read_json(done)
            outcome = 'complete' if d['rc'] == 0 else 'fit_incomplete'
            rc = d['rc'] if rc is None else rc
        else:
            outcome = 'oom' if (b'out of memory' in err.lower() or b'outofmemory' in err.lower()) else 'engineering_failure'
        t.update(end=now(), rc=rc, outcome=outcome)
        if outcome != 'engineering_failure' and outcome != 'oom':
            st['outcome'] = outcome
            st['final_try'] = t['try']
        else:
            t['reason'] = 'rc=%s and no DONE.json; the try directory is kept' % rc
        write_json(os.path.join(self.gdir(g), 'STATUS.json'), st)
        self.progress('END %s %s rc=%d %s' % (g, t['try'], -999 if rc is None else int(rc), outcome))
        if outcome == 'oom':
            raise Stop('oom')
        return outcome

    def run_groups(self, specs, stage):
        """Runs the groups not yet complete; resumes live tries; reruns engineering failures in new try directories."""
        pending, running = [], {}
        for sp in specs:
            g = spec_gid(sp)
            st = self.status(g)
            if st and st.get('outcome') in ('complete', 'fit_incomplete'):
                continue
            if st and st['tries'] and 'end' not in st['tries'][-1]:
                t = st['tries'][-1]
                if self.alive(t['pid']):
                    running[g] = (None, t['pid'])
                    self.progress('RESUME %s %s' % (g, t['try']))
                    continue
                self.finish(g, None)              # neither alive nor finished: DONE.json decides
                if self.status(g).get('outcome') in ('complete', 'fit_incomplete'):
                    continue
            pending.append(sp)
        waited = False
        while pending or running:
            for g, (proc, pid) in list(running.items()):
                rc = proc.poll() if proc is not None else (None if self.alive(pid) else 'gone')
                if rc is None:
                    continue
                outcome = self.finish(g, None if rc == 'gone' else rc)
                del running[g]
                if outcome == 'engineering_failure':
                    st = self.status(g)
                    if len(st['tries']) >= int(self.cfg.get('max_tries', 3)):
                        raise Stop('engineering_failures_exceeded')
                    pending.insert(0, st['spec'])
            while pending and len(running) < int(self.cfg.get('parallel', 1)):
                gpu = self.pick_gpu()
                if gpu is None:
                    if not waited:
                        self.progress('WAIT gpu')
                        waited = True
                    break
                waited = False
                sp = pending.pop(0)
                proc = self.launch(sp, gpu)
                running[spec_gid(sp)] = (proc, proc.pid)
                if self.stop_after_launches is not None and self.launches >= int(self.stop_after_launches):
                    self.progress('EXIT rehearsal_disconnect')
                    raise SystemExit(0)
                time.sleep(int(self.cfg.get('launch_gap_s', 20)))
            if pending or running:
                time.sleep(int(self.cfg.get('poll_s', POLL_S)))

    # ------------------------------------------------------------------ stages
    def stage(self, name, fn):
        if self.state['stages'].get(name, {}).get('end'):
            return
        self.progress('STAGE %s begin' % name)
        ent = self.state['stages'].setdefault(name, {})
        ent.setdefault('begin', now())
        ent.setdefault('begin_epoch', time.time())
        self.save_state()
        fn()
        ent['end'] = now()
        ent['end_epoch'] = time.time()
        self.save_state()
        self.progress('STAGE %s end' % name)

    def stage0(self):
        c = self.cfg
        out = os.path.join(self.root, 'stage0')
        if not os.path.isfile(os.path.join(out, 'stage0.json')):
            a = [c['python'], '-B', '-m', 'cl162.stage0', '--features', c['features'], '--object-ids', c['object_ids'],
                 '--out', out, '--draws', str(c.get('stage0_draws', B_FULL))]
            if c.get('retention_gate'):
                a += ['--retention-gate', c['retention_gate'], '--retention-gate-sha', c['retention_gate_sha']]
            with open(os.path.join(self.root, 'driver', 'stage0.stdout'), 'wb') as so, \
                    open(os.path.join(self.root, 'driver', 'stage0.stderr'), 'wb') as se:
                r = subprocess.run(a, cwd=c['code_dir'], stdout=so, stderr=se)
            if r.returncode not in (0, 5):
                raise Stop('stage0_failed')
        from .core import sha256_file
        sha = sha256_file(os.path.join(out, 'stage0.json'))
        if c.get('stage0_expected_sha256') and sha != c['stage0_expected_sha256']:
            raise Stop('stage0_differs_from_signed')
        self.selrec['stage0_sha256'] = sha
        self.save_selrec()

    def s0(self):
        return read_json(os.path.join(self.root, 'stage0', 'stage0.json'))

    def valid(self):
        return self.s0()['amplitude']['valid']

    def feasible(self):
        from .run_planted import feasibility
        return feasibility(self.cfg['feasibility_record'])

    def reader(self, B):
        from .core import Dev
        dev = Dev(self.cfg['features'], load_x=False)
        surf = P.Surfaces(dev)
        return RO.Reader(RO.Run(self.root, dev, surf), B, {k: v for k, v in self.grids.items() if k != 'neg'})

    def run(self):
        self.stage('0', self.stage0)
        valid = self.valid()
        st1 = plan_stage1(self.grids, valid)
        self.selrec.setdefault('ladders_not_run', [f for f in ('main', 'sparse', 'del') if not valid[f]])
        self.save_selrec()
        self.stage('1', lambda: self.run_groups(st1, '1'))
        if 'identity' not in self.selrec:
            idirs = {}
            for pol in ('G_direct', 'P_del'):
                g = spec_gid(Z(pol, 1, 0))
                st = self.status(g)
                idirs[pol] = os.path.join(self.gdir(g), st['final_try'], 'out') if st and st.get('final_try') else None
            res = identity_compare(idirs, self.cfg['identity_reference'])
            write_json(os.path.join(self.root, 'identity_check.json'), res)
            self.selrec['identity'] = {'all_same': res['all_same']}
            self.save_selrec()
        if 'B_decision' not in self.selrec:
            e = self.state['stages']['1']
            E1 = (e['end_epoch'] - e['begin_epoch']) / 3600.0
            dec = b_decision(E1, st1, one_match(COST_LEVELS_RE, self.cfg['cost_levels_file']),
                             one_match(COST_SETS_RE, self.cfg['cost_sets_file']), self.b_full, self.b_reduced)
            self.selrec['B_decision'] = dec
            self.save_selrec()
        B = int(self.selrec['B_decision']['B'])
        st2 = plan_stage2(B, self.grids, valid)
        self.stage('2', lambda: self.run_groups(st2, '2'))
        if 'stage3_plan' not in self.selrec:
            rd = self.reader(B)
            lad = rd.l1_decisions()
            existing = [spec_gid(x) for x in st1 + st2]
            plan = plan_stage3(lad, self.feasible(), existing)
            self.selrec['L1'] = {k: v.get('L1') for k, v in lad.items()}
            self.selrec['M'] = {k: v.get('M') for k, v in lad.items()}
            self.selrec['stage3_plan'] = [spec_gid(x) for x in plan]
            self.selrec['stage3_specs'] = plan
            self.selrec['feasible'] = self.feasible()
            self.save_selrec()
        st3 = self.selrec['stage3_specs']
        self.stage('3', lambda: self.run_groups(st3, '3'))
        refv = {}
        if self.selrec['identity']['all_same'] and self.cfg.get('identity_reference_reports'):
            rr = self.cfg['identity_reference_reports']
            refv = first_round_values(rr['P7'], rr['P8'])
        rpath = os.path.join(self.root, 'readout', 'readout.json')
        if not os.path.isfile(rpath):
            rd = self.reader(B)
            res = rd.full(self.s0(), read_json(os.path.join(self.root, 'identity_check.json')), refv, self.feasible(), False)
            RO.write_json(rpath, res)
        res = read_json(rpath)
        if 'followup' not in self.selrec:
            real_U = {p: res['item2_real_vs_zero'][p]['U']['mean_of_systems']['real'] for p in ('G_direct', 'P_del')}
            real_U = {p: (v if isinstance(v, (int, float)) else math.nan) for p, v in real_U.items()}
            trig = self.reader(B).trigger(real_U)
            feas = self.feasible()
            run_it = bool(trig['triggered_by_position'] and (feas['G_direct'] or feas['P_del']))
            existing = [spec_gid(x) for x in st1 + st2 + st3]
            fu = plan_followup(B, feas, existing) if run_it else []
            self.selrec['followup'] = {'trigger': trig, 'feasible': feas, 'run': run_it, 'specs': fu,
                                       'plan': [spec_gid(x) for x in fu]}
            self.save_selrec()
        fu = self.selrec['followup']
        if fu['run']:
            self.stage('followup', lambda: self.run_groups(fu['specs'], 'followup'))
            fpath = os.path.join(self.root, 'readout', 'readout_followup.json')
            if not os.path.isfile(fpath):
                rd = self.reader(B)
                res2 = rd.full(self.s0(), read_json(os.path.join(self.root, 'identity_check.json')), refv,
                               self.feasible(), True)
                RO.write_json(fpath, res2)
        self.progress('DONE')


def main(argv=None):
    ap = argparse.ArgumentParser(description='CL739 planted-signal driver')
    ap.add_argument('--config', required=True)
    a = ap.parse_args(argv)
    d = Driver(a.config)
    try:
        d.run()
    except Stop as exc:
        d.progress('STOP %s' % exc.code)
        return 7
    return 0


if __name__ == '__main__':
    sys.exit(main())
