"""Call the original logged SSH transport for one frozen CL799 request."""

from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parent
T5 = ROOT.parents[2]
WRAPPER = T5 / 'cl131_post_seed2_tools/phase_b/ssh_log.py'
WRAPPER_SHA = 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def now():
    return datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds')


def write_json(path, data):
    with path.open('x', encoding='utf-8') as stream:
        json.dump(data, stream, indent=2, sort_keys=True)
        stream.write('\n')


def run(tag, host, name, digest, timeout):
    require(re.fullmatch(r'[a-zA-Z0-9_-]+', tag) and re.fullmatch(r'[A-Za-z0-9_-]+\.sh', name),
            'unbound local record or request path')
    require(host in ('10.4.42.241', '10.4.42.243') and timeout > 0, 'unbound transport')
    request = ROOT / name
    raw = request.read_bytes()
    require(request.resolve(strict=True) == request and sha(raw) == digest and
            sha(WRAPPER.read_bytes()) == WRAPPER_SHA, 'request or wrapper digest differs')
    base = ROOT / 'records'
    out = base / (tag + '.wrapper.stdout.txt')
    err = base / (tag + '.wrapper.stderr.txt')
    proof = base / (tag + '.receipt.json')
    require(not any(p.exists() or p.is_symlink() for p in (out, err, proof)), 'local request receipt already exists')
    argv = [sys.executable, '-I', '-X', 'utf8', '-B', str(WRAPPER), host, '--script', str(request), '--timeout', str(timeout)]
    start = now()
    print(f'SENDING {name} host={host} sha256={digest} taipei={start}', flush=True)
    with out.open('xb') as stdout, err.open('xb') as stderr:
        result = subprocess.run(argv, cwd=ROOT, stdout=stdout, stderr=stderr, check=False)
    lines = out.read_text(encoding='utf-8', errors='replace').splitlines()
    matches = [m for line in lines if (m := re.fullmatch(r'\[ssh_log\] #(\d+) host=([^ ]+) rc=(.*)', line))]
    for line in [line for line in lines if not line.startswith('PRODUCT_DATA ')][-13:]:
        print(line, flush=True)
    error = err.read_text(encoding='utf-8', errors='replace')
    if error:
        print(error[-4000:], file=sys.stderr, flush=True)
    require(result.returncode == 0 and len(matches) == 1 and matches[0][2] == host, 'SSH delivery or receipt unknown')
    number = int(matches[0][1])
    raw_base = WRAPPER.parent / 'ssh_log' / f'{number:04d}_{host}'
    meta_path = raw_base / 'meta.json'
    meta = json.loads(meta_path.read_bytes())
    require(meta['n'] == number and meta['host'] == host and meta['request_sha256'] == digest and
            sha((raw_base / 'stdout.txt').read_bytes()) == meta['stdout_sha256'] and
            sha((raw_base / 'stderr.txt').read_bytes()) == meta['stderr_sha256'], 'SSH receipt binding differs')
    write_json(proof, dict(start_taipei=start, end_taipei=now(), argv=argv, raw_path=str(raw_base), **meta))
    print(f'RAW_SSH_RECEIPT {meta_path} rc={meta["rc"]}', flush=True)
    return 0 if meta['rc'] == 0 else 1


if __name__ == '__main__':
    tag, host, name, digest, timeout = sys.argv[1:]
    sys.exit(run(tag, host, name, digest, int(timeout)))
