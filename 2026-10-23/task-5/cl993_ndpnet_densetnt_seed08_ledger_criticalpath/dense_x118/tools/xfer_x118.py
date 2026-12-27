"""CL1017-06 transfers, each with a record in dense_x118/records/ (never overwritten).

Usage (from the cl993 critical-path folder):
  python -B dense_x118/tools/xfer_x118.py fetch133 <script> <local out .gz (new)> <record>
      the script goes on stdin to 'bash --noprofile --norc -s' on 133 (route and key as n0_entry/tools/n0_133.py);
      stdout (binary) goes to the local file, stderr to the record; then the local file is decompressed here, its
      records counted and its stream SHA-256 computed, and both are compared with the ROWS / STREAM_SHA256 line of 133
  python -B dense_x118/tools/xfer_x118.py push118 <local file> <remote path (new, parent must exist)> <record>
      the file goes on stdin to 'cat' on 118 into <remote>.part, renamed to <remote>; 118 prints its SHA-256 and size,
      compared here with the local file
  python -B dense_x118/tools/xfer_x118.py pull118 <remote path> <local out (new)> <record>
      'cat' on 118 to the local file, then 'sha256sum' on 118, compared with the local file
"""
import datetime, gzip, hashlib, json, re, struct, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[2]
sys.path.insert(0, str(T5 / 'cl820_labdrive_loader/exec'))
from transport import ssh  # noqa: E402

SSH133 = ['ssh', '-F', 'none', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes', '-o', 'UpdateHostKeys=no',
          '-o', 'ConnectTimeout=8', '-i', str(Path.home() / '.ssh/id_ed25519'), 'thsxw@10.4.42.133']
RECORDS = HERE.parent / 'records'
RECORDS.mkdir(exist_ok=True)
mode = sys.argv[1]


def now():
    return datetime.datetime.now().astimezone().isoformat()


def sha_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


rec = (RECORDS / sys.argv[-1]).open('x', encoding='utf-8', buffering=1)


def log(s):
    print(s, file=rec); print(s, flush=True)


log(f'PC_START {now()} MODE {mode} TOOL_SHA256 {hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}')
ok = False
if mode == 'fetch133':
    script, out = Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve()
    raw = script.read_bytes()
    log(f'SCRIPT {script} SHA256 {hashlib.sha256(raw).hexdigest()}')
    cmd = SSH133 + ['bash', '--noprofile', '--norc', '-s']
    log(f'SSH {json.dumps(cmd)}')
    with open(out, 'xb') as f:
        p = subprocess.run(cmd, input=raw.replace(b'\r\n', b'\n'), stdout=f, stderr=subprocess.PIPE, timeout=3600)
    err = p.stderr.decode('utf-8', 'replace')
    log('--- stderr ---\n' + err + '--- end ---')
    log(f'EXIT {p.returncode} PC_END {now()} LOCAL {out} BYTES {out.stat().st_size} SHA256 {sha_file(out)}')
    m = re.search(r'^ROWS (\d+) STREAM_SHA256 ([0-9a-f]{64}) WINDOWS (\d+) ZERO_ROW_WINDOWS (\d+)$', err, re.M)
    h, n = hashlib.sha256(), 0
    with gzip.open(out, 'rb') as g:
        while True:
            lens = g.read(12)
            if not lens:
                break
            a, b, c = struct.unpack('<III', lens)
            body = g.read(a + b + c)
            assert len(body) == a + b + c, 'truncated'
            h.update(lens + body); n += 1
    log(f'LOCAL_STREAM rows {n} sha256 {h.hexdigest()}')
    ok = p.returncode == 0 and m is not None and int(m.group(1)) == n and m.group(2) == h.hexdigest() and m.group(4) == '0'
elif mode == 'push118':
    local, remote = Path(sys.argv[2]).resolve(), sys.argv[3]
    want = sha_file(local)
    log(f'LOCAL {local} BYTES {local.stat().st_size} SHA256 {want} REMOTE {remote}')
    body = ('set -eu; P="$1"; test -d "$(dirname "$P")"; test ! -e "$P"; test ! -e "$P.part"; cat > "$P.part"; '
            'mv "$P.part" "$P"; echo "REMOTE_SHA256 $(sha256sum "$P" | cut -c1-64) BYTES $(stat -c %s "$P")"')
    cmd = ssh('118', ['bash', '-c', body, '_', remote])
    log(f'SSH {json.dumps(cmd)}')
    with open(local, 'rb') as f:
        p = subprocess.run(cmd, stdin=f, capture_output=True, timeout=3600)
    o, e = p.stdout.decode('utf-8', 'replace'), p.stderr.decode('utf-8', 'replace')
    log('--- stdout ---\n' + o + '--- stderr ---\n' + e + '--- end ---')
    log(f'EXIT {p.returncode} PC_END {now()}')
    ok = p.returncode == 0 and f'REMOTE_SHA256 {want} BYTES {local.stat().st_size}' in o
elif mode == 'pull118':
    remote, out = sys.argv[2], Path(sys.argv[3]).resolve()
    cmd = ssh('118', ['cat', remote])
    log(f'SSH {json.dumps(cmd)}')
    with open(out, 'xb') as f:
        p = subprocess.run(cmd, stdout=f, stderr=subprocess.PIPE, timeout=3600)
    got = sha_file(out)
    q = subprocess.run(ssh('118', ['sha256sum', remote]), capture_output=True, timeout=300)
    o = q.stdout.decode('utf-8', 'replace')
    log(f'EXIT {p.returncode} {q.returncode} LOCAL {out} BYTES {out.stat().st_size} SHA256 {got} REMOTE {o.strip()} PC_END {now()}')
    ok = p.returncode == 0 and q.returncode == 0 and o.split()[:1] == [got]
else:
    raise SystemExit(mode)
log(f'RESULT {"OK" if ok else "FAILED"}')
sys.exit(0 if ok else 1)
