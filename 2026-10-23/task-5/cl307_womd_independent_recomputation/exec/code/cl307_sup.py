"""CL307 whole-job supervisor (SPEC_CL307_v0_3.md section 8; dispatch supplements 1, 2, 4).

Runs as the main process of a task-owned transient user unit (delegated cgroup: MemoryMax 12e9, MemorySwapMax 0,
LimitCORE 0, Nice 19, IOSchedulingClass idle, TasksMax, CPUAffinity, RuntimeMaxSec backstop).  It stays outside the
confined data views (it needs filesystem capacity, cgroup counters, the training checkpoint listing and the CL308 status
files, all read-only), authenticates every exposed member and builds one empty bwrap hierarchy per process with only
the individually authenticated files mounted read-only at their required paths.

Phases (sequential, one heavy phase at a time): preflight -> denial probes -> count estimate -> timing (port, one seed,
one outer fold) -> projection -> reference (sealed) -> fixtures -> clean observed triplet -> faults 1-4 -> verdict.
Admission before each heavy phase and at every port seed / attempt / write gate: CL308 not in a CPU-heavy stage
(otherwise wait, wait time excluded from the 8 h), training epoch guard, /home and /mnt/evo floors with projected
writes, memory headroom, active time.  A breach stops only CL307 descendants.
"""
import datetime
import glob
import hashlib
import json
import os
import shutil
import signal
import subprocess
import sys
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cl307_guard as G  # noqa: E402

HOME_FLOOR = 1_000_000_000_000
EVO_FLOOR = 70_000_000_000
MEM_LIMIT = 12_000_000_000
MEM_STOP = 11_400_000_000


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
        try:
            os.posix_fadvise(f.fileno(), 0, 0, os.POSIX_FADV_DONTNEED)     # leave no page cache behind
        except (AttributeError, OSError):
            pass
    return h.hexdigest()


def frame_json(fd, obj):
    b = json.dumps(obj, sort_keys=True, default=str).encode('utf-8')
    data = len(b).to_bytes(8, 'little') + b
    mv = memoryview(data)
    while len(mv):
        k = os.write(fd, mv)
        mv = mv[k:]


def read_exact(fd, n):
    buf = b''
    while len(buf) < n:
        c = os.read(fd, n - len(buf))
        if not c:
            return None
        buf += c
    return buf


def read_json_frame(fd):
    pre = read_exact(fd, 8)
    if pre is None:
        return None
    body = read_exact(fd, int.from_bytes(pre, 'little'))
    return None if body is None else json.loads(body.decode('utf-8'))


