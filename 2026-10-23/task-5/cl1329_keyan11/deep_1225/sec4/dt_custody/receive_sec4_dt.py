"""PC custody for the DenseTNT lines of section 4 (note f5477f2b), one fetch (research 11, 2026-12-25).
Copy of resp/dt_custody/receive_resp_dt.py with: order file V5 schedule item 3, SRC the 0600 file written by
deep_sec4_01.py (e441bec0...) in /home/thsxw/cl1329_sec4_01/out/densetnt, event deep_1225/sec4/dt_custody/DenseTNT-sec4-r1,
module key sec4dt_acl, T = parents[3], response check: UTF-8 text whose every line starts with a section-4 tag and names
DenseTNT; accepted file sec4_densetnt.txt.  Run from T5 with python -I -B.
The original's docstring follows unchanged (its order, SRC, event and check are replaced as stated above).
Order: coordinator 2026-12-25 part 2 (T5\\cl1329_keyan11\\ORDER_TONGCHOU_REJOIN_SCOPE_RESPONSE_TABLE_20261225.md line 17:
"DenseTNT 在受限账户里算，数值只交主线总表（二），不进台账。逐窗表都留在主机上").  Route: the custody of the pooled bands
(dense_bands/receive_band.py, used once per model on 12-23 for the DenseTNT bands): ssh command, owner-only ACL
(owner_only.py 25a74dce), an exclusive new event folder as its one-time lock, a numbered ssh_log record and index line,
response checks, the accepted bytes put into the owner-only event folder.
Changed: the request only reads one file, /home/thsxw/cl1329_resp_dt01/densetnt/summary.json (the DenseTNT run's
summary, written by resp_dt.py 3665120b... in a 0700 folder), checks its digest against the FILE line of that run
(passed by the caller, copied from the run's own output) and returns it base64 on one line after 'RESP '; the event
folder is resp/dt_custody/DenseTNT-resp-r1; the accepted file is summary.json there; the time limit is 300 s; the
response check is: base64 decodes, the bytes have the pinned digest, they parse as JSON with model 'DenseTNT'.
Nothing of the response is printed; the caller sees digests, sizes, times and the hold word only.
usage: python -I -B cl1329_keyan11/deep_1225/sec4/dt_custody/receive_sec4_dt.py offline <file sha256>
       python -I -B cl1329_keyan11/deep_1225/sec4/dt_custody/receive_sec4_dt.py live <file sha256> <request sha256>"""
from pathlib import Path
import base64
import datetime
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
T = HERE.parents[3]
ORIG = T / 'cl1330_keyan10/t1/exit_custody'
LOG = T / 'cl131_post_seed2_tools/phase_b/ssh_log'
HOST = '10.4.42.241'
ORDER = T / 'cl1329_keyan11/ORDER_TONGCHOU_SEC4_SCHEDULE_V5_20261225.md'
ACL = '25a74dce42e47dea3f954ccbf4b435c81a7e48ae6a3025c8ce8258bf29ca2064'
SSH_LOG = 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
SRC = '/home/thsxw/cl1329_sec4_01/out/densetnt/sec4_densetnt.txt'
EVENT = HERE / 'DenseTNT-sec4-r1'
TIMEOUT = 300
DENY = re.compile(r"\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-smi\s+-(r|pm|c|lgc|pl)|nvidia-cuda-mps)\b")
RM = re.compile(r"\brm\s+[^;&|\n]*")
sha = lambda b: hashlib.sha256(b).hexdigest()


def require(b):
    if not b:
        raise RuntimeError('HOLD')


def checked(path, pin):
    raw = path.read_bytes()
    require(sha(raw) == pin)
    return raw


