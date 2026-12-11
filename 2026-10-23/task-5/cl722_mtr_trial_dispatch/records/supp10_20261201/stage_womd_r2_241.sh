nvidia-smi -L
set -euo pipefail
date -Ins
umask 077
test "$(hostname)" = newslab-server-241
test "$(id -u)" = 1000090
cd /home/thsxw/cl722_supp06_20261129/supp09_owner_mount
test -s trial_run01.exit
test ! -e womd_owner_mount_241_r2.py
set -C
cat > womd_owner_mount_241_r2.py <<'SUPP10_WOMD_SOURCE'
"""Copy the certified WOMD training products through the owner's existing SSHFS mount.

Supplement 10 applies the CL739 timing restriction to draw 00 or 01 and to an
unbound group. The later named draws may run concurrently because the wall
clock used for the draw-count decision belonged to stage 1. Other registered
training still needs its own live step-duration guard. The old tool is retained.
"""

import argparse
import errno
import fcntl
import hashlib
import json
import os
import re
import socket
import stat
import statistics
import subprocess
import time
from contextlib import contextmanager
from pathlib import Path


SOURCE = Path('/home/thsxw/cl722_supp06_20261129')
RUNTIME = SOURCE / 'supp09_owner_mount'
MOUNT = '/home/thsxw/labdrive_home'
NAS = 'thsxw@140.112.28.100:/home'
DEST = 'mtr_womd_lzf_v1'
FILES = ('0.h5', 'file_list.pkl', 'record_digests.jsonl')
CERTIFICATE = 'MTR_WOMD_LZF_V1_LANDING_CERTIFICATE.json'
UID = 1000090
BLOCK = 4 * 2**20
CAP = 48 * 2**20
DIR = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
SRC_BINDING = '9c12bbdbb28e006afd42755215b92f2ec3dc4f346a4a6ad904674fef1f24a90f'


def sha(content):
    return hashlib.sha256(content).hexdigest()


def encode(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, separators=(',', ':')) + '\n').encode()


def event(mark, facts):
    print(mark, encode(facts).decode().strip(), flush=True)


def mount_identity():
    with open('/proc/self/mountinfo', encoding='utf-8') as stream:
        rows = [row.split() for row in stream if row.split()[4] == MOUNT]
    if len(rows) != 1:
        raise OSError('The owner SSHFS mount is missing or ambiguous')
    row = rows[0]
    head = row.index('-')
    if row[head + 1:head + 3] != ['fuse.sshfs', NAS]:
        raise OSError('The owner mount source or filesystem differs')
    return row[0], row[2]


def mounted(fd, identity):
    stat = os.fstat(fd).st_dev
    if mount_identity() != identity or f'{os.major(stat)}:{os.minor(stat)}' != identity[1]:
        raise OSError('The owner SSHFS mount changed, owner intervention is required')


@contextmanager
def directory(path, parent=None):
    fd = os.open(path, DIR, dir_fd=parent)
    try:
        yield fd
    finally:
        os.close(fd)


def read_fd(name, fd):
    return os.fdopen(os.open(name, os.O_RDONLY | os.O_NOFOLLOW, dir_fd=fd), 'rb')


def write_fd(name, fd):
    return os.fdopen(os.open(name, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600, dir_fd=fd), 'wb')


def exists(name, fd):
    try:
        os.stat(name, dir_fd=fd, follow_symlinks=False)
    except FileNotFoundError:
        return False
    return True


def put(stream, data):
    stream.write(data)
    stream.flush()
    os.fsync(stream.fileno())


GROUP = re.compile(r'(?<![A-Za-z0-9_])(F[0-9]+_d([0-9]{2,3})_[A-Za-z0-9_]+?_k[0-9]{2})(?![A-Za-z0-9_])')
CL739 = re.compile(r'/cl131/planted_signal_cl739/|\bcl162\.(?:driver|run)_planted\b')
TRAINING = re.compile(r'(?:^|[/ ])train_entry\.py\b|\btorchrun\b|(?:^| )--mode(?:=| )train\b')
TRACK_PIDS = {1095933, 1095936}
TIMING_FLAGS = {'--timing-jsonl', '--step-timing-jsonl', '--step-timing', '--timing-file', '--timing-path',
                '--timing-json', '--step-log'}