class Sup:
    def __init__(self, cfg):
        self.cfg = cfg
        self.T = cfg['task_dir']
        self.W = cfg['work_dir']
        self.art = os.path.join(self.W, 'artifacts')
        os.makedirs(self.art, exist_ok=False)
        self.g = G.Guard(self.art, reserve_bytes=int(cfg['reserve_bytes']))
        self.log = G.AppendLog(self.g, 'STAND-IN_supervisor.log')
        self.t_start = time.time()
        self.waited = 0.0
        self.waits = []
        self.samples = []
        self.peak = 0
        self.children = {}
        self.stop_reason = None
        self.lock = threading.Lock()
        self.phase_times = {}
        self.epochs_seen = []
        self.cgroup = self._cgroup()
        self.mon_on = True
        self.admissions = []

    # ------------------------------------------------------------------ basics
    def L(self, msg):
        self.log.add('CL307-SUP %s %s' % (now(), msg))

    def active_s(self):
        return time.time() - self.t_start - self.waited

    def _cgroup(self):
        with open('/proc/self/cgroup') as f:
            rel = f.read().strip().split('::')[-1]
        return '/sys/fs/cgroup' + rel

    def cg(self, name):
        try:
            with open(os.path.join(self.cgroup, name)) as f:
                return f.read().strip()
        except OSError:
            return None

    def nonreclaimable(self):
        """Charge the kernel cannot drop: anon + shmem + kernel memory + dirty / writeback + mapped file pages (clean
        unmapped page cache is excluded; it is reclaimed before any OOM under the cgroup's 12 GB memory.max)."""
        st = {}
        for ln in (self.cg('memory.stat') or '').splitlines():
            k, _, v = ln.partition(' ')
            if v.strip().isdigit():
                st[k] = int(v)
        kern = st.get('kernel', st.get('slab_unreclaimable', 0) + st.get('kernel_stack', 0) + st.get('pagetables', 0) +
                       st.get('percpu', 0) + st.get('sock', 0))
        return (st.get('anon', 0) + st.get('shmem', 0) + kern + st.get('file_dirty', 0) + st.get('file_writeback', 0) +
                st.get('file_mapped', 0))

    def free(self, path):
        try:
            return shutil.disk_usage(path).free
        except OSError:
            return -1

    # ------------------------------------------------------------------ host / own-task status (read-only)
    def cl308_stage(self):
        st = self.cfg['cl308_status']
        try:
            with open(os.path.join(st, 'stages.log')) as f:
                lines = [ln.split() for ln in f if ln.strip()]
        except OSError:
            return {'running': None, 'readable': False}
        started, ended, mode = {}, set(), {}
        for p in lines:
            if len(p) >= 4 and p[2] == 'start' and p[3].startswith('mode='):
                started[p[1]] = p[0]
                mode[p[1]] = p[3][5:]
            elif len(p) >= 3 and p[2] == 'end':
                ended.add(p[1])
        running = [s_ for s_ in started if s_ not in ended]
        chain = subprocess.run(['pgrep', '-u', str(os.getuid()), '-f', self.cfg['cl308_chain_pattern']], capture_output=True, text=True)
        alive = bool(chain.stdout.strip())
        stage = running[-1] if running else None
        heavy = bool(alive and stage is not None and mode.get(stage) == 'cpu')
        return {'running': stage, 'mode': mode.get(stage), 'chain_alive': alive, 'heavy': heavy, 'readable': True}

    def epochs(self):
        ck = sorted(glob.glob(os.path.join(self.cfg['training_ckpt_dir'], 'epoch=*.ckpt')))
        t = sorted((int(os.path.basename(p)[6:9]), os.path.getmtime(p)) for p in ck)
        return [(e1, t0, t1, (t1 - t0) / 60.0) for (e0, t0), (e1, t1) in zip(t, t[1:])]

    def training_ok(self):
        base = float(self.cfg['training_baseline_min'])
        ep = [e for e in self.epochs() if e[1] >= self.t_start]
        rec = {'baseline_min': base, 'limit_min': round(1.2 * base, 3), 'epochs_after_T0': [(e[0], round(e[3], 2)) for e in ep]}
        ok = True
        if len(ep) >= 2:
            first = (ep[0][3] + ep[1][3]) / 2
            rec['first_two_mean_min'] = round(first, 3)
            ok = first <= 1.2 * base
            last = (ep[-1][3] + ep[-2][3]) / 2
            rec['latest_two_mean_min'] = round(last, 3)
            ok = ok and last <= 1.2 * base
        rec['ok'] = ok
        return rec

    def disk_ok(self, extra=0):
        h, e = self.free('/home'), self.free(self.cfg['evo_mount'])
        proj = int(self.cfg['reserve_bytes']) + int(self.cfg['training_ckpt_reserve']) + int(extra)
        return h - proj >= HOME_FLOOR and e >= EVO_FLOOR, {'home_free': h, 'evo_free': e, 'home_projected_reserve': proj}

    def swap_total(self):
        with open('/proc/meminfo') as f:
            for ln in f:
                if ln.startswith('SwapTotal:'):
                    return int(ln.split()[1])
        return None

    # ------------------------------------------------------------------ admission (heavy phase entry and port gates)
    def admit(self, what):
        """Wait while CL308 is CPU-heavy; then check training, disk, memory and active time.  Returns (ok, reason)."""
        t0 = None
        while True:
            c = self.cl308_stage()
            if not c.get('heavy'):
                break
            if t0 is None:
                t0 = time.time()
                self.L('wait start before %s: CL308 stage %s running' % (what, c.get('running')))
            if self.stop_reason:
                break
            if time.time() - t0 > 12 * 3600 and not getattr(self, '_long_wait_noted', False):
                self._long_wait_noted = True
                self.L('wait exceeds 12 h before %s' % what)
            time.sleep(30)
        if t0 is not None:
            w = time.time() - t0
            self.waited += w
            self.waits.append({'before': what, 'start': datetime.datetime.fromtimestamp(t0).astimezone().isoformat(timespec='seconds'),
                               'end': now(), 'seconds': round(w, 1)})
            self.L('wait end before %s after %.0f s' % (what, w))
        tr = self.training_ok()
        dk, dd = self.disk_ok()
        mem = self.nonreclaimable()
        act = self.active_s()
        ok = tr['ok'] and dk and mem < MEM_STOP and act < float(self.cfg['active_limit_s']) and not self.stop_reason \
            and self.swap_total() == 0
        reason = 'ok' if ok else ('training' if not tr['ok'] else 'disk' if not dk else 'memory' if mem >= MEM_STOP
                                  else 'active time' if act >= float(self.cfg['active_limit_s']) else 'swap' if self.swap_total() != 0
                                  else self.stop_reason or 'stop')
        self.admissions.append({'what': what, 'time': now(), 'ok': ok, 'reason': reason, 'training': tr, 'disk': dd,
                                'memory_current': mem, 'active_s': round(act, 1), 'cl308': self.cl308_stage()})
        if not ok and not self.stop_reason:
            self.stop_reason = 'admission refused before %s: %s' % (what, reason)
        return ok, reason

    # ------------------------------------------------------------------ monitor
    def monitor(self):
        last_ep = 0
        while self.mon_on:
            try:
                total = int(self.cg('memory.current') or 0)
                cur = self.nonreclaimable()
                self.peak_nonreclaim = max(getattr(self, 'peak_nonreclaim', 0), cur)
                peak = int(self.cg('memory.peak') or 0)
                ev = self.cg('memory.events') or ''
                oom = sum(int(x.split()[1]) for x in ev.splitlines() if x.split()[0] in ('oom', 'oom_kill'))
                self.peak = max(self.peak, peak, total)
                dk, dd = self.disk_ok()
                sw = self.swap_total()
                self.samples.append((round(time.time() - self.t_start, 1), cur))
                if len(self.samples) > 20000:
                    self.samples = self.samples[::2]
                bad = None
                if cur >= MEM_STOP:
                    bad = 'memory %d >= %d (predicted breach of 12 GB)' % (cur, MEM_STOP)
                elif oom:
                    bad = 'cgroup OOM event'
                elif not dk:
                    bad = 'disk floor'
                elif sw != 0:
                    bad = 'host swap appeared'
                elif self.active_s() > float(self.cfg['active_limit_s']):
                    bad = 'active time limit'
                if time.time() - last_ep > 60:
                    last_ep = time.time()
                    tr = self.training_ok()
                    self.epochs_seen = tr
                    if not tr['ok']:
                        self.L('training guard: yield at the next safe point (%s)' % json.dumps(tr)[:200])
                        self.yield_requested = True
                if bad and not self.stop_reason:
                    self.stop_reason = bad
                    self.L('STOP: %s' % bad)
                    self.kill_all()
            except Exception as e:
                self.L('monitor error %s' % type(e).__name__)
            time.sleep(5)

    yield_requested = False

    def kill_all(self):
        with self.lock:
            for name, p in list(self.children.items()):
                if p.poll() is None:
                    try:
                        os.killpg(p.pid, signal.SIGKILL)
                    except OSError:
                        pass

    # ------------------------------------------------------------------ views
    def authenticate_members(self):
        """Authenticate every member that a view exposes (bound index digests -> named members) and pin identity."""
        c = self.cfg
        files = {}
        idx = os.path.join(c['cache_root'], 'WINDOWS.jsonl')
        if sha(idx) != c['cache_index_sha256']:
            raise RuntimeError('cache index digest')
        files[idx] = c['cache_index_sha256']
        with open(idx, encoding='utf-8') as f:
            rows = [json.loads(x) for x in f if x.strip()]
        for r in rows:
            for k, h in (('meta_file', 'meta_sha256'), ('npz_file', 'npz_sha256')):
                rel = r[k]
                if rel.startswith('/') or '..' in rel.split('/'):
                    raise RuntimeError('cache member name')
                files[os.path.join(c['cache_root'], rel)] = r[h]
        for s, sc in c['ledgers'].items():
            for nm, h in (('HEADER.json', sc['header_sha256']), ('INDEX.json', sc['index_sha256'])):
                p = os.path.join(sc['root'], nm)
                if sha(p) != h:
                    raise RuntimeError('ledger %s %s digest' % (s, nm))
                files[p] = h
            with open(os.path.join(sc['root'], 'INDEX.json'), encoding='utf-8') as f:
                for r in json.load(f):
                    rel = r['file']
                    if rel.startswith('/') or '..' in rel.split('/'):
                        raise RuntimeError('ledger member name')
                    files[os.path.join(sc['root'], rel)] = r['sha256']
        bad = 0
        pins = {}
        for p, h in files.items():
            st = os.lstat(p)
            import stat as S_
            if not S_.S_ISREG(st.st_mode) or sha(p) != h:
                bad += 1
                continue
            pins[p] = (st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns)
        csv = {}
        for nm, (p, h) in c['csv'].items():
            if sha(p) != h:
                bad += 1
            csv[p] = h
        if sha(c['control_checks']) != c['control_checks_sha256']:
            bad += 1
        self.data_files = sorted(files)
        self.csv_files = sorted(csv)
        self.pins = pins
        self.auth = {'members': len(files), 'csv': len(csv), 'failed': bad}
        self.L('authenticated %d data members, %d CSVs, control; failures %d' % (len(files), len(csv), bad))
        return bad == 0

    def base_args(self, home, tmp):
        c = self.cfg
        a = ['--unshare-all', '--new-session', '--die-with-parent', '--cap-drop', 'ALL', '--clearenv',
             '--ro-bind', '/usr', '/usr', '--symlink', 'usr/lib', '/lib', '--symlink', 'usr/lib64', '/lib64',
             '--symlink', 'usr/bin', '/bin', '--symlink', 'usr/sbin', '/sbin']
        for e in ('/etc/ld.so.cache', '/etc/passwd', '/etc/group', '/etc/nsswitch.conf', '/etc/localtime'):
            a += ['--ro-bind', e, e]
        a += ['--proc', '/proc', '--dev', '/dev', '--ro-bind', '/sys', '/sys', '--ro-bind', c['env_dir'], c['env_dir'],
              '--bind', home, home, '--bind', tmp, '/tmp', '--chdir', home]
        env = {'HOME': home, 'TMPDIR': '/tmp', 'PATH': c['env_dir'] + '/bin:/usr/bin:/bin', 'LANG': 'C.UTF-8',
               'PYTHONDONTWRITEBYTECODE': '1', 'OMP_NUM_THREADS': '4', 'MKL_NUM_THREADS': '4', 'OPENBLAS_NUM_THREADS': '4',
               'CUDA_VISIBLE_DEVICES': '', 'MPLCONFIGDIR': home + '/mpl', 'XDG_CACHE_HOME': home + '/xdg'}
        if c.get('coverage'):
            env['CL307_COV'] = '1'
        for k, v in env.items():
            a += ['--setenv', k, v]
        return a

    def view_args(self, kind, phase):
        c = self.cfg
        root = os.path.join(self.W, 'phases', phase)
        home, tmp = os.path.join(root, 'home'), os.path.join(root, 'tmp')
        os.makedirs(home)
        os.makedirs(tmp)
        a = self.base_args(home, tmp)
        data = list(self.data_files) if kind in ('ref', 'port') else []
        if kind in ('port', 'adj'):
            data += self.csv_files
        if kind == 'adj':
            data.append(c['control_checks'])
        self._view_data = data
        if kind not in ('ref', 'port'):
            for p in data:
                a += ['--ro-bind', p, p]
        cd = c['code_dir']
        files = {'ref': ['cl307_ref.py', 'cl307_env.py', 'cl307_probe.py', 'cl307_cov.py'],
                 'port': ['cl307_hooks.py', 'cl307_env.py', 'cl307_portrun.py', 'cl307_probe.py', 'cl307_cov.py'],
                 'adj': ['cl307_adj.py', 'cl307_adjport.py', 'cl307_adjmain.py', 'cl307_guard.py', 'cl307_env.py', 'cl307_probe.py', 'cl307_cov.py'],
                 'fix': ['cl307_fixtures.py', 'cl307_ref.py', 'cl307_adj.py', 'cl307_adjport.py', 'cl307_guard.py', 'cl307_env.py',
                         'cl307_synth.py', 'cl307_probe.py', 'cl307_cov.py'],
                 'probe': ['cl307_probe.py', 'cl307_cov.py']}[kind]
        for fn in files:
            a += ['--ro-bind', os.path.join(cd, fn), os.path.join(cd, fn)]
        dirs = {'ref': [], 'port': [c['port_dir'], c['cl131_dir'], c['cl162_dir']], 'adj': [],
                'fix': [c['port_dir'], c['cl131_dir'], c['cl162_dir']], 'probe': []}[kind]
        for d in dirs:
            a += ['--ro-bind', d, d]
        if kind == 'port':
            a += ['--setenv', 'PYTHONPATH', os.path.dirname(c['cl131_dir']) + ':' + os.path.dirname(c['cl162_dir'])]
        if kind == 'fix':
            a += ['--setenv', 'PYTHONPATH', os.path.dirname(c['cl131_dir']) + ':' + os.path.dirname(c['cl162_dir'])]
        return a, root

    def spawn(self, name, kind, argv_py, pass_fds=(), extra_binds=()):
        args, root = self.view_args(kind, name)
        for src, dst, rw in extra_binds:
            args += ['--bind' if rw else '--ro-bind', src, dst]
        data = self._view_data
        n_mounts = args.count('--ro-bind') + args.count('--bind') + (len(data) if kind in ('ref', 'port') else 0)
        if kind in ('ref', 'port'):
            # many individual file mounts: built by cl307_nsview.py in a private namespace, then the same bwrap
            vroot = os.path.join(self.W, 'views', name, 'root')
            os.makedirs(vroot)
            groups = sorted({self.group_of(p) for p in data})
            spec = {'root': vroot, 'files': {p: (list(self.pins[p]) if p in self.pins else self.pin_now(p)) for p in data},
                    'groups': groups, 'bwrap_args': args, 'argv': [self.cfg['python']] + argv_py}
            sp = os.path.join(self.W, 'views', name, 'spec.json')
            with open(sp, 'x', encoding='utf-8') as f:
                json.dump(spec, f)
            cmd = [self.cfg['python'], '-I', '-B', os.path.join(self.cfg['code_dir'], 'cl307_nsview.py'), sp]
            p = subprocess.Popen(cmd, pass_fds=tuple(pass_fds), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                 stderr=subprocess.PIPE, start_new_session=True, close_fds=True)
        else:
            r, w = os.pipe()
            blob = b'\0'.join(x.encode('utf-8') for x in args) + b'\0'
            tw = threading.Thread(target=lambda: (self._write_all(w, blob), os.close(w)))
            tw.start()
            cmd = ['bwrap', '--args', str(r), self.cfg['python']] + argv_py
            p = subprocess.Popen(cmd, pass_fds=tuple(pass_fds) + (r,), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                 stderr=subprocess.PIPE, start_new_session=True, close_fds=True)
            os.close(r)
            tw.join()
        with self.lock:
            self.children[name] = p
        for stream in (p.stdout, p.stderr):
            threading.Thread(target=self._drain, args=(name, stream), daemon=True).start()
        self.phase_times[name] = {'start': now(), 'active_at_start_s': round(self.active_s(), 1)}
        self.L('spawned %s (%s view, %d mounts)' % (name, kind, n_mounts))
        return p

    def group_of(self, p):
        c = self.cfg
        roots = [c['cache_root']] + [v['root'] for v in c['ledgers'].values()] + sorted({os.path.dirname(x[0]) for x in c['csv'].values()})
        for r in roots:
            if p.startswith(r.rstrip('/') + '/'):
                return r
        raise RuntimeError('file outside every data group')

    @staticmethod
    def pin_now(p):
        st = os.stat(p)
        return [st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns]

    @staticmethod
    def _write_all(fd, blob):
        mv = memoryview(blob)
        while len(mv):
            k = os.write(fd, mv)
            mv = mv[k:]

    def _drain(self, name, stream):
        for raw in iter(stream.readline, b''):
            self.log.add('CL307-CHILD %s %s' % (name, G.safe_line(raw.decode('utf-8', 'replace'))[:300]))

    def wait_child(self, name):
        p = self.children[name]
        rc = p.wait()
        self.phase_times[name]['end'] = now()
        self.phase_times[name]['rc'] = rc
        self.L('%s exited rc=%s' % (name, rc))
        return rc

    # ------------------------------------------------------------------ denial probes
    def probes(self):
        """Harmless out-of-view fixtures: a denied file, an inherited handle that must not cross, process views."""
        fx_dir = os.path.join(self.W, 'denial_fixture')
        os.makedirs(fx_dir)
        fx = os.path.join(fx_dir, 'STAND-IN_out_of_view.txt')
        with open(fx, 'x') as f:
            f.write('harmless fixture\n')
        hold = os.open(fx, os.O_RDONLY)              # inheritable only if passed; close_fds must drop it
        os.set_inheritable(hold, True)
        res = {}
        for kind in ('ref', 'port', 'adj', 'fix'):
            r, w = os.pipe()
            p = self.spawn('probe_%s' % kind, kind, ['-I', '-B', os.path.join(self.cfg['code_dir'], 'cl307_probe.py'), fx, str(w), str(hold)],
                           pass_fds=(w,))
            os.close(w)
            msg = read_json_frame(r)
            os.close(r)
            self.wait_child('probe_%s' % kind)
            res[kind] = msg
        # positive control: the same probe with the handle deliberately passed and the fixture deliberately bound
        r, w = os.pipe()
        p = self.spawn('probe_control', 'probe', ['-I', '-B', os.path.join(self.cfg['code_dir'], 'cl307_probe.py'), fx, str(w), str(hold)],
                       pass_fds=(w, hold), extra_binds=((fx, fx, False),))
        os.close(w)
        ctrl = read_json_frame(r)
        os.close(r)
        self.wait_child('probe_control')
        os.close(hold)
        clean = all(m and m.get('confined') for m in res.values())
        detects = bool(ctrl and not ctrl.get('confined') and ctrl.get('fixture_readable') and ctrl.get('inherited_handle_open'))
        self.denial = {'views': res, 'positive_control': ctrl, 'all_confined': clean, 'positive_control_detected': detects}
        self.g.json('STAND-IN_denial.json', self.denial)
        return clean and detects

    # ------------------------------------------------------------------ main flow
    def run(self):
        c = self.cfg
        threading.Thread(target=self.monitor, daemon=True).start()
        pre = {'started': now(), 'cgroup': self.cgroup, 'memory.max': self.cg('memory.max'), 'memory.swap.max': self.cg('memory.swap.max'),
               'pids.max': self.cg('pids.max'), 'swap_total_kB': self.swap_total(), 'disk': self.disk_ok()[1],
               'filesystems': {p: {'fsid': os.statvfs(p).f_fsid, 'free': self.free(p)} for p in
                               ('/home', self.T, c['training_ckpt_dir'], c['evo_mount'])},
               'training': self.training_ok(), 'training_baseline_source': c['training_baseline_source'],
               'cl308': self.cl308_stage(), 'affinity': sorted(os.sched_getaffinity(0)), 'nice': os.nice(0)}
        self.g.json('STAND-IN_preflight.json', pre)
        mm = pre['memory.max']
        ok = mm not in (None, 'max') and MEM_LIMIT - 1_000_000 <= int(mm) <= MEM_LIMIT and pre['memory.swap.max'] == '0' and pre['swap_total_kB'] == 0
        if not ok:
            return self.finish('HOLD: task-owned memory limit / swap exclusion not established')
        if not self.authenticate_members():
            return self.finish('HOLD: input authentication failed')
        if not self.probes():
            return self.finish('HOLD: isolation probe failed')
        # pipes to the adjudicator
        P = {k: os.pipe() for k in ('ref', 'ctl_in', 'ctl_out', 'fix')}
        for ph in ('triplet', 'fault1', 'fault2', 'fault3', 'fault4'):
            for k in ('obs', 'gate', 'wrk'):
                P['%s_%s' % (ph, k)] = os.pipe()
        adj_cfg = dict(c['adj'], out_dir=self.art, home_path=self.art,
                       fd={'ref': P['ref'][0], 'ctl_in': P['ctl_in'][0], 'ctl_out': P['ctl_out'][1]},
                       port_out={ph: os.path.join(self.W, 'phases', ph, 'out') for ph in ('triplet', 'fault1')})
        adj_cfg['phase_fd'] = {ph: {'obs': P['%s_obs' % ph][0], 'gate': P['%s_gate' % ph][1], 'wrk': P['%s_wrk' % ph][0]}
                               for ph in ('triplet', 'fault1', 'fault2', 'fault3', 'fault4')}
        adj_cfg['fix_fd'] = P['fix'][0]
        cp = os.path.join(self.W, 'adj_config.json')
        with open(cp, 'x', encoding='utf-8') as f:
            json.dump(adj_cfg, f)
        adj_fds = [P['ref'][0], P['ctl_in'][0], P['ctl_out'][1], P['fix'][0]] + \
                  [P['%s_%s' % (ph, k)][0 if k != 'gate' else 1] for ph in ('triplet', 'fault1', 'fault2', 'fault3', 'fault4') for k in ('obs', 'gate', 'wrk')]
        port_out_binds = [(os.path.join(self.W, 'phases', ph), os.path.join(self.W, 'phases', ph), False)
                          for ph in ('triplet', 'fault1')]
        for d, _, _ in port_out_binds:
            os.makedirs(os.path.join(d, 'out_parent_marker'), exist_ok=True)
        self.ctl_w, self.ctl_r = P['ctl_in'][1], P['ctl_out'][0]
        self.adj_phase_fd = adj_cfg['phase_fd']
        # ---- count estimate and timing (port, one seed, one outer fold) before launch
        ok, why = self.admit('timing')
        if not ok:
            return self.finish('DEFER before timing: %s' % why)
        tim = self.timing_phase()
        proj = self.projection(tim)
        self.g.json('STAND-IN_estimate.json', proj)
        if not proj['within_limits']:
            return self.finish('DEFER: projected use exceeds the 8 h / 12 GB limits (sample and grids intact)')
        # ---- adjudicator and reference
        self.spawn('adjudicator', 'adj', ['-I', '-B', os.path.join(c['code_dir'], 'cl307_adjmain.py'), cp], pass_fds=adj_fds,
                   extra_binds=port_out_binds + [(cp, cp, False), (self.art, self.art, True)])
        for fdn in adj_fds:
            os.close(fdn)
        ok, why = self.admit('reference')
        if not ok:
            return self.finish('DEFER before reference: %s' % why, adj=True)
        ref_cfg = os.path.join(self.W, 'ref_config.json')
        with open(ref_cfg, 'x', encoding='utf-8') as f:
            json.dump(c['ref'], f)
        self.spawn('reference', 'ref', ['-I', '-B', os.path.join(c['code_dir'], 'cl307_ref.py'), ref_cfg, str(P['ref'][1])],
                   pass_fds=(P['ref'][1],), extra_binds=((ref_cfg, ref_cfg, False),))
        os.close(P['ref'][1])
        rc = self.wait_child('reference')
        ev = read_json_frame(self.ctl_r)
        self.L('adjudicator: %s' % json.dumps(ev)[:300])
        if rc != 0 or not ev or not ev.get('ok'):
            return self.finish('HOLD: reference not sealed (rc %s)' % rc, adj=True)
        self.targets = ev
        # ---- fixtures
        ok, why = self.admit('fixtures')
        if not ok:
            return self.finish('DEFER before fixtures: %s' % why, adj=True)
        fxc = os.path.join(self.W, 'fixtures_config.json')
        fx_work = os.path.join(self.W, 'phases', 'fixtures', 'work')
        with open(fxc, 'x', encoding='utf-8') as f:
            json.dump({'port_dir': c['port_dir'], 'ref_dir': c['code_dir'], 'work': fx_work, 'fd': P['fix'][1], 'workers': 8, 'synth_n': 150}, f)
        frame_json(self.ctl_w, {'cmd': 'fixtures', 'fd': adj_cfg['fix_fd']})
        self.spawn('fixtures', 'fix', ['-B', '-s', os.path.join(c['code_dir'], 'cl307_fixtures.py'), fxc], pass_fds=(P['fix'][1],),
                   extra_binds=((fxc, fxc, False), (os.path.dirname(fx_work), os.path.dirname(fx_work), True)))
        os.close(P['fix'][1])
        self.wait_child('fixtures')
        ev = read_json_frame(self.ctl_r)
        self.L('fixtures: %s' % json.dumps(ev)[:300])
        # ---- clean observed triplet
        rc = self.port_phase('triplet', 'run', P, mode_adj='clean')
        # ---- faults (only after a clean observed triplet without unexpected failure)
        clean_ff = (getattr(self, 'phase_done', None) or {}).get('first_failure')
        if clean_ff or rc != 0:
            self.L('faults not started: first failure %s, triplet rc %s' % (clean_ff, rc))
            return self.finish('HOLD: first failure in the clean observed triplet', adj=True)
        for i in (1, 2, 3, 4):
            if self.stop_reason:
                break
            self.port_phase('fault%d' % i, 'fault%d' % i, P, mode_adj='fault')
        return self.finish(None, adj=True)

    def timing_phase(self):
        c = self.cfg
        r_obs, w_obs = os.pipe()
        r_gate, w_gate = os.pipe()
        out = os.path.join(self.W, 'phases', 'timing', 'out')
        cfgp = os.path.join(self.W, 'timing_config.json')
        with open(cfgp, 'x', encoding='utf-8') as f:
            json.dump({'port_dir': c['port_dir'], 'config': c['port_config'], 'mode': 'timing', 'out': out, 'seed': 20261006,
                       'outer_fold': 0, 'fd': {'obs': w_obs, 'gate': r_gate, 'wrk': None}, 'sample_k': [],
                       'cl131_parent': os.path.dirname(c['cl131_dir']), 'cl162_parent': os.path.dirname(c['cl162_dir'])}, f)
        t0 = time.time()
        self.spawn('timing', 'port', ['-B', '-s', os.path.join(c['code_dir'], 'cl307_portrun.py'), cfgp], pass_fds=(w_obs, r_gate),
                   extra_binds=((cfgp, cfgp, False),))
        os.close(w_obs)
        os.close(r_gate)
        payload = None
        while True:
            pre = read_exact(r_obs, 8)
            if pre is None:
                break
            head = json.loads(read_exact(r_obs, int.from_bytes(pre, 'little')).decode('utf-8'))
            for a in head.get('arrays', []):
                if a['n']:
                    read_exact(r_obs, a['n'])                 # digests only in timing mode; bytes discarded unread
            if head['name'] == 'timing_payload':
                payload = head['meta']['payload']
            if head['name'] == 'GATE':
                ok, why = self.admit('timing gate %s' % head['meta'].get('gate'))
                frame_json(w_gate, {'admit': ok})
        rc = self.wait_child('timing')
        os.close(r_obs)
        os.close(w_gate)
        self.timing = {'payload': payload, 'rc': rc, 'wall_s': round(time.time() - t0, 1)}
        self.g.json('STAND-IN_TIMING_C.json', self.timing)
        return self.timing

    def projection(self, tim):
        c = self.cfg
        p = (tim or {}).get('payload') or {}
        st = p.get('stats', {})
        core = float(st.get('seconds', {}).get('core', 0) or 0) + float(st.get('seconds', {}).get('ledger', 0) or 0)
        one_seed_all_folds = core * 1.0 + float(st.get('seconds', {}).get('core', 0) or 0) * 4.0     # pass 2 and fits scale ~ folds
        est = {'timing_payload': p, 'timing_wall_s': (tim or {}).get('wall_s'),
               'assumptions': 'one seed, all folds ~ ledger + 5 x (core at one fold); observed triplet = 6 seed runs + observer overhead 1.3; reference = 2 seed runs; faults = 2 one-fold core runs + 2 short; fixtures 10 min; verdict 10 min',
               'counts': c.get('count_estimate')}
        triplet = 6 * one_seed_all_folds * 1.3
        ref = 2 * one_seed_all_folds * 1.3
        faults = 2 * core * 1.3 + 600
        total = self.active_s() + triplet + ref + faults + 1200
        est.update(projected_active_s=round(total, 1), projected_components_s={'triplet': round(triplet), 'reference': round(ref),
                                                                                'faults': round(faults), 'fixtures_and_verdict': 1200},
                   limit_s=float(c['active_limit_s']), peak_memory_estimate_bytes=int(c['peak_memory_estimate']),
                   memory_limit_bytes=MEM_LIMIT)
        est['within_limits'] = total < float(c['active_limit_s']) and int(c['peak_memory_estimate']) < MEM_LIMIT
        return est

    def port_phase(self, name, mode, P, mode_adj):
        c = self.cfg
        ok, why = self.admit(name)
        if not ok:
            return None
        out = os.path.join(self.W, 'phases', name, 'out')
        cfgp = os.path.join(self.W, '%s_config.json' % name)
        fd = {'obs': P['%s_obs' % name][1], 'gate': P['%s_gate' % name][0], 'wrk': P['%s_wrk' % name][1]}
        fm = self.fault_meta(name)
        conf = {'port_dir': c['port_dir'], 'config': c['port_config'], 'mode': mode, 'out': out, 'fd': fd,
                'sample_k': self.targets.get('sample_k', []), 'cl131_parent': os.path.dirname(c['cl131_dir']),
                'cl162_parent': os.path.dirname(c['cl162_dir']), 'fault': fm}
        if mode in ('fault2', 'fault3'):
            conf['seed'], conf['outer_fold'] = 20261006, fm['outer_fold']
        with open(cfgp, 'x', encoding='utf-8') as f:
            json.dump(conf, f)
        binds = [(cfgp, cfgp, False)]
        os.makedirs(os.path.join(self.W, 'phases', name), exist_ok=True)
        if mode == 'fault4':
            run1 = os.path.join(self.W, 'phases', 'triplet', 'out', 'STAND-IN_RUN_1')
            binds.append((run1, run1, False))
        frame_json(self.ctl_w, {'cmd': 'phase', 'name': name, 'mode': mode_adj, 'obs': self.adj_fd(name, 'obs'),
                                'gate': self.adj_fd(name, 'gate'), 'wrk': self.adj_fd(name, 'wrk'), 'fault_meta': fm})
        self.spawn(name, 'port', ['-B', '-s', os.path.join(c['code_dir'], 'cl307_portrun.py'), cfgp],
                   pass_fds=(fd['obs'], fd['gate'], fd['wrk']), extra_binds=binds + [(os.path.join(self.W, 'phases', name),
                                                                                     os.path.join(self.W, 'phases', name), True)])
        for k in ('obs', 'gate', 'wrk'):
            os.close(fd[k])
        th = threading.Thread(target=self.ctl_loop, args=(name,), daemon=True)
        self.phase_done = None
        th.start()
        rc = self.wait_child(name)
        th.join()
        frame_json(self.ctl_w, {'cmd': 'port_exit', 'name': name, 'rc': rc})
        read_json_frame(self.ctl_r)
        return rc

    def adj_fd(self, ph, k):
        return self.adj_phase_fd[ph][k]

    def ctl_loop(self, name):
        """Serve the adjudicator's admission requests for one port phase until it reports phase_done."""
        while True:
            m = read_json_frame(self.ctl_r)
            if m is None:
                return
            if m.get('req') == 'admit':
                ok, why = (False, 'yield requested by the training guard') if self.yield_requested else \
                    self.admit('%s gate %s %s %s' % (name, m.get('gate'), m.get('attempt'), m.get('seed')))
                frame_json(self.ctl_w, {'admit': ok, 'reason': why})
            elif m.get('event') == 'phase_done':
                self.phase_done = m
                self.L('phase %s done: %s' % (name, json.dumps(m)[:300]))
                return

    def fault_meta(self, name):
        fm = dict((getattr(self, 'targets', {}) or {}).get('fault_meta', {}).get(name, {}))
        if name == 'fault4':
            fm['run1_dir'] = os.path.join(self.W, 'phases', 'triplet', 'out', 'STAND-IN_RUN_1')
        return fm

    def finish(self, reason, adj=False):
        self.mon_on = False
        if reason:
            self.L('finish: %s' % reason)
        res = {'started': datetime.datetime.fromtimestamp(self.t_start).astimezone().isoformat(timespec='seconds'), 'finished': now(),
               'wall_s': round(time.time() - self.t_start, 1), 'waited_s': round(self.waited, 1), 'active_s': round(self.active_s(), 1),
               'waits': self.waits, 'peak_memory_bytes': max(self.peak, int(self.cg('memory.peak') or 0)),
               'peak_memory_note': 'peak_memory_bytes = cgroup memory.peak (includes clean page cache, which the kernel reclaims under the 12 GB cap); peak_nonreclaimable_bytes = sampled anon + shmem + kernel + dirty/writeback + mapped file',
               'peak_nonreclaimable_bytes': getattr(self, 'peak_nonreclaim', None),
               'memory_limit_bytes': MEM_LIMIT, 'stop_reason': self.stop_reason or reason, 'phases': self.phase_times,
               'admissions': self.admissions, 'training': self.training_ok(), 'disk_end': self.disk_ok()[1],
               'memory_samples_n': len(self.samples), 'auth': getattr(self, 'auth', None)}
        if adj and 'adjudicator' in self.children and self.children['adjudicator'].poll() is None:
            frame_json(self.ctl_w, {'cmd': 'finalize', 'resources': res, 'resource_stop': bool(self.stop_reason)})
            ev = read_json_frame(self.ctl_r)
            self.L('verdict event: %s' % json.dumps(ev)[:400])
            self.wait_child('adjudicator')
            res['verdict_event'] = ev
        self.g.json('STAND-IN_resources.json', res)
        self.kill_all()
        return 0


def main(argv):
    with open(argv[1], encoding='utf-8') as f:
        cfg = json.load(f)
    s = Sup(cfg)
    if cfg.get('coverage'):
        os.environ['CL307_COV'] = '1'
        import cl307_cov
        cl307_cov.start('supervisor', cfg['work_dir'])
    try:
        return s.run()
    except Exception as e:
        tb = e.__traceback__
        while tb is not None and tb.tb_next is not None:
            tb = tb.tb_next
        s.L('FAIL %s at line %s' % (type(e).__name__, tb.tb_lineno if tb else '?'))
        s.stop_reason = s.stop_reason or 'supervisor exception %s' % type(e).__name__
        s.kill_all()
        try:
            s.finish('HOLD: supervisor exception')
        except Exception:
            pass
        return 4


if __name__ == '__main__':
    sys.exit(main(sys.argv))
