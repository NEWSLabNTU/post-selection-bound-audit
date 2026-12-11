"""Durable window evidence. The original baseline and +10% criterion persist."""


def timing(first=None):
    with TIMING.open('rb') as stream:
        info = os.fstat(stream.fileno())
        if (info.st_dev, info.st_ino) != TIMING_ID or info.st_uid != UID:
            raise ValueError('Bound timing file identity changed')
        start = max(0, info.st_size - 256 * 1024) if first is None else first
        if start < 0 or start > info.st_size:
            raise ValueError('Timing append offset is invalid')
        stream.seek(start)
        data = stream.read(info.st_size - start)
    end = data.rfind(b'\n') + 1
    lines = data[:end].splitlines(keepends=True)
    if first is None:
        lines = lines[1:][-96:]
        if len(lines) != 96:
            raise ValueError('Insufficient completed Wayformer steps')
        start = info.st_size - len(data) + end - sum(map(len, lines))
    values = [json.loads(line)['batch_s'] for line in lines]
    if any(type(value) not in (int, float) or not math.isfinite(value) or value <= 0 for value in values):
        raise ValueError('Invalid Wayformer step duration')
    return {'start_offset': start, 'offset': info.st_size - len(data) + end, 'steps': len(values),
            'median_s': statistics.median(values) if values else None,
            'timing_path': str(TIMING), 'timing_identity': list(TIMING_ID)}


def guard_decision(observation, cap):
    if observation['guard_mode'] == 'normal_completion':
        return 'normal_completion', cap
    if observation['during']['steps'] == 0:
        return 'stop_no_new_steps', cap
    if observation['change'] > 0.10:
        if cap == FLOOR:
            return 'stop_floor_exceeded', cap
        return 'lower_cap', max(FLOOR, int(cap * 0.75))
    return 'continue', cap


def compare(before, baseline):
    mode = guard()
    current = timing(before['offset'])
    change = current['median_s'] / baseline['median_s'] - 1 if current['steps'] else None
    return {'guard_mode': mode, 'change': change, 'during': current, 'baseline': baseline}


class GuardWindow:
    def __init__(self, folder, baseline, cap, phase):
        self.folder = folder
        self.baseline = baseline
        self.cap = cap
        self.phase = phase
        self.previous = mark()
        self.started = time.monotonic()
        self.rows = []

    def assess(self, filename, start, end):
        row = {'at': time.time(), 'request_pid': os.getpid(), 'phase': self.phase,
               'file': filename, 'file_start_offset': start, 'file_end_offset': end,
               'baseline_source': (recovery()['original_baseline_source'] if self.folder.name.startswith('train-s02-batch-0012-')
                                   else {'kind': 'normal_completion_mark', 'batch': self.folder.name}),
               'baseline': self.baseline,
               'timing_path': str(TIMING), 'timing_identity': list(TIMING_ID),
               'before': self.previous, 'current_cap_bytes_per_second': self.cap,
               'elapsed_s': time.monotonic() - self.started}
        error = None
        try:
            row['observation'] = compare(self.previous, self.baseline)
            decision, next_cap = guard_decision(row['observation'], self.cap)
            row.update(decision=decision, next_cap_bytes_per_second=next_cap)
        except (ValueError, OSError, KeyError) as exc:
            error = exc
            row.update(decision='stop_observation_refused', error=str(exc), next_cap_bytes_per_second=self.cap)
        with (self.folder / 'guard_windows_r3.jsonl').open('ab') as stream:
            stream.write((json.dumps(row, sort_keys=True) + '\n').encode())
            stream.flush()
            os.fsync(stream.fileno())
        self.rows.append(row)
        if error is not None:
            raise error
        if row['decision'].startswith('stop_'):
            raise ValueError(row['decision'])
        self.cap = row['next_cap_bytes_per_second']
        self.previous = {'mode': row['observation']['guard_mode'], **row['observation']['during']}
        self.started = time.monotonic()
        return self.cap