TIMING_KEYS = ('batch_s', 'step_s', 'step_time_s')


def timing_flag(argv):
    values = set()
    for index, arg in enumerate(argv):
        name, has_value, value = arg.partition('=')
        if name in TIMING_FLAGS:
            if not has_value and index + 1 < len(argv):
                value = argv[index + 1]
            if value.startswith('/'):
                values.add(value)
    if len(values) != 1:
        return None
    return next(iter(values))


def classify(pid, argv, gpu):
    command = ' '.join(argv)
    roles = {'pid': pid, 'gpu_compute': gpu, 'cmdline_sha256': sha('\0'.join(argv).encode())}
    if CL739.search(command):
        groups = dict(m.groups() for m in GROUP.finditer(command))
        draw = int(next(iter(groups.values()))) if len(groups) == 1 else None
        roles.update(group_names=sorted(groups), draw=draw,
                     category='cl739_draw_02_or_later' if draw is not None and draw >= 2 else 'cl739_wait')
    elif TRAINING.search(command):
        path = timing_flag(argv)
        roles.update(category='registered_training', timing_path=path)
    else:
        roles['category'] = 'unclassified_wait'
    return roles


def own_activity(uid):
    gpu_output = subprocess.check_output(['nvidia-smi', '--query-compute-apps=pid', '--format=csv,noheader,nounits'],
                                         text=True, timeout=10)
    gpu = {int(l) for l in gpu_output.splitlines() if l.strip().isdigit()}
    process = subprocess.check_output(['ps', '-u', str(uid), '-o', 'pid=,ppid=,args='], text=True, timeout=10)
    for line in process.splitlines():
        fields = line.split(None, 2)
        if len(fields) != 3:
            continue
        pid, parent, preview = int(fields[0]), int(fields[1]), fields[2]
        if pid not in gpu | TRACK_PIDS and not (CL739.search(preview) or TRAINING.search(preview)):
            continue
        try:
            raw = (Path('/proc') / str(pid) / 'cmdline').read_bytes()
        except FileNotFoundError:
            yield {'pid': pid, 'ppid': parent, 'gpu_compute': pid in gpu, 'category': 'exited_during_observation'}
            continue
        except PermissionError:
            yield {'pid': pid, 'ppid': parent, 'gpu_compute': pid in gpu, 'category': 'unclassified_wait',
                   'reason': 'Command-line metadata is unavailable'}
            continue
        row = classify(pid, [a.decode(errors='replace') for a in raw.split(b'\x00') if a], pid in gpu)
        yield {**row, 'ppid': parent}


def timing_rows(stream, start, size, skip_first=False):
    stream.seek(start)
    raw = stream.read(size - start)
    final = raw.rfind(b'\n') + 1
    if skip_first:
        raw = raw[:final].splitlines()[1:]
    else:
        raw = raw[:final].splitlines()
    values = []
    for line in raw:
        try:
            row = json.loads(line)
        except json.JSONDecodeError:
            continue
        if not isinstance(row, dict):
            continue
        numbers = [row[k] for k in TIMING_KEYS if type(row.get(k)) in (int, float) and 0 < row[k] < 3600]
        if numbers:
            values.append(numbers[0])
    return start + final, values


