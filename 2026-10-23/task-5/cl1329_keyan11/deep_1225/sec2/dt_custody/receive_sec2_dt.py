"""PC custody for the DenseTNT part of note 7d7475b5 sections 2 and 3 (research 11, 2026-12-25), one fetch of three
files; copied from deep_1225/dt_custody/receive_deep_dt.py f070ac62; changed: three source files instead of two (SRCS,
NAMES, PREFIX, render, verify, usage), T (one folder deeper), ORDER, EVENT, the module key.
Order: coordinator 2026-12-25 evening (T5\\cl1329_keyan11\\ORDER_TONGCHOU_DEEPEN_FOLLOWUP_20261225.md: "数值只交主线总表
（二）").  Route as before: ssh command, owner-only ACL (owner_only.py 25a74dce), an exclusive new event folder as its
one-time lock, a numbered ssh_log record and index line, response checks, the accepted bytes put into the owner-only
event folder.
The request reads three files under /home/thsxw/cl1329_deep_1225/sec2 (each mode 600 in a 0700 folder):
dtb02/out/densetnt/prop_all.json and merge_densetnt.txt (deep_dt_b_02.py dfe7f157) and s3/out/densetnt/s3_sum_densetnt.txt
(deep_sec3_01.py 9984a9fc); checks each digest against the DT_FILE line of its run (passed by the caller, copied from the
run's own output) and returns all three base64 on one line after 'RESP ', separated by one space; the event folder is
deep_1225/sec2/dt_custody/DenseTNT-sec2-r1; the time limit is 300 s; the response check is: all decode, all have the
pinned digests, every line of each starts with a record of its part.  Nothing of the response is printed; the caller
sees digests, sizes, times and the hold word only.
usage: python -I -B cl1329_keyan11/deep_1225/sec2/dt_custody/receive_sec2_dt.py offline <prop> <merge> <s3sum>
       python -I -B cl1329_keyan11/deep_1225/sec2/dt_custody/receive_sec2_dt.py live <prop> <merge> <s3sum> <request>"""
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
ORDER = T / 'cl1329_keyan11/ORDER_TONGCHOU_DEEPEN_FOLLOWUP_20261225.md'
ACL = '25a74dce42e47dea3f954ccbf4b435c81a7e48ae6a3025c8ce8258bf29ca2064'
SSH_LOG = 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
SRCS = ('/home/thsxw/cl1329_deep_1225/sec2/dtb02/out/densetnt/prop_all.json',
        '/home/thsxw/cl1329_deep_1225/sec2/dtb02/out/densetnt/merge_densetnt.txt',
        '/home/thsxw/cl1329_deep_1225/sec2/s3/out/densetnt/s3_sum_densetnt.txt')
NAMES = ('prop_all.json', 'merge_densetnt.txt', 's3_sum_densetnt.txt')
PREFIX = (('{',),
          ('B_CHECK DenseTNT ', 'B_RAD DenseTNT ', 'B_KNEED DenseTNT ', 'B_ZERO DenseTNT ', 'B_UB DenseTNT ',
           'C_WINDOWS DenseTNT ', 'C_COMMON DenseTNT ', 'C_PAIR DenseTNT ', 'C_AVG DenseTNT '),
          ('S3 DenseTNT ',))
EVENT = HERE / 'DenseTNT-sec2-r1'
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


def render(wants):
    require(len(wants) == len(SRCS) and all(re.fullmatch('[0-9a-f]{64}', w) is not None for w in wants))
    text = "set -eu\numask 077\nulimit -c 0\n"
    for i, (src, want) in enumerate(zip(SRCS, wants)):
        text += ("F%d=%s\n"
                 "test -f \"$F%d\" && test ! -L \"$F%d\"\n"
                 "test \"$(stat -c '%%a %%U' \"$F%d\")\" = '600 thsxw'\n"
                 "test \"$(stat -c '%%a' \"$(dirname \"$F%d\")\")\" = '700'\n"
                 "G=$(sha256sum \"$F%d\" | awk '{print $1}')\n"
                 "if [ \"$G\" != \"%s\" ]; then echo 'HOLD digest'; exit 1; fi\n") % (i, src, i, i, i, i, i, want)
    text += ("printf 'RESP '\n" + "printf ' '\n".join('base64 -w0 "$F%d"\n' % i for i in range(len(SRCS)))
             + "printf '\\n'\n")
    require(not DENY.search(text) and not RM.search(text))
    return text.encode('ascii')


def verify(so, wants):
    require(so.startswith(b'RESP ') and so.endswith(b'\n') and so.count(b'\n') == 1 and len(so) <= 8 * 1024 * 1024)
    parts = so[5:-1].split(b' ')
    require(len(parts) == len(SRCS))
    out = []
    for p, want, pre in zip(parts, wants, PREFIX):
        raw = base64.b64decode(p, validate=True)
        require(sha(raw) == want)
        lines = raw.decode('utf-8').splitlines()
        require(len(lines) > 0 and all(l.startswith(pre) for l in lines))
        out.append(raw)
    return out


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def put(acl, path, data):
    with path.open('xb') as fd:
        require(fd.write(data) == len(data))
        fd.flush()
        os.fsync(fd.fileno())
    acl.private(path, False)
    require(path.read_bytes() == data)


def prepare(wants):
    require(Path.cwd() == T == Path(r'D:\Codex\2026-10-23\task-5') and sys.flags.isolated and sys.dont_write_bytecode
            and __debug__)
    require(ORDER.is_file())
    checked(LOG.parent / 'ssh_log.py', SSH_LOG)
    acl = load(ORIG / 'owner_only.py', 'sec2dt_acl', ACL)
    acl.identity()
    return acl, render(wants)


def custody(acl, data, wants):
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
    raws = verify(so, wants)
    for name, raw in zip(NAMES, raws):
        put(acl, EVENT / name, raw)
    for folder in (EVENT, d):
        acl.private(folder, True)
    return dict(meta, accepted=[sha(r) for r in raws], bytes=[len(r) for r in raws])


def main(argv):
    try:
        if len(argv) == 4 and argv[0] == 'offline':
            _, data = prepare(argv[1:4])
            require(not os.path.lexists(EVENT))
            return dict(request_sha256=sha(data), bytes=len(data))
        if len(argv) == 5 and argv[0] == 'live':
            acl, data = prepare(argv[1:4])
            require(sha(data) == argv[4])
            require(not os.path.lexists(EVENT))
            return custody(acl, data, argv[1:4])
        return {'hold': 'usage'}
    except Exception:
        return {'hold': 'custody'}


if __name__ == '__main__':
    r = main(sys.argv[1:])
    print(json.dumps({k: r.get(k) for k in ('n', 'host', 'start', 'end', 'rc', 'request_sha256', 'stdout_sha256',
                                            'stderr_sha256', 'accepted', 'bytes', 'hold') if k in r}))
