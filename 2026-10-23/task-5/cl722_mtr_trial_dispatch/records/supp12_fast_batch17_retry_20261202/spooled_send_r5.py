"""Spool one source range locally before opening the destination SSH stream."""

def request(mode, batch, attempt, facts):
    argv = ['/usr/bin/python3', '-I', '-S', '-B', REMOTE, mode, batch, str(attempt), json.dumps(facts)]
    seconds = 420 if mode == 'chunk' else 90
    if mode == 'verify':
        plan = json.loads((HERE / 'resume_binding_r3.json').read_bytes())
        size = sum(value['bytes'] for value in plan['files'][batch].values())
        seconds = int(2 * size / FLOOR + 600)
    remote = 'timeout --signal=TERM --kill-after=5s ' + str(seconds) + 's nice -n 19 ionice -c3 ' + shlex.join(argv)
    return ssh('142', remote)


def fetch_piece(source, offset, amount):
    shell = ('timeout --signal=TERM --kill-after=5s 300s nice -n 19 ionice -c3 '
             f'dd if={shlex.quote(source)} bs=1048576 skip={offset} count={amount} '
             'iflag=skip_bytes,count_bytes,fullblock status=none')
    try:
        result = subprocess.run(ssh('243', shell), stdin=subprocess.DEVNULL, capture_output=True, timeout=340)
        data, code, error = result.stdout, result.returncode, result.stderr
    except subprocess.TimeoutExpired as exc:
        data, code, error = exc.stdout or b'', 'local_timeout', exc.stderr or b''
    if len(data) > amount:
        raise ValueError('Source range exceeded its requested byte count')
    return data, code, error


def send(batch, attempt, source, name, offset, size, cap):
    folder = HERE / 'source_cache'
    folder.mkdir(exist_ok=True)
    cache = folder / f'{batch}-{name}-{offset}.bin'
    if folder.resolve(strict=True) != folder or (cache.exists() and cache.resolve(strict=True) != cache):
        raise ValueError('Local range cache escapes this run directory')
    received = cache.stat().st_size if cache.exists() else 0
    if received > size:
        raise ValueError('Local cache exceeds the certified range length')
    failures = 0
    with cache.open('ab') as output:
        while received < size:
            amount = min(8 * 2**20, size - received)
            data, code, error = fetch_piece(source, offset + received, amount)
            if data:
                output.write(data)
                output.flush()
                os.fsync(output.fileno())
                received += len(data)
            if len(data) != amount or code != 0:
                failures += 1
                print('SUPP_R5_SOURCE_PARTIAL', json.dumps({'batch': batch, 'offset': offset,
                      'cache_bytes': received, 'expected_bytes': size, 'source_rc': code,
                      'error': error.decode(errors='replace')[-800:]}), flush=True)
                if failures >= 3:
                    raise RouteError('Source range transfer stream ended early after three partial fetches')
                time.sleep(5)
    with cache.open('rb') as stream:
        expected_digest = hashlib.sha256(stream.read()).hexdigest()
    command = {'name': name, 'offset': offset, 'bytes': size, 'cap': cap}
    began = time.monotonic()
    try:
        with cache.open('rb') as stream:
            result = subprocess.run(request('chunk', batch, attempt, command), stdin=stream,
                                    capture_output=True, timeout=450)
    except subprocess.TimeoutExpired:
        # The remote timeout ends its own process group after at most 425 s.
        time.sleep(max(0, 430 - (time.monotonic() - began)))
        raise
    if result.returncode:
        # A disconnected local SSH may return before its remote process ends.
        time.sleep(max(0, 430 - (time.monotonic() - began)))
        raise RouteError('Destination transfer stream ended early: ' + result.stderr.decode(errors='replace'))
    receipt = payload(result.stdout)
    if any(receipt[key] != value for key, value in command.items()) or receipt['sha256'] != expected_digest:
        raise ValueError('Destination range receipt differs from the local cached source bytes')
    cache.unlink()
    return receipt
