set -euo pipefail
umask 077
nvidia-smi -L
date -Ins
home=/home/thsxw/cl722_supp04_20261129
toshiba=/mnt/toshiba/allen0814/cl722_supp04_20261129
name=direct_io_random16g.bin

read_mode() {
    timeout -k 1s 58s ionice -c 2 -n 7 /usr/bin/python3 -I -S -B - "$1" "$2" <<'PY'
import concurrent.futures, fcntl, json, mmap, os, sys, threading, time
from pathlib import Path

path, count = Path(sys.argv[1]), int(sys.argv[2])
chunk = 4 * 2**20
size = path.stat().st_size
if not path.is_file() or path.resolve(strict=True) != path or size != 16 * 2**30:
    raise ValueError('Synthetic direct-I/O source identity or size differs')
limit = size // count
clock = {}

def start():
    clock['start'] = time.monotonic()

barrier = threading.Barrier(count, action=start)

def reader(index):
    offset = index * limit
    observed = 0
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_DIRECT)
    try:
        if not fcntl.fcntl(fd, fcntl.F_GETFL) & os.O_DIRECT:
            raise ValueError('O_DIRECT absent on the bound file')
        with mmap.mmap(-1, chunk) as buffer:
            barrier.wait(timeout=5)
            while observed < limit and time.monotonic() - clock['start'] < 55:
                current = os.preadv(fd, [buffer], offset + observed)
                if current != chunk:
                    raise ValueError('Unexpected direct-I/O short read')
                observed += current
    finally:
        os.close(fd)
    return {'offset': offset, 'assigned_bytes': limit, 'bytes': observed}

with concurrent.futures.ThreadPoolExecutor(max_workers=count) as pool:
    counts = list(pool.map(reader, range(count)))
elapsed = time.monotonic() - clock['start']
total = sum(row['bytes'] for row in counts)
assert 0 < elapsed <= 60 and 0 < total <= 16 * 2**30
print('SUPP04_241_RANDOM_READ', json.dumps({'file': str(path), 'readers': count, 'seconds': elapsed,
      'bytes': total, 'mb_s': total / elapsed / 1e6, 'per_reader': counts}, sort_keys=True), flush=True)
PY
}

measure() {
    local mount=$1 path=$2/$name
    test "$(findmnt -nro TARGET -T "$2")" = "$mount"
    test "$(stat -c %u "$2")" = "$(id -u)"
    date -Ins
    timeout -k 5s 600s /usr/bin/python3 -I -S -B - "$path" "$mount" <<'PY'
import json, subprocess, sys, time
from pathlib import Path

path, mount = Path(sys.argv[1]), sys.argv[2]
if path.parent.resolve(strict=True) != path.parent:
    raise ValueError('Synthetic file target is noncanonical')
start = time.monotonic()
subprocess.run(['nice', '-n', '15', 'ionice', '-c', '2', '-n', '7', 'dd', 'if=/dev/urandom',
    f'of={path}', 'bs=4M', 'count=4096', 'iflag=fullblock', 'oflag=direct', 'conv=excl,fsync', 'status=none'], check=True)
elapsed = time.monotonic() - start
size = path.stat().st_size
assert size == 16 * 2**30
print('SUPP04_241_RANDOM_WRITE', json.dumps({'mount': mount, 'file': str(path), 'bytes': size,
      'seconds': elapsed, 'mb_s': size / elapsed / 1e6}, sort_keys=True), flush=True)
PY
    read_mode "$path" 1
    sleep 60
    read_mode "$path" 8
    date -Ins
}

case "${1:-toshiba}" in
    both|toshiba)
        if mkdir -m 700 -- "$toshiba"; then
            measure /mnt/toshiba "$toshiba"
        else
            printf 'SUPP04_TOSHIBA_TASK_DIRECTORY_CREATE_FAILED\n'
            printf 'SUPP04_TOSHIBA_OWNED_TOP_LEVEL_DIRECTORIES\n'
            find /mnt/toshiba -xdev -mindepth 1 -maxdepth 1 -uid "$(id -u)" -type d -printf '%m %p\n'
        fi
        ;;
esac
if [[ ${1:-toshiba} != toshiba ]]; then
    measure /home "$home"
fi