def same_training_timing(path, basis):
    p = Path(path)
    if (not p.is_absolute() or 'cl739' in path.lower() or not re.fullmatch(
            r'[A-Za-z0-9_.-]*(?:timing|step)[A-Za-z0-9_.-]*\.(?:jsonl|ndjson|json)', p.name)):
        raise ValueError('Command lacks an unambiguous per-step timing file')
    if p.resolve(strict=True) != p:
        raise ValueError('Timing file path is not canonical')
    with os.fdopen(os.open(p, os.O_RDONLY | os.O_NOFOLLOW), 'rb') as stream:
        st = os.fstat(stream.fileno())
        if st.st_uid != UID or not stat.S_ISREG(st.st_mode):
            raise ValueError('Per-step file is not a regular owned file')
        identity = [st.st_dev, st.st_ino]
        if basis is None:
            start = max(0, st.st_size - 256 * 1024)
            end, values = timing_rows(stream, start, st.st_size, skip_first=bool(start))
            if len(values) < 8 or time.time() - st.st_mtime > 45:
                raise ValueError('Need at least eight recent job-owned step durations')
            values = values[-96:]
            return {'offset': end, 'identity': identity, 'baseline_median_s': statistics.median(values),
                    'baseline_steps': len(values), 'last_complete_at': time.monotonic()}, None
        start = basis['offset']
        if basis['identity'] != identity or start > st.st_size:
            raise ValueError('Per-step timing identity or append position changed')
        if st.st_size - start > 2 * 1024 * 1024:
            raise ValueError('The unmeasured timing window grew outside its bounded read')
        end, values = timing_rows(stream, start, st.st_size)
        if not values:
            if time.monotonic() - basis['last_complete_at'] > 30:
                raise ValueError('The training process stopped exposing fresh step durations')
            return basis, None
        median = statistics.median(values)
        return {**basis, 'offset': end, 'last_complete_at': time.monotonic()}, {
            'steps': len(values), 'median_s': median, 'relative_delta': median / basis['baseline_median_s'] - 1}


class JobGate:
    """Allow named later CL739 draws and guard other concurrently running training."""

    def __init__(self, phase):
        self.phase = phase
        self.next_check = 0
        self.pause_seconds = 0
        self.cap = CAP
        self.basis = {}
        self.audit = RUNTIME / 'job_classifications_r2.jsonl'
        self.paused = False

    def observe(self):
        rows = sorted(own_activity(UID), key=lambda row: row['pid'])
        blocked = []
        overshoot = []
        timed = set()
        for row in rows:
            category = row['category']
            if category in ('cl739_wait', 'unclassified_wait'):
                blocked.append(row['pid'])
            elif category == 'registered_training':
                pid = row['pid']
                path = row['timing_path']
                key = pid, row['cmdline_sha256'], path
                try:
                    if path is None:
                        raise ValueError('Command line lacks a bound per-step timing path')
                    basis, recent = same_training_timing(path, None if self.paused else self.basis.get(key))
                except (ValueError, OSError) as exc:
                    blocked.append(pid)
                    row.update(disposition='wait', timing_reason=str(exc))
                    continue
                timed.add(key)
                self.basis[key] = basis
                row.update(disposition='guard', baseline_median_s=basis['baseline_median_s'],
                           baseline_steps=basis['baseline_steps'], recent=recent)
                if recent and recent['relative_delta'] > 0.10:
                    overshoot.append(pid)
        self.basis = {key: value for key, value in self.basis.items() if key in timed}
        if timed:
            self.cap = min(self.cap, 12 * 2**20)
        else:
            self.cap = CAP
        enforcing = bool(overshoot and not blocked and not self.paused)
        floor_exceeded = bool(enforcing and self.cap == 2**20)
        if enforcing and not floor_exceeded:
            self.cap = max(2**20, int(self.cap * .75))
        observed = {'at': time.time(), 'phase': self.phase, 'observer_pid': os.getpid(), 'rows': rows,
                    'blocked_pids': blocked, 'over_ten_percent': overshoot, 'cap_bytes_per_second': self.cap,
                    'cap_lowered': bool(enforcing and not floor_exceeded), 'floor_exceeded': floor_exceeded}
        with self.audit.open('ab') as stream:
            put(stream, encode(observed))
        if floor_exceeded:
            raise ValueError('A registered training remains above its 10% step-time line at the minimum cap')
        self.paused = bool(blocked)
        return observed

    def check(self, fd, identity, force=False):
        if not force and time.monotonic() < self.next_check:
            return
        prior = None
        while True:
            mounted(fd, identity)
            obs = self.observe()
            current = obs['blocked_pids']
            if not current:
                if prior:
                    event('SUPP10_WOMD_WAIT_RELEASED', {'phase': self.phase, 'previous_blockers': prior})
                if obs['cap_lowered']:
                    event('SUPP10_WOMD_TIMED_CAP_LOWERED', {'pids': obs['over_ten_percent'], 'new_cap': self.cap})
                break
            if current != prior:
                event('SUPP10_WOMD_CLASSIFIED_WAIT', {'phase': self.phase, 'pids': current,
                      'categories': {r['pid']: r['category'] for r in obs['rows'] if r['pid'] in current}})
                prior = current
            started = time.monotonic()
            time.sleep(30)
            self.pause_seconds += time.monotonic() - started
        self.next_check = time.monotonic() + 4


