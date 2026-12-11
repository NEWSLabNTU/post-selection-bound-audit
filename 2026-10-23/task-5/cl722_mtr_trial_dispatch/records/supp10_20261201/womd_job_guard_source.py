"""The Supplement 10 job gate, embedded verbatim in the versioned upload tool."""

GROUP = re.compile(r'(?<![A-Za-z0-9_])(F[0-9]+_d([0-9]{2,3})_[A-Za-z0-9_]+?_k[0-9]{2})(?![A-Za-z0-9_])')
CL739 = re.compile(r'/cl131/planted_signal_cl739/|\bcl162\.(?:driver|run)_planted\b')
TRAINING = re.compile(r'(?:^|[/ ])train_entry\.py\b|\btorchrun\b|(?:^| )--mode(?:=| )train\b')
TRACK_PIDS = {1095933, 1095936}
TIMING_FLAGS = {'--timing-jsonl', '--step-timing-jsonl', '--step-timing', '--timing-file', '--timing-path',
                '--timing-json', '--step-log'}
TIMING_KEYS = ('batch_s', 'step_s', 'step_time_s')


def timing_flag(argv):
    values = set()
    for index, arg in enumerate(argv):
        name, has_value, value = arg.partition('=')
        if name in TIMING_FLAGS:
            if not has_value and index + 1 < len(argv):
                value = argv[index + 1]
            if value.startswith('/'):
                values.add(value)
    if len(values) != 1:
        return None
    return next(iter(values))


def classify(pid, argv, gpu):
    command = ' '.join(argv)
    roles = {'pid': pid, 'gpu_compute': gpu, 'cmdline_sha256': sha('\0'.join(argv).encode())}
    if CL739.search(command):
        groups = dict(m.groups() for m in GROUP.finditer(command))
        draw = int(next(iter(groups.values()))) if len(groups) == 1 else None
        roles.update(group_names=sorted(groups), draw=draw,
                     category='cl739_draw_02_or_later' if draw is not None and draw >= 2 else 'cl739_wait')
    elif TRAINING.search(command):
        path = timing_flag(argv)
        roles.update(category='registered_training', timing_path=path)
    else:
        roles['category'] = 'unclassified_wait'
    return roles


def own_activity(uid):
    gpu_output = subprocess.check_output(['nvidia-smi', '--query-compute-apps=pid', '--format=csv,noheader,nounits'],
                                         text=True, timeout=10)
    gpu = {int(l) for l in gpu_output.splitlines() if l.strip().isdigit()}
    process = subprocess.check_output(['ps', '-u', str(uid), '-o', 'pid=,ppid=,args='], text=True, timeout=10)
    for line in process.splitlines():
        fields = line.split(None, 2)
        if len(fields) != 3:
            continue
        pid, parent, preview = int(fields[0]), int(fields[1]), fields[2]
        if pid not in gpu | TRACK_PIDS and not (CL739.search(preview) or TRAINING.search(preview)):
            continue
        try:
            raw = (Path('/proc') / str(pid) / 'cmdline').read_bytes()
        except FileNotFoundError:
            yield {'pid': pid, 'ppid': parent, 'gpu_compute': pid in gpu, 'category': 'exited_during_observation'}
            continue
        except PermissionError:
            yield {'pid': pid, 'ppid': parent, 'gpu_compute': pid in gpu, 'category': 'unclassified_wait',
                   'reason': 'Command-line metadata is unavailable'}
            continue
        row = classify(pid, [a.decode(errors='replace') for a in raw.split(b'\x00') if a], pid in gpu)
        yield {**row, 'ppid': parent}


def timing_rows(stream, start, size, skip_first=False):
    stream.seek(start)
    raw = stream.read(size - start)
    final = raw.rfind(b'\n') + 1
    if skip_first:
        raw = raw[:final].splitlines()[1:]
    else:
        raw = raw[:final].splitlines()
    values = []
    for line in raw:
        try:
            row = json.loads(line)
        except json.JSONDecodeError:
            continue
        if not isinstance(row, dict):
            continue
        numbers = [row[k] for k in TIMING_KEYS if type(row.get(k)) in (int, float) and 0 < row[k] < 3600]
        if numbers:
            values.append(numbers[0])
    return start + final, values