def load(path, key, digest):
    require(key not in sys.modules)
    src = checked(path, digest)
    spec = importlib.util.spec_from_file_location(key, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[key] = module
    exec(compile(src, str(path), 'exec'), module.__dict__)
    return module


def render(want):
    require(re.fullmatch('[0-9a-f]{64}', want) is not None)
    text = ("set -eu\numask 077\nulimit -c 0\n"
            "F=%s\n"
            "test -f \"$F\" && test ! -L \"$F\"\n"
            "test \"$(stat -c '%%a %%U' \"$F\")\" = '600 thsxw' || test \"$(stat -c '%%a %%U' \"$F\")\" = '644 thsxw'\n"
            "test \"$(stat -c '%%a' \"$(dirname \"$F\")\")\" = '700'\n"
            "G=$(sha256sum \"$F\" | awk '{print $1}')\n"
            "if [ \"$G\" != \"%s\" ]; then echo 'HOLD digest'; exit 1; fi\n"
            "printf 'RESP '\nbase64 -w0 \"$F\"\nprintf '\\n'\n") % (SRC, want)
    require(not DENY.search(text) and not RM.search(text))
    return text.encode('ascii')


def verify(so, want):
    require(so.startswith(b'RESP ') and so.endswith(b'\n') and so.count(b'\n') == 1 and len(so) <= 8 * 1024 * 1024)
    raw = base64.b64decode(so[5:-1], validate=True)
    require(sha(raw) == want)
    lines = raw.decode('utf-8').split('\n')
    require(lines[-1] == '' and len(lines) >= 2)
    tags = ('S0_CELL ', 'S1_PROP ', 'S1_H ', 'S1_B ', 'S1_ARM ', 'S2_CHECK ', 'S2_SEL ', 'S3_OOF ', 'S5_RATE ',
            'S4_MENU ', 'S4_PAIR ', 'S4_COMMON ')
    require(all(x.startswith(tags) and 'DenseTNT' in x for x in lines[:-1]))
    return raw


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def put(acl, path, data):
    with path.open('xb') as fd:
        require(fd.write(data) == len(data))
        fd.flush()
        os.fsync(fd.fileno())
    acl.private(path, False)
    require(path.read_bytes() == data)


def prepare(want):
    require(Path.cwd() == T == Path(r'D:\Codex\2026-10-23\task-5') and sys.flags.isolated and sys.dont_write_bytecode
            and __debug__)
    require(ORDER.is_file())
    checked(LOG.parent / 'ssh_log.py', SSH_LOG)
    acl = load(ORIG / 'owner_only.py', 'sec4dt_acl', ACL)
    acl.identity()
    return acl, render(want)


def custody(acl, data, want):
    acl.identity()
    acl.hold(LOG)
    acl.existing(LOG / 'index.jsonl', False)
    require(not os.path.lexists(EVENT))
    acl.protect(EVENT, fresh=True)
    digest = sha(data)
    put(acl, EVENT / 'request.sh', data)
    put(acl, EVENT / 'sent', digest.encode('ascii'))
    n = len([p for p in LOG.iterdir() if p.is_dir()]) + 1
    d = LOG / ('%04d_%s' % (n, HOST))
    acl.protect(d, fresh=True)
    put(acl, d / 'request.txt', data)
    for folder in (EVENT, d):
        acl.private(folder, True)
    cmd = ['ssh', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes', '-o', 'ConnectTimeout=15',
           '-o', 'ServerAliveInterval=15', '-o', 'ServerAliveCountMax=4', 'thsxw@' + HOST, 'bash --noprofile --norc -s']
    meta = dict(n=n, host=HOST, start=now(), request_sha256=digest)
    try:
        p = subprocess.run(cmd, input=data, capture_output=True, timeout=TIMEOUT)
        rc, so, se = p.returncode, p.stdout, p.stderr
    except subprocess.TimeoutExpired as e:
        rc, so, se = 'timeout', e.stdout or b'', e.stderr or b''
    except OSError:
        rc, so, se = 'unknown', b'', b''
    meta.update(end=now(), rc=rc, stdout_sha256=sha(so), stderr_sha256=sha(se))
    put(acl, d / 'stdout.txt', so)
    put(acl, d / 'stderr.txt', se)
    put(acl, d / 'meta.json', json.dumps(meta, indent=1).encode())
    with (LOG / 'index.jsonl').open('a', encoding='utf8') as log:
        log.write(json.dumps(meta) + '\n')
        log.flush()
        os.fsync(log.fileno())
    if rc == 1 and so in (b'HOLD digest\n',):
        return dict(meta, hold='digest')
    require(rc == 0 and not se)
    raw = verify(so, want)
    put(acl, EVENT / 'sec4_densetnt.txt', raw)
    for folder in (EVENT, d):
        acl.private(folder, True)
    return dict(meta, accepted=sha(raw), bytes=len(raw))


def main(argv):
    try:
        if len(argv) == 2 and argv[0] == 'offline':
            _, data = prepare(argv[1])
            require(not os.path.lexists(EVENT))
            return dict(request_sha256=sha(data), bytes=len(data))
        if len(argv) == 3 and argv[0] == 'live':
            acl, data = prepare(argv[1])
            require(sha(data) == argv[2])
            require(not os.path.lexists(EVENT))
            return custody(acl, data, argv[1])
        return {'hold': 'usage'}
    except Exception:
        return {'hold': 'custody'}


if __name__ == '__main__':
    r = main(sys.argv[1:])
    print(json.dumps({k: r.get(k) for k in ('n', 'host', 'start', 'end', 'rc', 'request_sha256', 'stdout_sha256',
                                            'stderr_sha256', 'accepted', 'bytes', 'hold') if k in r}))