def check_sources(plan):
    binding = (SOURCE / 'build_bindings.json').read_bytes()
    if sha(binding) != SRC_BINDING:
        raise ValueError('WOMD source binding digest differs')
    registered = json.loads(binding)['work']
    shards = plan['shards']
    if [s['shard'] for s in registered] != [s['shard'] for s in shards] or len(shards) != 100:
        raise ValueError('WOMD transfer population differs from its source binding')
    for item in shards:
        product = SOURCE / 'products' / item['shard']
        raw = (product / 'complete.json').read_bytes()
        cert = json.loads(raw)
        if (sha(raw), cert['scope_sha256'], cert['label'], cert['pack']['files'], cert['pack']['records']) != (
                item['certificate_sha256'], SRC_BINDING, item['shard'], item['files'], item['records']):
            raise ValueError('A certified WOMD source shard differs from the transfer manifest')
        for name in FILES:
            path = product / 'lzf' / name
            if path.resolve(strict=True) != path or path.stat().st_size != item['files'][name]['bytes']:
                raise ValueError('The source file identity differs from the certificate')
    totals = (sum(s['records'] for s in shards), sum(d['bytes'] for s in shards for d in s['files'].values()))
    if totals != (486991, 207770522588):
        raise ValueError('WOMD records or bytes differ from the accepted readback')
    return shards


def marker(fd, identity, manifest_sha):
    name = '.cl722_supp09_source.json'
    data = encode({'dispatch': 'CL722 Supplement 09', 'source_manifest_sha256': manifest_sha})
    mounted(fd, identity)
    if exists(name, fd):
        with read_fd(name, fd) as stream:
            if stream.read() != data:
                raise ValueError('An existing destination has a different source identity')
    else:
        if os.listdir(fd):
            raise ValueError('The task destination already has unbound contents')
        with write_fd(name, fd) as stream:
            put(stream, data)


def rate_limit(start, amount, cap):
    delay = amount / cap - (time.monotonic() - start)
    if delay > 0:
        time.sleep(delay)


