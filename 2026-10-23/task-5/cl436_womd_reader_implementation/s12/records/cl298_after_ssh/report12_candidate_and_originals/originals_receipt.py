"""Locally rehearse, request once, and validate the fixed C08 acquisition."""
import base64
import datetime as dt
import hashlib
import json
from pathlib import Path
import re
import stat
import subprocess
import sys

HERE = Path(__file__).resolve().parent
S12 = HERE.parents[2]
T5 = S12.parents[1]
C08 = T5 / 'CL298_REPORT12_NINE_READONLY.sh'
C07 = T5 / 'cl131_post_seed2_tools/phase_b/ssh_log.py'
C06 = HERE.parent / 'report12_readback/foreground_request.json'
M = json.loads((HERE / 'manifest.json').read_bytes())
BODIES = M['bodies']
PATHS = BODIES + [M['field_path']]
ID = {'dev', 'ino', 'mode', 'size', 'mtime_ns', 'ctime_ns'}
START = 'CL298_ORIGINALS_V1_BEGIN'
END = 'CL298_ORIGINALS_V1_END 9'
MAX = 2 * 1024 * 1024
HOST = M['host']


def sha(data):
    return hashlib.sha256(data).hexdigest()


def require(condition, description):
    if not condition:
        raise ValueError(description)


def compare(description, actual, expected):
    print(f'{description} | observed {actual!r} | expected {expected!r}', flush=True)
    require(actual == expected, description)


def once(path, data):
    with path.open('xb') as f:
        f.write(data)


def record(path, value):
    once(path, (json.dumps(value, sort_keys=True, indent=2) + '\n').encode())


def object_fields(pairs):
    out = dict(pairs)
    require(len(out) == len(pairs), 'duplicate JSON key')
    return out


def parse_json(data):
    return json.loads(data, object_pairs_hook=object_fields)