def same_training_timing(path, basis):
    p = Path(path)
    if (not p.is_absolute() or 'cl739' in path.lower() or not re.fullmatch(
            r'[A-Za-z0-9_.-]*(?:timing|step)[A-Za-z0-9_.-]*\.(?:jsonl|ndjson|json)', p.name)):
        raise ValueError('Command lacks an unambiguous per-step timing file')
    if p.resolve(strict=True) != p:
        raise ValueError('Timing file path is not canonical')
    with os.fdopen(os.open(p, os.O_RDONLY | os.O_NOFOLLOW), 'rb') as stream:
        st = os.fstat(stream.fileno())
        if st.st_uid != UID or not stat.S_ISREG(st.st_mode):
            raise ValueError('Per-step file is not a regular owned file')
        identity = [st.st_dev, st.st_ino]
        if basis is None:
            start = max(0, st.st_size - 256 * 1024)
            end, values = timing_rows(stream, start, st.st_size, skip_first=bool(start))
            if len(values) < 8 or time.time() - st.st_mtime > 45:
                raise ValueError('Need at least eight recent job-owned step durations')
            values = values[-96:]
            return {'offset': end, 'identity': identity, 'baseline_median_s': statistics.median(values),
                    'baseline_steps': len(values), 'last_complete_at': time.monotonic()}, None
        start = basis['offset']
        if basis['identity'] != identity or start > st.st_size:
            raise ValueError('Per-step timing identity or append position changed')
        if st.st_size - start > 2 * 1024 * 1024:
            raise ValueError('The unmeasured timing window grew outside its bounded read')
        end, values = timing_rows(stream, start, st.st_size)
        if not values:
            if time.monotonic() - basis['last_complete_at'] > 30:
                raise ValueError('The training process stopped exposing fresh step durations')
            return basis, None
        median = statistics.median(values)
        return {**basis, 'offset': end, 'last_complete_at': time.monotonic()}, {
            'steps': len(values), 'median_s': median, 'relative_delta': median / basis['baseline_median_s'] - 1}


class JobGate:
    """Allow named later CL739 draws and guard other concurrently running training."""

    def __init__(self, phase):
        self.phase = phase
        self.next_check = 0
        self.pause_seconds = 0
        self.cap = CAP
        self.basis = {}
        self.audit = RUNTIME / 'job_classifications_r2.jsonl'
        self.paused = False

    def observe(self):
        rows = sorted(own_activity(UID), key=lambda row: row['pid'])
        blocked = []
        overshoot = []
        timed = set()
        for row in rows:
            category = row['category']
            if category in ('cl739_wait', 'unclassified_wait'):
                blocked.append(row['pid'])
            elif category == 'registered_training':
                pid = row['pid']
                path = row['timing_path']
                key = pid, row['cmdline_sha256'], path
                try:
                    if path is None:
                        raise ValueError('Command line lacks a bound per-step timing path')
                    basis, recent = same_training_timing(path, None if self.paused else self.basis.get(key))
                except (ValueError, OSError) as exc:
                    blocked.append(pid)
                    row.update(disposition='wait', timing_reason=str(exc))
                    continue
                timed.add(key)
                self.basis[key] = basis
                row.update(disposition='guard', baseline_median_s=basis['baseline_median_s'],
                           baseline_steps=basis['baseline_steps'], recent=recent)
                if recent and recent['relative_delta'] > 0.10:
                    overshoot.append(pid)
        self.basis = {key: value for key, value in self.basis.items() if key in timed}
        if timed:
            self.cap = min(self.cap, 12 * 2**20)
        else:
            self.cap = CAP
        enforcing = bool(overshoot and not blocked and not self.paused)
        floor_exceeded = bool(enforcing and self.cap == 2**20)
        if enforcing and not floor_exceeded:
            self.cap = max(2**20, int(self.cap * .75))
        observed = {'at': time.time(), 'phase': self.phase, 'observer_pid': os.getpid(), 'rows': rows,
                    'blocked_pids': blocked, 'over_ten_percent': overshoot, 'cap_bytes_per_second': self.cap,
                    'cap_lowered': bool(enforcing and not floor_exceeded), 'floor_exceeded': floor_exceeded}
        with self.audit.open('ab') as stream:
            put(stream, encode(observed))
        if floor_exceeded:
            raise ValueError('A registered training remains above its 10% step-time line at the minimum cap')
        self.paused = bool(blocked)
        return observed

    def check(self, fd, identity, force=False):
        if not force and time.monotonic() < self.next_check:
            return
        prior = None
        while True:
            mounted(fd, identity)
            obs = self.observe()
            current = obs['blocked_pids']
            if not current:
                if prior:
                    event('SUPP10_WOMD_WAIT_RELEASED', {'phase': self.phase, 'previous_blockers': prior})
                if obs['cap_lowered']:
                    event('SUPP10_WOMD_TIMED_CAP_LOWERED', {'pids': obs['over_ten_percent'], 'new_cap': self.cap})
                break
            if current != prior:
                event('SUPP10_WOMD_CLASSIFIED_WAIT', {'phase': self.phase, 'pids': current,
                      'categories': {r['pid']: r['category'] for r in obs['rows'] if r['pid'] in current}})
                prior = current
            started = time.monotonic()
            time.sleep(30)
            self.pause_seconds += time.monotonic() - started
        self.next_check = time.monotonic() + 4