def copy_and_verify(source, physical, fd, identity, gate):
    gate.check(fd, identity, force=True)
    start = time.monotonic()
    initial_pause = gate.pause_seconds
    total = 0
    digest = hashlib.sha256()
    with source.open('rb') as src, write_fd(physical, fd) as dst:
        while True:
            gate.check(fd, identity)
            mounted(fd, identity)
            block_start = time.monotonic()
            raw = src.read(BLOCK)
            if not raw:
                break
            dst.write(raw)
            digest.update(raw)
            total += len(raw)
            rate_limit(block_start, len(raw), gate.cap)
        dst.flush()
        os.fsync(dst.fileno())
    write_seconds = time.monotonic() - start - (gate.pause_seconds - initial_pause)
    start = time.monotonic()
    initial_pause = gate.pause_seconds
    seen = 0
    checked = hashlib.sha256()
    mounted(fd, identity)
    with read_fd(physical, fd) as stream:
        if hasattr(os, 'posix_fadvise'):
            try:
                os.posix_fadvise(stream.fileno(), 0, 0, os.POSIX_FADV_DONTNEED)
            except OSError as exc:
                if exc.errno not in (errno.EINVAL, errno.ENOSYS, errno.EOPNOTSUPP):
                    raise
        while True:
            gate.check(fd, identity)
            mounted(fd, identity)
            block_start = time.monotonic()
            data = stream.read(BLOCK)
            if not data:
                break
            checked.update(data)
            seen += len(data)
            rate_limit(block_start, len(data), gate.cap)
    return {'source': {'bytes': total, 'sha256': digest.hexdigest()}, 'destination': {'bytes': seen, 'sha256': checked.hexdigest()},
            'write_seconds': write_seconds, 'verify_seconds': time.monotonic() - start - (gate.pause_seconds - initial_pause)}


def read_journal(path, manifest_sha):
    receipts = {}
    if path.is_file():
        for line in path.read_bytes().splitlines():
            entry = json.loads(line)
            if entry['manifest_sha256'] != manifest_sha:
                raise ValueError('The existing transfer journal uses a different manifest')
            key = entry['shard'], entry['file']
            if key in receipts:
                raise ValueError('The existing file journal contains a duplicate certificate')
            receipts[key] = entry
    return receipts


def copy_shard(item, destination, identity, journal, manifest_sha, receipts, gate):
    shard = item['shard']
    label = 'training-' + shard
    mounted(destination, identity)
    gate.check(destination, identity, force=True)
    if not exists(label, destination):
        os.mkdir(label, 0o700, dir_fd=destination)
    with directory(label, destination) as fd:
        for name in FILES:
            expected = item['files'][name]
            key = shard, name
            old = receipts.get(key)
            if old is not None:
                size = os.stat(old['physical_file'], dir_fd=fd, follow_symlinks=False).st_size
                if size != expected['bytes'] or old['destination'] != expected:
                    raise ValueError('A previously verified destination differs from its receipt')
                continue
            source = SOURCE / 'products' / shard / 'lzf' / name
            for attempt in range(2):
                mounted(fd, identity)
                physical = name if not attempt and not exists(name, fd) else f'retry-{time.time_ns()}-{name}'
                event('SUPP09_FILE_START', {'shard': shard, 'file': name, 'physical_file': physical, 'expected_bytes': expected['bytes']})
                checked = copy_and_verify(source, physical, fd, identity, gate)
                if checked['source'] != expected:
                    raise ValueError('Source digest changed while transferring')
                if checked['destination'] == expected:
                    record = {'manifest_sha256': manifest_sha, 'shard': shard, 'file': name, 'physical_file': physical, **checked}
                    put(journal, encode(record))
                    receipts[key] = record
                    event('SUPP09_FILE_VERIFIED', record)
                    break
                event('SUPP09_FILE_DIGEST_MISMATCH', {'shard': shard, 'file': physical, 'attempt': attempt + 1,
                                                      'observed': checked['destination'], 'expected': expected})
            else:
                raise ValueError('Destination digest differed on both attempts')