def decode(data):
    lines = data.decode('utf-8').splitlines()
    require(data.endswith(b'\n') and lines.count(START) == 1 and lines.count(END) == 1, 'incomplete frame')
    start, end = lines.index(START), lines.index(END)
    require(start >= 2 and end == len(lines) - 1 and end - start == len(PATHS) + 1, 'unexpected frame length')
    gpu = lines[:start - 1]
    require(all(re.fullmatch(r'\d+, \d+ MiB, \d+ %', line) for line in gpu), 'unexpected preamble')
    observed_at = lines[start - 1]
    require(bool(re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d[.,]\d+\+\d\d:\d\d', observed_at)),
            'invalid remote timestamp')
    rows, inode_keys = {}, set()
    for line, path in zip(lines[start + 1:end], PATHS):
        row = parse_json(line)
        compare('allowlisted relative path', row.get('path'), path)
        if row.get('status') == 'missing':
            compare(f'{path} missing row keys', sorted(row), ['path', 'status'])
            rows[path] = row, None
            continue
        source = M['root'] + '/' + path
        compare(f'{path} exact source identity', (row.get('source'), row.get('resolved')), (source, source))
        data_key = M['field'] if path == M['field_path'] else 'data'
        expected = {'path', 'source', 'resolved', 'before', 'after', 'size', 'sha256', data_key}
        compare(f'{path} allowed fields', sorted(row), sorted(expected))
        info = row['before']
        require(set(info) == ID and all(type(x) is int for x in info.values()), 'source identity schema')
        compare(f'{path} stable source identity', row['after'], info)
        require(stat.S_ISREG(info['mode']), 'source is not regular')
        key = info['dev'], info['ino']
        require(key not in inode_keys, 'duplicate source identity')
        inode_keys.add(key)
        compare(f'{path} source byte count', row['size'], info['size'])
        require(type(row['size']) is int and 0 < row['size'] <= MAX, 'invalid size')
        require(bool(re.fullmatch(r'[0-9a-f]{64}', row['sha256'])), 'invalid digest format')
        body = None
        if path in BODIES:
            body = base64.b64decode(row.pop('data'), validate=True)
            compare(f'{path} decoded byte count', len(body), row['size'])
            compare(f'{path} decoded SHA-256', sha(body), row['sha256'])
        else:
            require(type(row[M['field']]) is int and row[M['field']] >= 0, 'invalid layout field')
        rows[path] = row, body
    return observed_at, rows


def executable_pins():
    for p, field in ((C07, 'wrapper_sha256'), (C08, 'request_sha256'), (C06, 'historical_request_sha256')):
        compare(str(p), sha(p.read_bytes()), M[field])


def prior_command():
    request = parse_json(C06.read_bytes())
    command = request['command'].copy()
    compare('C06 command structure', command[2:4] + command[5:], [HOST, '--script', '--timeout', '100'])
    compare('C06 wrapper path', (T5 / command[1]).resolve(), C07)
    compare('C06 cwd', Path(request['cwd']).resolve(), T5)
    compare('C06 local time limit', request['local_limit_s'], 200)
    require(Path(command[0]).is_file(), 'original interpreter missing')
    command[4] = str(C08)
    return command, request


def check_pinned_preflight():
    pins = parse_json((HERE / 'PREFLIGHT_PINS.json').read_bytes())
    for name, digest in pins.items():
        compare(name + ' sha', sha((HERE / name).read_bytes()), digest)
    require((HERE / 'REHEARSAL.txt').read_text(encoding='utf-8').splitlines()[-1] == 'REHEARSAL PASS',
            'saved rehearsal did not pass')


def rehearse():
    executable_pins()
    prior_command()
    shell = C08.read_bytes().decode()
    remote = shell.split("<<'CL298_PY'\n", 1)[1].rsplit('\nCL298_PY', 1)[0]
    scope = {'__name__': 'standin'}
    exec(compile(remote, 'bound C08 frame producer', 'exec'), scope)
    compare('manifest source root', scope['ROOT'], M['root'])
    compare('manifest ordered paths', list(scope['PATHS']), PATHS)
    compare('C08 GPU preamble', shell.splitlines()[1],
            'nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader')
    wrapper = C07.read_text(encoding='utf-8')
    deny = re.search(r'^DENY = re.compile\(r"(.*)"\)$', wrapper, re.M).group(1)
    rm = re.search(r'^RM = re.compile\(r"(.*)"\)$', wrapper, re.M).group(1)
    compare('wrapper deny pattern match', bool(re.search(deny, shell)), False)
    compare('wrapper deletion pattern match', bool(re.search(rm, shell)), False)
    frame = scope['frame']
    preamble = b'0, 0 MiB, 0 %\n2026-11-25T00:00:00,000000000+08:00\n'
    fake = {}
    for index, rel in enumerate(PATHS):
        body = f'fixture {index}\r\n'.encode()
        info = dict(dev=1, ino=index + 1, mode=stat.S_IFREG | 0o600, size=len(body), mtime_ns=1, ctime_ns=1)
        path = M['root'] + '/' + rel
        fake[rel] = dict(path=rel, source=path, resolved=path, before=info, after=info, size=len(body), sha256=sha(body))
        if rel in BODIES:
            fake[rel]['data'] = base64.b64encode(body).decode('ascii')
        else:
            fake[rel][M['field']] = 42

    def assemble(rows):
        return preamble + frame(rows.__getitem__).encode()

    def bad(name, test, signature):
        try:
            test()
        except ValueError as e:
            compare(name, signature in str(e), True)
        else:
            raise ValueError(name + ' accepted invalid fixture')

    _, intact = decode(assemble(fake))
    compare('valid frame disposition', (len(intact), intact[PATHS[-1]][0]['prenative'], intact[PATHS[-1]][1]),
            (9, 42, None))
    compare('valid frame bytes', intact[PATHS[0]][1], b'fixture 0\r\n')
    missing = dict(fake)
    missing[PATHS[0]] = dict(path=PATHS[0], status='missing')
    _, partial = decode(assemble(missing))
    compare('missing row with independent records', (partial[PATHS[0]][0]['status'], len(partial)), ('missing', 9))
    corrupt = dict(fake)
    corrupt[PATHS[0]] = dict(fake[PATHS[0]], sha256='a' * 64)
    bad('wrong digest rejected', lambda: decode(assemble(corrupt)), 'decoded SHA-256')
    wrong = dict(fake)
    wrong[PATHS[0]] = dict(fake[PATHS[0]], resolved='/wrong/run/' + PATHS[0])
    bad('wrong run rejected', lambda: decode(assemble(wrong)), 'exact source identity')
    bad('truncated frame rejected', lambda: decode(assemble(fake)[:-7]), 'incomplete frame')
    repeated = dict(fake)
    duplicate_id = dict(fake[PATHS[1]]['before'], ino=fake[PATHS[0]]['before']['ino'])
    repeated[PATHS[1]] = dict(fake[PATHS[1]], before=duplicate_id, after=duplicate_id)
    bad('duplicate identity rejected by C08 framer', lambda: assemble(repeated), 'duplicate file identity')
    duplicate_wire = assemble(fake).replace(json.dumps(fake[PATHS[1]], sort_keys=True).encode(),
                                            json.dumps(repeated[PATHS[1]], sort_keys=True).encode(), 1)
    bad('duplicate identity rejected by parser', lambda: decode(duplicate_wire), 'duplicate source identity')
    excess = dict(fake)
    excess[PATHS[-1]] = dict(fake[PATHS[-1]], data='e30=')
    bad('layout body rejected', lambda: decode(assemble(excess)), 'allowed fields')
    print('REHEARSAL PASS', flush=True)


def acquire():
    invocation = HERE / 'INVOCATION.json'
    result_path = HERE / 'FOREGROUND_RESULT.json'
    require(not any((HERE / name).exists() for name in
                    (invocation.name, result_path.name, 'foreground_stdout.txt', 'foreground_stderr.txt',
                     'ORIGINALS_RECEIPT.json')), 'preceding send evidence exists')
    executable_pins()
    check_pinned_preflight()
    command, prior = prior_command()
    event = dict(command=command, cwd=prior['cwd'], local_limit_s=prior['local_limit_s'],
                 start=dt.datetime.now().astimezone().isoformat(), attempt='foreground one-shot')
    record(invocation, event)
    try:
        proc = subprocess.run(command, cwd=event['cwd'], capture_output=True, timeout=event['local_limit_s'])
        out, err = proc.stdout, proc.stderr
        event['launcher_rc'] = proc.returncode
    except subprocess.TimeoutExpired as error:
        out, err = error.stdout or b'', error.stderr or b''
        event['launcher_rc'] = 'timeout'
    except OSError as error:
        out, err = b'', str(error).encode()
        event['launcher_rc'] = 'local launch error'
    event['end'] = dt.datetime.now().astimezone().isoformat()
    once(HERE / 'foreground_stdout.txt', out)
    once(HERE / 'foreground_stderr.txt', err)
    footer = re.findall(rb'^\[ssh_log\] #(\d+) host=([\d.]+) rc=([^\r\n]+)\r?$', out, re.M)
    event['footer'] = [part.decode() for part in footer[0]] if len(footer) == 1 else None
    record(result_path, event)
    print(json.dumps(event))
    return 0 if event['launcher_rc'] == 0 and event['footer'] and event['footer'][1:] == [HOST, '0'] else 1


def preserve():
    check_pinned_preflight()
    event = parse_json((HERE / 'FOREGROUND_RESULT.json').read_bytes())
    compare('wrapper launcher rc', event['launcher_rc'], 0)
    number, host, rc = event['footer']
    compare('foreground footer', (host, rc), (HOST, '0'))
    log = C07.parent / 'ssh_log' / f'{int(number):04d}_{host}'
    meta = parse_json((log / 'meta.json').read_bytes())
    compare('wrapper metadata', (meta['n'], meta['host'], meta['rc']), (int(number), HOST, 0))
    compare('wrapper request SHA-256', meta['request_sha256'], M['request_sha256'])
    compare('wrapper request text', (log / 'request.txt').read_text(encoding='utf-8') ==
            C08.read_text(encoding='utf-8'), True)
    raw, err = (log / 'stdout.txt').read_bytes(), (log / 'stderr.txt').read_bytes()
    compare('wrapper stdout SHA-256', sha(raw), meta['stdout_sha256'])
    compare('wrapper stderr SHA-256', sha(err), meta['stderr_sha256'])
    compare('wrapper stderr size', len(err), 0)
    observed_at, rows = decode(raw)
    disposition = {}
    for path, (row, body) in rows.items():
        if body is not None:
            destination = HERE / 'originals' / path
            require(destination.resolve() == destination, 'unexpected local destination')
            destination.parent.mkdir(parents=True, exist_ok=True)
            once(destination, body)
            row['local_sha256'] = sha(destination.read_bytes())
            row['local'] = str(destination)
            compare('preserved ' + path, row['local_sha256'], row['sha256'])
        disposition[path] = row
    record(HERE / 'ORIGINALS_RECEIPT.json', dict(wrapper=meta, wrapper_dir=str(log),
                                               observed_at=observed_at, artifacts=disposition))
    print('ACQUISITION VERIFIED', flush=True)


if __name__ == '__main__':
    try:
        action = sys.argv[1]
        if action == 'acquire':
            sys.exit(acquire())
        {'rehearse': rehearse, 'preserve': preserve}[action]()
    except (ValueError, OSError, KeyError, TypeError) as e:
        print(f'FAIL {type(e).__name__}: {e}', file=sys.stderr, flush=True)
        sys.exit(1)
