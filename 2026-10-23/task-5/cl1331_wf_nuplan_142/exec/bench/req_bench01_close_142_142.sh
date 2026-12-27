nvidia-smi -L >/dev/null
mkdir -p -m 700 /home/thsxw/labdrive_home/CL1331_WF_bench01
python3 -I -B - send /home/thsxw/labdrive_home/CL1331_WF_bench01 close 25 <<'PYEND'
"""Lab Drive round-trip timing. Random bytes only, no project data.
usage: python3 -I -B bench_drive.py ROLE DIR MODE ROUNDS   (ROLE send|recv, MODE fsync|close|par4)
One round = 4 MiB data file + marker one way, 61-byte reply file + marker the other way."""
import os, sys, time, json
from concurrent.futures import ThreadPoolExecutor
role, base, mode, rounds = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
N = 4 << 20
POLL = 0.01
END = time.time() + 50
pool = ThreadPoolExecutor(4)


def put(path, data, sync):
    with open(path, 'xb') as f:
        f.write(data)
        f.flush()
        if sync:
            os.fsync(f.fileno())


def mark(path, sync):
    with open(path, 'xb') as f:
        if sync:
            os.fsync(f.fileno())


def wait(path):
    n = 0
    while True:
        n += 1
        try:
            os.lstat(path)
            return n
        except FileNotFoundError:
            if time.time() > END:
                raise SystemExit('deadline ' + path)
            time.sleep(POLL)


def send_block(stem, data):
    if mode == 'par4':
        q = N // 4
        list(pool.map(lambda i: put('%s.%d' % (stem, i), data[i*q:(i+1)*q], False), range(4)))
        mark(stem + '.ok', False)
    else:
        put(stem + '.bin', data, mode == 'fsync')
        mark(stem + '.ok', mode == 'fsync')


def read(path):
    with open(path, 'rb') as f:
        return f.read()


def recv_block(stem):
    wait(stem + '.ok')
    if mode == 'par4':
        return b''.join(pool.map(lambda i: read('%s.%d' % (stem, i)), range(4)))
    return read(stem + '.bin')


d = os.path.join(base, mode)
if role == 'send':
    os.makedirs(d, mode=0o700)
    mark(os.path.join(d, 'start'), False)
else:
    wait(os.path.join(d, 'start'))
t = dict(put=0.0, turn=0.0, get=0.0, reply=0.0)
data = os.urandom(N)
t0 = time.perf_counter()
done = 0
for k in range(rounds):
    s = os.path.join(d, '%05d' % k)
    a = time.perf_counter()
    if role == 'send':
        send_block(s, data)
        b = time.perf_counter()
        wait(s + '.r.ok')
        assert len(read(s + '.r')) == 61
        c = time.perf_counter()
        t['put'] += b - a
        t['turn'] += c - b
    else:
        got = recv_block(s)
        assert len(got) == N
        b = time.perf_counter()
        put(s + '.r', b'x' * 61, mode == 'fsync')
        mark(s + '.r.ok', mode == 'fsync')
        c = time.perf_counter()
        t['get'] += b - a
        t['reply'] += c - b
    done += 1
    if time.time() > END - 5:
        break
total = time.perf_counter() - t0
print(json.dumps(dict(role=role, host=os.uname().nodename, mode=mode, rounds=done,
                      seconds_per_round=round(total / done, 4), MiB_per_s=round(4 * done / total, 1),
                      parts={k: round(v / done, 4) for k, v in t.items() if v})))

PYEND
