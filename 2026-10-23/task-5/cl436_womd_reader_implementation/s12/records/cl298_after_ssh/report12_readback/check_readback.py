"""Rehearse and check the fixed six-file CL298 readback. Never opens remote paths locally."""
import base64
import datetime
import hashlib
import json
import math
import pathlib
import re
import stat
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
S12 = HERE.parents[2]
ROOT = S12.parents[1]
MANIFEST = json.loads((HERE / 'manifest.json').read_bytes())
PATHS = MANIFEST['paths']
HOST = MANIFEST['host']
SSH = pathlib.Path('cl131_post_seed2_tools/phase_b/ssh_log.py')
LOG = ROOT / SSH.parent / 'ssh_log'
SEEDS = ('20261006', '20261007', '20261008')
STEPS = SEEDS + ('joint',)
PHASE_FIELDS = {'seconds', 'rss_begin', 'rss_end', 'peak_lower', 'peak_upper', 'exact', 'samples'}
ID_FIELDS = {'dev', 'ino', 'mode', 'size', 'mtime_ns', 'ctime_ns'}
LIMIT = 2 * 1024 * 1024
BEGIN, END = 'CL298_READBACK_V1_BEGIN', 'CL298_READBACK_V1_END 6'
COUNT = 0


def sha(data):
    return hashlib.sha256(data).hexdigest()


def save(path, data):
    with path.open('xb') as out:
        out.write(data)


def record(path, item):
    save(path, (json.dumps(item, sort_keys=True, indent=2) + '\n').encode())


def require(condition, what):
    if not condition:
        raise ValueError(what)


def compare(what, observed, expected):
    global COUNT
    COUNT += 1
    print(f'{what} | observed {observed!r} | expected {expected!r}', flush=True)
    require(observed == expected, what)


def singleton(rx, text):
    hits = re.findall(rx, text, re.M)
    require(len(hits) == 1, f'expected one match for {rx!r}; found {len(hits)}')
    return hits[0]


def unique_object(fields):
    out = dict(fields)
    require(len(out) == len(fields), 'duplicate JSON field')
    return out


def parse_json(data):
    return json.loads(data, object_pairs_hook=unique_object)


