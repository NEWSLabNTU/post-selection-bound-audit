"""Resume only after the bound seed's recorded normal completion."""

RESERVE = 400_000_000_000
RECOVERY = OLD / 'resume_binding_r3.json'


def recovery():
    raw = RECOVERY.read_bytes()
    if RECOVERY.resolve(strict=True) != RECOVERY or hashlib.sha256(raw).hexdigest() != RECOVERY_SHA:
        raise ValueError('Recovery manifest identity changed')
    return json.loads(raw)


def require_normal_completion():
    if guard() != 'normal_completion':
        raise ValueError('Supplement 11 keeps relay paused while the bound seed is active')


def batch_folder(batch, attempt):
    if not re.fullmatch(r'train-s02-batch-00(?:1[2-9]|20)', batch) or attempt not in ('1', '2'):
        raise ValueError('Resume scope starts at batch 0012')
    folder = ROOT / f'{batch}-a{attempt}'
    if folder.exists() and folder.resolve(strict=True) != folder:
        raise ValueError('Resume folder escapes the task root')
    return folder


def completed(batch):
    plan = recovery()
    expected = plan['files'][batch]
    if batch in plan['verified']:
        item = plan['verified'][batch]
        path = Path(item['receipt'])
        raw = path.read_bytes()
        if path.resolve(strict=True) != path or hashlib.sha256(raw).hexdigest() != item['receipt_sha256']:
            raise ValueError('Previously completed batch receipt changed')
        doc = json.loads(raw)
        paths = item['paths']
    else:
        candidates = [batch_folder(batch, str(a)) / 'complete.json' for a in (1, 2)]
        matches = [path for path in candidates if path.is_file()]
        if not matches:
            return None
        if len(matches) != 1:
            raise ValueError('Batch completion is ambiguous')
        doc = read_json(matches[0])
        paths = doc['paths']
    if doc['files'] != expected or set(paths) != set(FILES):
        raise ValueError('Completed batch differs from the source manifest')
    for name, value in paths.items():
        path = Path(value)
        if path.resolve(strict=True) != path or path.stat().st_size != expected[name]['bytes']:
            raise ValueError('Completed output path or size changed')
    return {**doc, 'paths': paths}


def space_check():
    plan = recovery()
    pending = [batch for batch in plan['files'] if batch not in plan['verified'] and completed(batch) is None]
    assembly = sum(info['bytes'] for batch in pending for info in plan['files'][batch].values())
    missing = 0
    retained_bytes = 0
    residual_bytes = 0
    for batch in pending:
        folder = batch_folder(batch, '1')
        for name, fact in plan['files'][batch].items():
            for offset in range(0, fact['bytes'], CHUNK):
                size = min(CHUNK, fact['bytes'] - offset)
                if receipt(folder, name, offset).is_file():
                    rec, _ = retained(folder, name, offset)
                    if rec['bytes'] != size:
                        raise ValueError('Retained range length changed')
                else:
                    missing += size
        for attempt in ('1', '2'):
            current = batch_folder(batch, attempt)
            if not current.exists():
                continue
            for stream in (current / 'streams').iterdir():
                if stream.resolve(strict=True) != stream or not stream.is_file():
                    raise ValueError('Unexpected range object identity')
                retained_bytes += stream.stat().st_size
            for path in current.iterdir():
                if re.fullmatch(r'(?:copy-[0-9]+-)?(?:0\.h5|file_list\.pkl|record_digests\.jsonl)', path.name):
                    if path.resolve(strict=True) != path:
                        raise ValueError('Residual output escapes the task root')
                    residual_bytes += path.stat().st_size
    free = shutil.disk_usage(OLD).free
    # Existing bytes consume current disk space. New demand includes missing
    # ranges and two fresh assembly copies for the single whole-file retry.
    required_free = RESERVE + missing + 2 * assembly
    result = {'free_bytes': free, 'retained_range_bytes': retained_bytes, 'residual_assembly_bytes': residual_bytes,
              'missing_range_bytes': missing, 'remaining_output_bytes': assembly,
              'required_free_bytes': required_free,
              'required_total_capacity': retained_bytes + residual_bytes + required_free,
              'available_total_capacity': retained_bytes + residual_bytes + free}
    if free < required_free:
        raise ValueError('142 lacks space for retained objects, residuals and fresh outputs plus reserve')
    return result