def finish(shards, receipts, fd, identity, manifest_sha):
    files = [{'shard': s['shard'], 'file': name, 'path': f"training-{s['shard']}/{receipts[s['shard'],name]['physical_file']}",
              **s['files'][name]} for s in shards for name in FILES]
    doc = {'format': 1, 'source_manifest_sha256': manifest_sha, 'shards': len(shards), 'files': files,
           'file_count': len(files), 'records': sum(s['records'] for s in shards), 'total_bytes': sum(p['bytes'] for p in files),
           'verification': 'source stream SHA-256 and independent readback through the owner SSHFS mount after fsync'}
    if (doc['file_count'], doc['records'], doc['total_bytes']) != (300, 486991, 207770522588):
        raise ValueError('The remaining receipt population does not meet landing totals')
    content = encode(doc)
    mounted(fd, identity)
    with write_fd(CERTIFICATE, fd) as stream:
        put(stream, content)
    with read_fd(CERTIFICATE, fd) as stream:
        if stream.read() != content:
            raise ValueError('Landing certificate readback differs')
    with (RUNTIME / CERTIFICATE).open('xb') as stream:
        put(stream, content)
    event('SUPP09_WOMD_COMPLETE', {'files': 300, 'records': doc['records'], 'bytes': doc['total_bytes'],
                                  'certificate': MOUNT + '/' + DEST + '/' + CERTIFICATE, 'sha256': sha(content)})


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('mode', choices=('trial', 'full'))
    parser.add_argument('manifest_sha')
    args = parser.parse_args()
    if socket.gethostname() != 'newslab-server-241' or os.getuid() != UID or os.nice(0) != 19:
        raise ValueError('The uploader is outside its bound host, account or priority')
    if Path.cwd() != RUNTIME or RUNTIME.resolve(strict=True) != RUNTIME or os.environ.get('CUDA_VISIBLE_DEVICES') != '':
        raise ValueError('The uploader is outside its task runtime or CPU-only scope')
    if subprocess.check_output(['ionice', '-p', str(os.getpid())], text=True).strip() != 'idle':
        raise ValueError('Uploader I/O priority differs from idle')
    raw = (RUNTIME / 'source_manifest.json').read_bytes()
    if sha(raw) != args.manifest_sha:
        raise ValueError('Transfer manifest digest differs')
    shards = check_sources(json.loads(raw))
    with (RUNTIME / 'upload.lock').open('ab') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        journal_path = RUNTIME / 'verified.jsonl'
        receipts = read_journal(journal_path, args.manifest_sha)
        if args.mode == 'full' and any((shards[0]['shard'], n) not in receipts for n in FILES):
            raise ValueError('Full upload requires a verified pilot shard')
        identity = mount_identity()
        gate = JobGate(args.mode)
        event('SUPP09_WOMD_START', {'phase': args.mode, 'pid': os.getpid(), 'mount_id': identity[0],
                                  'cap_bytes_per_second': CAP, 'verified_files_before': len(receipts)})
        with directory(MOUNT) as root, directory(DEST, root) as fd, journal_path.open('ab') as journal:
            mounted(fd, identity)
            gate.check(fd, identity, force=True)
            marker(fd, identity, args.manifest_sha)
            for item in shards[:1] if args.mode == 'trial' else shards:
                copy_shard(item, fd, identity, journal, args.manifest_sha, receipts, gate)
            if args.mode == 'trial':
                entries = [receipts[shards[0]['shard'], n] for n in FILES]
                event('SUPP09_WOMD_TRIAL_COMPLETE', {'shard': shards[0]['shard'], 'files': len(entries),
                      'bytes': sum(r['source']['bytes'] for r in entries), 'write_seconds': sum(r['write_seconds'] for r in entries),
                      'verify_seconds': sum(r['verify_seconds'] for r in entries), 'paused_seconds': gate.pause_seconds})
            else:
                finish(shards, receipts, fd, identity, args.manifest_sha)


if __name__ == '__main__':
    try:
        main()
    except OSError as exc:
        event('SUPP09_WOMD_IO_STOP', {'errno': exc.errno, 'error': str(exc)})
        raise
SUPP10_WOMD_SOURCE
printf '%s  %s\n' 419957098e3328e5ad57a9a123845b8b2611b659733a7b27d389540bcbe73fb5 womd_owner_mount_241_r2.py da5b9fd62e896e899d59790ede22c8adc6200151582813c9f23996e2376421d1 source_manifest.json | sha256sum -c -
date -Ins