def decode(raw):
    lines = raw.decode('utf-8').splitlines()
    require(raw.endswith(b'\n') and lines.count(BEGIN) == 1 and lines.count(END) == 1, 'missing framing')
    begin, end = lines.index(BEGIN), lines.index(END)
    require(end == len(lines) - 1 and end - begin == len(PATHS) + 1, 'wrong frame length')
    require(begin >= 2, 'missing preamble')
    observed_at = lines[begin - 1]
    require(bool(re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d[.,]\d+\+\d\d:\d\d', observed_at)),
            'missing timestamp')
    paths, identities, result = [], set(), {}
    for line, expected in zip(lines[begin + 1:end], PATHS):
        row = parse_json(line)
        compare('relative path', row['path'], expected)
        source = MANIFEST['source_root'] + '/' + expected
        compare('source and resolved path', (row['source'], row['resolved']), (source, source))
        before, after = row['before'], row['after']
        require(set(before) == ID_FIELDS and all(type(x) is int for x in before.values()), 'identity schema')
        compare('stable file identity', after, before)
        require(stat.S_ISREG(before['mode']), 'source is not regular')
        key = before['dev'], before['ino']
        require(key not in identities, 'duplicate file identity')
        identities.add(key)
        paths.append(row['path'])
        data = base64.b64decode(row.pop('data'), validate=True)
        compare('declared and source byte counts', (row['size'], before['size']), (len(data), len(data)))
        require(0 < len(data) <= LIMIT, 'bad file size')
        compare('declared SHA and local SHA', row['sha256'], sha(data))
        result[expected] = row, data
    compare('ordered six unique paths', paths, PATHS)
    return observed_at, result


def bind():
    binding = parse_json((HERE / 'binding.json').read_bytes())
    for name, item in binding.items():
        path = (ROOT / name).resolve()
        compare('bound path', str(path), item['path'])
        compare(f'{path.name} SHA-256', sha(path.read_bytes()), item['sha256'])


def acquire():
    bind()
    arguments = [sys.executable, str(SSH), HOST, '--script', str(HERE / 'request.sh'), '--timeout', '100']
    result = {'command': arguments, 'cwd': str(ROOT), 'local_limit_s': 200,
              'start': datetime.datetime.now().astimezone().isoformat()}
    record(HERE / 'foreground_request.json', result)
    try:
        process = subprocess.run(arguments, cwd=ROOT, capture_output=True, timeout=200)
        out, err = process.stdout, process.stderr
        result['wrapper_process_rc'] = process.returncode
    except subprocess.TimeoutExpired as exc:
        out, err = exc.stdout or b'', exc.stderr or b''
        result['wrapper_process_rc'] = 'local timeout'
    result['end'] = datetime.datetime.now().astimezone().isoformat()
    save(HERE / 'foreground_stdout.txt', out)
    save(HERE / 'foreground_stderr.txt', err)
    record(HERE / 'foreground_result.json', result)
    print(json.dumps(result), flush=True)
    footer = re.search(rb'^\[ssh_log\] #(\d+) host=([\d.]+) rc=([^\r\n]+)\r?$', out, re.M)
    if footer:
        print(footer[0].decode().strip(), flush=True)
    return 0 if footer and footer[2].decode() == HOST and footer[3] == b'0' and result['wrapper_process_rc'] == 0 else 1


def sizes(doc, label):
    compare(f'{label} top-level schema', sorted(doc), sorted(
        ('seeds', 'joint', 'other', 'total', 'files', 's1_total', 'host_total')))
    compare(f'{label} seed identities', sorted(doc['seeds']), list(SEEDS))
    cells = [doc['seeds'][seed] for seed in SEEDS] + [doc['joint']]
    for step, cell in zip(STEPS, cells):
        compare(f'{label} {step} size schema', sorted(cell), ['host', 'host_files', 's1', 's1_files'])
        require(all(type(x) is int and x > 0 for x in cell.values()), f'{label}: invalid counts')
        compare(f'{label} {step} S1 file count', cell['s1_files'], 1)
    require(all(type(x) is int and x > 0 for x in doc['other'].values()), f'{label}: other byte counts')
    require(all(type(doc[key]) is int and doc[key] > 0 for key in ('total', 'files', 's1_total', 'host_total')),
            f'{label}: invalid total fields')
    compare(f'{label} S1 bytes', doc['s1_total'], sum(c['s1'] for c in cells))
    compare(f'{label} host bytes', doc['host_total'], sum(c['host'] for c in cells) + sum(doc['other'].values()))
    compare(f'{label} total bytes', doc['total'], doc['s1_total'] + doc['host_total'])
    scoped_count = sum(c['s1_files'] + c['host_files'] for c in cells)
    require(doc['files'] >= scoped_count + len(doc['other']), f'{label}: total count undercounts known files')
    return doc['files'] - scoped_count


def phase_marks(r20):
    marks, step = {}, None
    for line in r20.splitlines():
        header = re.fullmatch(r'-- t33s/runs/formal/marks_(\w+).jsonl', line)
        if header:
            step = header[1]
        elif step and line.startswith('{'):
            item = parse_json(line)
            key = (step, item['name'], item['event'])
            require(key not in marks, 'duplicate r20 mark')
            marks[key] = item
    return marks


def verify_contents(rows, r20, dev32):
    contents = {p: data for p, (_, data) in rows.items()}
    run = parse_json(contents[PATHS[0]])
    formal = contents[PATHS[1]].decode()
    old, new, budget = (parse_json(contents[p]) for p in PATHS[2:5])
    budget_text = contents[PATHS[5]].decode()
    marks = phase_marks(r20)
    compare('RUN steps', sorted(run['steps']), list(STEPS))
    compare('RUN sampling_seconds', run['sampling_seconds'], 0.02)
    compare('formal per-process return codes', {s: run['steps'][s]['rc'] for s in STEPS}, dict.fromkeys(STEPS, 0))
    rc_line = singleton(r'^ok\s+return codes \| expected and actual (\{.*\})$', formal)
    compare('formal check return codes', parse_json(rc_line), dict.fromkeys(STEPS, 0))
    totals = (
        (formal, '## T2, formal: compared 20, failed 0'),
        (budget_text, '## T2, proposed budget.ram_bytes: compared 1, failed 0'),
    )
    for text, want in totals:
        compare('producer total against r20', singleton(r'^(## .*: compared \d+, failed \d+)$', text), want)
        compare('total present in #3015', r20.splitlines().count(want), 1)
    compare('formal producer success item count', len(re.findall(r'^ok\s', formal, re.M)), 20)
    compare('budget producer success item count', len(re.findall(r'^ok\s', budget_text, re.M)), 1)
    compare('driver log RC 0', len(re.findall(r'^\S+ end formal_run rc 0$', r20, re.M)), 1)
    proofs = [
        r'^ok\s+four S1 files complete, no failure file, donor digests equal, listed paths \d+.*$',
        r'^ok\s+cross-seed value formed \| expected and actual true$',
        r'^ok\s+manifest entries recomputed \d+, different 0.*$',
    ]
    s1_proofs = [singleton(pattern, formal) for pattern in proofs]
    print('S1 producer evidence', s1_proofs, flush=True)
    memory = {}
    decoder = json.JSONDecoder()
    for name in STEPS:
        item = run['steps'][name]
        key = 'projection_sign_joint.run' if name == 'joint' else 'projection_sign.run'
        phases = item['phases']
        expected = {'process', key} if name == 'joint' else {'process'} | {
            f'{group}.{op}' for group in ('item12', 'projection_sign', 'arms', 'noise') for op in ('run', 'prepare')
        }
        compare(f'{name} exact phase set', sorted(phases), sorted(expected))
        require(all(type(item[k]) is int and item[k] > 0 for k in ('maxrss', 'samples', 'sampled_peak')),
                f'{name}: process measurement fields')
        for phase_name, phase in phases.items():
            require(set(phase) == PHASE_FIELDS and type(phase['exact']) is bool and phase['seconds'] >= 0
                    and all(type(phase[k]) is int and phase[k] >= 0 for k in PHASE_FIELDS - {'exact', 'seconds'}),
                    f'{name}: malformed phase {phase_name}')
            if (name, phase_name, 'end') in marks or phase_name == 'process':
                first = marks[name, phase_name, 'begin']
                last = marks[name, phase_name, 'end']
                compare(f'{name} {phase_name} against r20 marks',
                        (phase['rss_begin'], phase['rss_end'], phase['peak_upper'], phase['exact'], phase['seconds']),
                        (first['rss'], last['rss'], last['hwm'], last['hwm'] > first['hwm'], last['t'] - first['t']))
                if phase['exact']:
                    compare(f'{name} {phase_name} lower HWM', phase['peak_lower'], last['hwm'])
        seconds, maxrss, tail = singleton(rf'^note {name} seconds (\S+) maxrss (\d+) S1 (.*)$', formal)
        s1_phase, end = decoder.raw_decode(tail)
        require(tail[end:].startswith(' process '), f'{name}: formal note separator')
        proc_phase = parse_json(tail[end + len(' process '):])
        compare(f'{name} formal notes against RUN', (float(seconds), int(maxrss), s1_phase, proc_phase),
                (item['seconds'], item['maxrss'], phases[key], phases['process']))
        arms_begin = marks.get((name, 'arms.run', 'begin'))
        memory[name] = {'rc': item['rc'], 'maxrss': item['maxrss'], 'sampled_peak': item['sampled_peak'],
                        's1_phase': phases[key], 'process_phase': phases['process'],
                        'arms_phase': phases.get('arms.run'),
                        'arms_begin_hwm': arms_begin['hwm'] if arms_begin else None}
    other_counts = {'dev32': sizes(old, 'dev32'), 'dev33': sizes(new, 'dev33')}
    dev32_bytes = int(singleton(r'^note run output bytes (\d+)$', dev32))
    compare('dev32 size against #2711 formal-check file bytes', old['total'], dev32_bytes)
    broad_files, broad_bytes = map(int, singleton(r'^files (\d+) bytes (\d+)$', dev32))
    require(old['files'] <= broad_files and old['total'] <= broad_bytes, 'dev32 exceeds broader #2711 directory totals')
    compare('dev33 size against formal-check file bytes', new['total'],
            int(singleton(r'^note run output bytes (\d+)$', formal)))
    peaks = {s: max(run['steps'][s]['maxrss'], run['steps'][s]['phases']['process']['peak_upper']) for s in STEPS}
    seed_max = max(peaks[s] for s in SEEDS)
    provider, release = budget['provider_peak'], budget['release_bytes']
    require(all(type(x) is int and x >= 0 for x in (provider, release)), 'invalid budget input units')
    seed_combined = seed_max + provider + release
    gib = 1 << 30
    expected = {'peaks': peaks, 'seed_peak_max': seed_max, 'joint_peak': peaks['joint'],
                'provider_peak': provider, 'release_bytes': release, 'seed_with_provider_and_release': seed_combined,
                'factor': 1.25, 'ram_bytes': math.ceil(max(seed_combined, peaks['joint']) * 1.25 / gib) * gib}
    compare('budget recomputation from RUN and stored provider/release scalars', budget, expected)
    compare('budget sender note against stored JSON', parse_json(singleton(r'^note (\{.*\})$', budget_text)), budget)
    release_line = singleton(r'^ok\s+release document at formal scale.*$', budget_text)
    return {'memory': memory, 'dev32_sizes': old, 'dev33_sizes': new, 'other_file_counts': other_counts,
            'dev32_broader_receipt_counts': [broad_files, broad_bytes], 'budget': budget, 'S1_proofs': s1_proofs,
            'release_scale_check': release_line}


def verify():
    bind()
    result = parse_json((HERE / 'foreground_result.json').read_bytes())
    compare('wrapper process rc', result['wrapper_process_rc'], 0)
    out = (HERE / 'foreground_stdout.txt').read_text(encoding='utf-8')
    number = int(singleton(rf'^\[ssh_log\] #(\d+) host={re.escape(HOST)} rc=0$', out))
    log = LOG / f'{number:04d}_{HOST}'
    meta = parse_json((log / 'meta.json').read_bytes())
    compare('wrapper receipt identity', (meta['n'], meta['host'], meta['rc']), (number, HOST, 0))
    compare('sent payload digest', meta['request_sha256'], sha((HERE / 'request.sh').read_bytes()))
    compare('sent logical text', (log / 'request.txt').read_text(encoding='utf-8') ==
            (HERE / 'request.sh').read_text(encoding='utf-8'), True)
    raw = (log / 'stdout.txt').read_bytes()
    compare('wrapper stdout SHA', sha(raw), meta['stdout_sha256'])
    err = (log / 'stderr.txt').read_bytes()
    compare('wrapper stderr SHA', sha(err), meta['stderr_sha256'])
    compare('wrapper stderr byte count', len(err), 0)
    observed_at, rows = decode(raw)
    provenance = {}
    for path, (source, data) in rows.items():
        destination = HERE / MANIFEST['local_root'] / path
        destination.parent.mkdir(parents=True, exist_ok=True)
        require(destination.resolve() == destination, 'unexpected local destination')
        save(destination, data)
        source['local'] = str(destination)
        source['local_sha256'] = sha(destination.read_bytes())
        compare('preserved local SHA', source['local_sha256'], source['sha256'])
        provenance[path] = source
    record(HERE / 'ARTIFACT_RECEIPT.json', {'ssh_request': number, 'observed_at': observed_at,
                                          'wrapper': meta, 'artifacts': provenance})
    r20 = (LOG / f'3015_{HOST}' / 'stdout.txt').read_text(encoding='utf-8')
    dev32 = (S12 / 'records/SSH_r19r2_fetch_dev32_formal.txt').read_text(encoding='utf-8')
    summary = verify_contents(rows, r20, dev32)
    record(HERE / 'VERIFIED_SUMMARY.json', summary)
    print(f'Total verifier comparisons {COUNT}, failed 0.', flush=True)


def rehearse():
    shell = (HERE / 'request.sh').read_bytes()
    require(b'\r' not in shell, 'request must use LF')
    text = shell.decode()
    remote = text.split("<<'CL298_PY'\n", 1)[1].rsplit('\nCL298_PY', 1)[0]
    namespace = {'__name__': 'standin'}
    exec(compile(remote, 'request.sh Python body', 'exec'), namespace)
    compare('remote root against manifest', namespace['ROOT'], MANIFEST['source_root'])
    compare('remote paths against manifest', list(namespace['PATHS']), PATHS)
    compare('remote paths unique', len(set(PATHS)), 6)
    rows = {}
    for index, path in enumerate(PATHS):
        data = f'stand-in {index}\r\n'.encode()
        info = {'dev': 1, 'ino': index + 1, 'mode': stat.S_IFREG | 0o600,
                'size': len(data), 'mtime_ns': 1, 'ctime_ns': 1}
        source = MANIFEST['source_root'] + '/' + path
        rows[path] = dict(path=path, source=source, resolved=source, before=info, after=info,
                          size=len(data), sha256=sha(data), data=base64.b64encode(data).decode())
    preamble = b'0, 0 MiB, 0 %\n2026-11-25T00:00:00,000000000+08:00\n'
    frame = namespace['frame']
    payload = frame(rows.__getitem__).encode()

    def expect_rejection(name, function, marker):
        try:
            function()
        except (KeyError, ValueError) as exc:
            compare(name, marker in str(exc), True)
        else:
            raise ValueError(f'{name}: accepted invalid stand-in')

    _, result = decode(preamble + payload)
    compare('intact fixture bytes', [data for _, data in result.values()],
            [f'stand-in {i}\r\n'.encode() for i in range(len(PATHS))])
    missing = {k: v for k, v in rows.items() if k != PATHS[0]}
    expect_rejection('missing source rejects frame', lambda: frame(missing.__getitem__), PATHS[0])
    bad_sha = payload.replace(rows[PATHS[0]]['sha256'].encode(), b'a' * 64, 1)
    expect_rejection('one wrong digest rejected', lambda: decode(preamble + bad_sha), 'local SHA')
    expect_rejection('truncated frame rejected', lambda: decode(preamble + payload[:-7]), 'framing')
    duplicate = dict(rows)
    repeated = dict(rows[PATHS[1]]['before'], ino=rows[PATHS[0]]['before']['ino'])
    duplicate[PATHS[1]] = dict(rows[PATHS[1]], before=repeated, after=repeated)
    expect_rejection('duplicate source inode rejected', lambda: frame(duplicate.__getitem__), 'duplicate file identity')
    changed = payload.replace((MANIFEST['source_root'] + '/' + PATHS[0]).encode(),
                              b'/bad/path', 1)
    expect_rejection('unexpected resolved path rejected', lambda: decode(preamble + changed), 'resolved path')
    wrapper = (ROOT / SSH).read_text(encoding='utf-8')
    pattern = singleton(r'^DENY = re.compile\(r"(.*)"\)$', wrapper)
    compare('pinned wrapper denial check on shipment', bool(re.search(pattern, text)), False)
    compare('request begins with fixed GPU preamble', text.splitlines()[1],
            'nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader')
    rehearse_contents()
    print('Framing and content stand-ins passed. No network used.', flush=True)


def rehearse_contents():
    phase = dict(seconds=1.0, rss_begin=10, rss_end=20, peak_lower=21, peak_upper=21, exact=True, samples=1)
    rc_json = json.dumps(dict.fromkeys(STEPS, 0))
    formal = ['ok   return codes | expected and actual ' + rc_json,
              'ok   four S1 files complete, no failure file, donor digests equal, listed paths 4',
              'ok   cross-seed value formed | expected and actual true',
              'ok   manifest entries recomputed 30, different 0'] + ['ok   fixture'] * 16
    budget_total = '## T2, proposed budget.ram_bytes: compared 1, failed 0'
    formal_total = '## T2, formal: compared 20, failed 0'
    r20 = ['fixture end formal_run rc 0', formal_total, budget_total]
    steps = {}
    for name in STEPS:
        s1 = 'projection_sign_joint.run' if name == 'joint' else 'projection_sign.run'
        phase_names = ['process', s1]
        if name != 'joint':
            phase_names = ['process'] + [f'{group}.{op}' for group in
                                         ('item12', 'projection_sign', 'arms', 'noise') for op in ('run', 'prepare')]
        steps[name] = dict(rc=0, seconds=2.0, maxrss=22, sampled_peak=23, samples=1,
                           phases=dict.fromkeys(phase_names, phase))
        formal.append(f'note {name} seconds 2.0 maxrss 22 S1 {json.dumps(phase)} process {json.dumps(phase)}')
        r20 += [f'-- t33s/runs/formal/marks_{name}.jsonl',
                json.dumps(dict(event='begin', name='process', t=1.0, hwm=10, rss=10)),
                json.dumps(dict(event='end', name='process', t=2.0, hwm=21, rss=20))]
    formal += ['note run output bytes 13', formal_total]
    cell = dict(s1=1, s1_files=1, host=2, host_files=1)
    size = dict(seeds=dict.fromkeys(SEEDS, cell), joint=cell, other={'run': 1},
                total=13, files=9, s1_total=4, host_total=9)
    budget = dict(peaks=dict.fromkeys(STEPS, 22), seed_peak_max=22, joint_peak=22, provider_peak=1,
                  release_bytes=2, seed_with_provider_and_release=25, factor=1.25, ram_bytes=1 << 30)
    budget_text = ['ok   release document at formal scale | expected and actual 1',
                   'note ' + json.dumps(budget), budget_total]
    files = [json.dumps(dict(steps=steps, sampling_seconds=0.02)), '\n'.join(formal), json.dumps(size),
             json.dumps(size), json.dumps(budget), '\n'.join(budget_text)]
    rows = {path: ({}, data.encode()) for path, data in zip(PATHS, files)}
    result = verify_contents(rows, '\n'.join(r20), 'note run output bytes 13\nfiles 15 bytes 25\n')
    compare('semantic fixture budget', result['budget']['ram_bytes'], 1 << 30)


if __name__ == '__main__':
    try:
        action = sys.argv[1]
        if action == 'acquire':
            sys.exit(acquire())
        {'rehearse': rehearse, 'verify': verify}[action]()
    except (OSError, ValueError, KeyError) as error:
        print(f'FAIL {type(error).__name__}: {error}', file=sys.stderr, flush=True)
        sys.exit(1)