def open_batch(folder, config):
    require_normal_completion()
    plan = recovery()
    batch = folder.name.rsplit('-a', 1)[0]
    if config['files'] != plan['files'][batch] or config['prefix']:
        raise ValueError('Resume input differs from the bound source manifest')
    capacity = space_check()
    if not folder.exists():
        ROOT.mkdir(exist_ok=True, mode=0o700)
        folder.mkdir(mode=0o700)
        (folder / 'receipts').mkdir(mode=0o700)
        (folder / 'streams').mkdir(mode=0o700)
        put(folder / 'binding.json', config)
    if read_json(folder / 'binding.json') != config:
        raise ValueError('Existing source binding differs')
    baseline = plan['original_baseline'] if batch.endswith('0012') else mark()
    return {'baseline': baseline, 'received': sorted(path.name for path in (folder / 'receipts').glob('*.json')),
            'complete': completed(batch) is not None, 'space': capacity}


def verify(folder, cap, baseline):
    require_normal_completion()
    space_check()
    config = read_json(folder / 'binding.json')
    batch = folder.name.rsplit('-a', 1)[0]
    if batch.endswith('0012') and baseline != recovery()['original_baseline']:
        raise ValueError('The original batch 0012 baseline changed')
    if (folder / 'complete.json').is_file():
        return read_json(folder / 'complete.json')
    if not FLOOR <= cap <= CAP:
        raise ValueError('Verification rate is outside its authorized envelope')
    paths = {}
    readings = []
    for name, fact in config['files'].items():
        physical = folder / name
        if physical.exists():
            physical = folder / f'copy-{time.time_ns()}-{name}'
        window = GuardWindow(folder, baseline, cap, 'assembly')
        with physical.open('xb') as output:
            for offset in range(0, fact['bytes'], CHUNK):
                require_normal_completion()
                size = min(CHUNK, fact['bytes'] - offset)
                rec, path = retained(folder, name, offset)
                if rec['bytes'] != size:
                    raise ValueError('Retained chunk length differs from the source manifest')
                with path.open('rb') as source:
                    actual = read_slice(source, size, output, cap)
                if actual != rec['sha256']:
                    raise ValueError('Retained chunk SHA-256 differs during assembly')
                cap = window.assess(name, offset, offset + size)
            output.flush()
            os.fsync(output.fileno())
        readings.extend(window.rows)
        window = GuardWindow(folder, baseline, cap, 'readback')
        digest = hashlib.sha256()
        with physical.open('rb') as stream:
            for offset in range(0, fact['bytes'], CHUNK):
                size = min(CHUNK, fact['bytes'] - offset)
                require_normal_completion()
                start = time.monotonic()
                for position in range(0, size, BLOCK):
                    require_normal_completion()
                    data = stream.read(min(BLOCK, size - position))
                    if len(data) != min(BLOCK, size - position):
                        raise ValueError('Assembled file is truncated')
                    digest.update(data)
                    time.sleep(max(0, (position + len(data)) / cap - (time.monotonic() - start)))
                cap = window.assess(name, offset, offset + size)
            if stream.read(1):
                raise ValueError('Assembled file has extra bytes')
        readings.extend(window.rows)
        if digest.hexdigest() != fact['sha256']:
            raise ValueError('Whole-file SHA-256 mismatch: ' + name)
        paths[name] = str(physical)
    result = {'files': config['files'], 'paths': paths, 'guard': readings, 'after': mark()}
    put(folder / 'complete.json', result)
    return result


def main():
    import fcntl

    command, batch, attempt, raw = sys.argv[1:]
    if os.getuid() != UID or OLD.resolve(strict=True) != OLD:
        raise ValueError('Receiver host/account scope differs')
    facts = json.loads(raw)
    if command == 'identity':
        out({'receiver_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             'recovery_sha256': RECOVERY_SHA, 'mode': guard()})
        return
    if command == 'completed':
        if batch not in recovery()['files']:
            raise ValueError('Unknown batch')
        out(completed(batch))
        return
    folder = batch_folder(batch, attempt)
    if command == 'mark':
        out(mark())
        return
    require_normal_completion()
    with (OLD / 'relay_operation_r3.lock').open('ab') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        space_check()
        if command == 'open':
            result = open_batch(folder, facts)
        elif command == 'chunk':
            result = receive(folder, facts)
        elif command == 'verify':
            result = verify(folder, facts['cap'], facts['baseline'])
        else:
            raise ValueError('Unsupported resume command')
        out(result)
