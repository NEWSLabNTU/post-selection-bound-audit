nvidia-smi -L
set -euo pipefail
date -Ins
umask 077
test "$(hostname)" = newslab-server-241
test "$(id -u)" = 1000090
test ! -e /home/thsxw/cl722_supp06_20261129/supp09_owner_mount
mkdir -m 700 /home/thsxw/cl722_supp06_20261129/supp09_owner_mount
cd /home/thsxw/cl722_supp06_20261129/supp09_owner_mount
set -C
cat > womd_owner_mount_241.py <<'SUPP09_UPLOAD_SOURCE'
"""Copy the certified WOMD training products through the owner's existing SSHFS mount."""

import argparse
import errno
import fcntl
import hashlib
import json
import os
import re
import socket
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


class JobGate:
    """Wait for a quiet local slot when live job-owned timing is unavailable."""

    def __init__(self):
        self.next_check = 0
        self.pause_seconds = 0

    def check(self, fd, identity, force=False):
        if not force and time.monotonic() < self.next_check:
            return
        elapsed = 0
        observed = None
        while True:
            mounted(fd, identity)
            output = subprocess.check_output(['nvidia-smi', '--query-compute-apps=pid', '--format=csv,noheader,nounits'],
                                             text=True, timeout=10)
            own = []
            for line in output.splitlines():
                if not line.strip().isdigit():
                    continue
                pid = int(line)
                try:
                    if (Path('/proc') / str(pid)).stat().st_uid == UID:
                        own.append(pid)
                except FileNotFoundError:
                    continue
            # The registered CL739 computation can be between accelerator calls.
            owned_processes = subprocess.check_output(['ps', '-u', str(UID), '-o', 'pid=,args='],
                                                        text=True, timeout=10)
            for line in owned_processes.splitlines():
                pid, _, args = line.strip().partition(' ')
                if pid.isdigit() and re.search(r'/cl131/planted_signal_cl739/|/train_entry\.py\b', args):
                    own.append(int(pid))
            own = sorted(set(own))
            if not own:
                if elapsed:
                    event('SUPP09_QUIET_SLOT', {'wait_seconds': round(elapsed, 3)})
                break
            if own != observed:
                event('SUPP09_WAIT_FOR_QUIET_SLOT', {'own_compute_pids': own,
                      'reason': 'live job-owned timing unavailable; data I/O paused'})
                observed = own
            started = time.monotonic()
            time.sleep(30)
            waited = time.monotonic() - started
            elapsed += waited
            self.pause_seconds += waited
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


def rate_limit(start, total):
    delay = total / CAP - (time.monotonic() - start)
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
            raw = src.read(BLOCK)
            if not raw:
                break
            dst.write(raw)
            digest.update(raw)
            total += len(raw)
            rate_limit(start + gate.pause_seconds - initial_pause, total)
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
            data = stream.read(BLOCK)
            if not data:
                break
            checked.update(data)
            seen += len(data)
            rate_limit(start + gate.pause_seconds - initial_pause, seen)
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
        gate = JobGate()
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
SUPP09_UPLOAD_SOURCE
cat > source_manifest.json <<'SUPP09_SOURCE_MANIFEST'
{"format":1,"shards":[{"certificate_sha256":"3254e9f635799d9f97738387c3c52326c8236b52c17e4ffb1e5daadc2fa76dd3","files":{"0.h5":{"bytes":2021546544,"sha256":"1a1527ffe2d916b9f7cc3f0d81b7f53c156176ddfa94c6223914a46371ec2297"},"file_list.pkl":{"bytes":1895762,"sha256":"785a44a1727ef728aec446caa5d7b476ed7d83f10869a38b8ab61a3cbda1dfbd"},"record_digests.jsonl":{"bytes":586424,"sha256":"b8feaa946c99235cd80bc52b38c47a812e9d15992173f8831ef20d1e3b4b7e2e"}},"records":4728,"shard":"00008"},{"certificate_sha256":"c93cdd002ef6d2d5a7cf44e2840e57fbe9c897eea3189701352e1b87936386cc","files":{"0.h5":{"bytes":2098201402,"sha256":"9f4ea5954869943a47e916c2907669a259a03b1b9bb98df0290c8f2c4dadff1f"},"file_list.pkl":{"bytes":1974972,"sha256":"0dd57ce412a1a4a2cbcf01cdd2755a6e0122d42ca4338998158c22e82eaed1ab"},"record_digests.jsonl":{"bytes":614337,"sha256":"b95923476f2dab73dc5ffe5afbd99fa43def9475334afe8e369f193b58b11ac8"}},"records":4953,"shard":"00020"},{"certificate_sha256":"ece9a196453b133970ec5db624f515f9b5c82389900cd245ccdece513aaca1ea","files":{"0.h5":{"bytes":1965983140,"sha256":"beadda054b649b4c92739a15ededf36731fcda2977ade2907bbf412953c4f680"},"file_list.pkl":{"bytes":1923764,"sha256":"d4344b430626fbeebdcd61b508617cb4a695ecd765ab77a9f7a43978b677ecde"},"record_digests.jsonl":{"bytes":565835,"sha256":"b829c0c0c9d453f6caadd6df3e79c86f3bcbc79348f6f5d978f0008d0e5bfe86"}},"records":4562,"shard":"00024"},{"certificate_sha256":"78da1620357684ad57dbf1a1c34cf591a3b7c93e42ad90bd2893bcd27422e1ab","files":{"0.h5":{"bytes":2015389340,"sha256":"b2558957d5091058731f6f475f6a418e021ee0341c75a3f1becc1e6058a8cd87"},"file_list.pkl":{"bytes":1895983,"sha256":"610c454d314fe78aaa50ed49c88d032fcaf1fc2a049db757b848c543e1e8d3e1"},"record_digests.jsonl":{"bytes":589099,"sha256":"e2bda80f071810a444413ab348c285f54555505a27858e0240e08affa7e38831"}},"records":4750,"shard":"00031"},{"certificate_sha256":"8a32751c4ccd24eebd8a56bf1d8b3ee77184ca9f841e0be7b31eff32d43ceb03","files":{"0.h5":{"bytes":2078559725,"sha256":"b16acebf73206e0a050be8253b3fdfc9328a301b82482b69a007b6f0cf62612d"},"file_list.pkl":{"bytes":2021995,"sha256":"7f38daca75a5ef363701a94e1f46b3e58e4042393ad45877b86df8f4fb5c93be"},"record_digests.jsonl":{"bytes":603400,"sha256":"6f7d7866736847efa9e2a3fedc5f8b4750231dcb4d94461c53f8d3d0d326c718"}},"records":4865,"shard":"00033"},{"certificate_sha256":"30ebecc45029f365654ebd06679bba1aee9fc8de2d2aabba37fa4a284039b5e3","files":{"0.h5":{"bytes":2165304642,"sha256":"b3ae154962dce962f89d457ffbcabaa31342649bf624369dfe964c0dd4a05101"},"file_list.pkl":{"bytes":2086335,"sha256":"7ef6c527c6898161e86d1186a703ff3bd793cb1db002c04292308326cee6a389"},"record_digests.jsonl":{"bytes":630361,"sha256":"8e68bae56e45180bf259018790d85edaab90617014ef1b4579bf97980a4383f1"}},"records":5081,"shard":"00041"},{"certificate_sha256":"a7e9691668f99f538e56d19e372da26e1fdaab1832ceb2dca37ab5590b0cccc6","files":{"0.h5":{"bytes":1921691298,"sha256":"95ece2d2306da11b7ce3362f31054850da9b72f80316f1f1c5797ccdbf415940"},"file_list.pkl":{"bytes":1857103,"sha256":"c5b6d82f2dc97ea8eab2b9ffc67061e4a90604f2e092f64568118ec4b0c179a0"},"record_digests.jsonl":{"bytes":560065,"sha256":"d0f21e18ef1c29057fc2f74304a5d3bc71bafe353d3d881df6d926eeebf16328"}},"records":4516,"shard":"00065"},{"certificate_sha256":"eb81c473052b4c1db1003e8ccdf239cda1d93c4fa09ba53ac3f99955cd071cd0","files":{"0.h5":{"bytes":2065349928,"sha256":"dfd1a0ecbfaf2d5998638241952886ebe060636408690536f58f8797ba7ab71c"},"file_list.pkl":{"bytes":1973278,"sha256":"f1cd818ce6fcfc0bb980618af7a4cef9527ead6ac3948771f8f925c9b94e5f0f"},"record_digests.jsonl":{"bytes":603871,"sha256":"b389ddce46d69f15d1ce442b53610894adfd7c7fd593730fd71e28d25aa62e01"}},"records":4869,"shard":"00073"},{"certificate_sha256":"18725165658c955ad69d3fdd4fcf4f566d7139a1bb72425b280bd6975b46b1f9","files":{"0.h5":{"bytes":2177574753,"sha256":"f9682e430c1710f703ef62c94cfb4633cf1852ee6bf89ef23bb109babc710caa"},"file_list.pkl":{"bytes":2003414,"sha256":"591642c59ce89d5f7c9634a7281f8c01cbcd61de1b846de87f7d23d9549c178e"},"record_digests.jsonl":{"bytes":634782,"sha256":"bac424a0f1d65ed1fc76dc52a62a7a94dd8a15612da611d9f2eaf67083e99401"}},"records":5118,"shard":"00079"},{"certificate_sha256":"ade677502959562b5f728543efd46185f4d134ca3e1c8a6dddc342328fded498","files":{"0.h5":{"bytes":2129281558,"sha256":"cc025be8accc91014e492b6dad0ab8318e60cf4a48bc2984d6824243714c8923"},"file_list.pkl":{"bytes":2097534,"sha256":"5ebe31edf45177592cbd5f00f41eb2f62592be8278ce6efd7f426477abfb8388"},"record_digests.jsonl":{"bytes":622747,"sha256":"4befdbae7f70c50701fc59087383fe4a08c0b1c770be84ee212e972507d15751"}},"records":5020,"shard":"00082"},{"certificate_sha256":"841365c3d41d4159590984d99efc5173495da3a444491fa7dc43070ec05b4f8b","files":{"0.h5":{"bytes":2139911583,"sha256":"46c83f5de9d819fe23609a39f3441705f9ac6a1d2464997bc4869d1f2487a0aa"},"file_list.pkl":{"bytes":2051717,"sha256":"35b80955492709a39eebd2067b34cca148bf68a04968e7cffbf7dd2ec52b6d96"},"record_digests.jsonl":{"bytes":626802,"sha256":"c533dcb3c553625be025bbda72055dd017cc9cc83e596f564ac3cf7981735267"}},"records":5052,"shard":"00124"},{"certificate_sha256":"b7042dd539659c01aed6bc765a961f22c281d82fae87e1b1d0e4efb95ddc1221","files":{"0.h5":{"bytes":2309432668,"sha256":"7f3367a3b38d48fb7ebfe95749ec459adec6981994e6e3053e4186811fa05ef3"},"file_list.pkl":{"bytes":2231103,"sha256":"6606560f449fff273ac798097c120df977733a5238f487d404b22f04928c3022"},"record_digests.jsonl":{"bytes":666427,"sha256":"7453322aed824febb6b421748311d210d8b1d05c55345fd5b768da4465200b40"}},"records":5373,"shard":"00128"},{"certificate_sha256":"6ef667b68550c2f7b23f63045c4c648615cd3fd5fe38d9410fe31c232004e30c","files":{"0.h5":{"bytes":2033464424,"sha256":"6cad6045ec470842d6de6e16c39607dba05b76f7c38928b5c5eb998714e64b41"},"file_list.pkl":{"bytes":1905229,"sha256":"ef1e17bb15053bfcb4f87a02e65ddd4e412a5c1729add810d33790e54f0ac048"},"record_digests.jsonl":{"bytes":592114,"sha256":"d7899b6087948795dedb86f085bc1fd8d926045ce2846b56519f406ae75943c3"}},"records":4775,"shard":"00129"},{"certificate_sha256":"90fab40961cfa30593826f38474d3be3133953ee708addd02c81fe25e0bec971","files":{"0.h5":{"bytes":2137500607,"sha256":"742d068d6ea65db8bb9b5c328d845a9d8cb0936ac778e3fdd86e6256320f275e"},"file_list.pkl":{"bytes":2125220,"sha256":"cba1d06a3c884590b56266d6e91d7bce9cb22e076519cfe5e3deb92323f9f539"},"record_digests.jsonl":{"bytes":620340,"sha256":"4c96f9a00b5743179f73230119cd90ae513d5ba7ae119ecf85bddabbd1e277c5"}},"records":5000,"shard":"00139"},{"certificate_sha256":"0c01497bb1211f6046df017d44a11581679e724f9377dca7c7e48c24e44cb06b","files":{"0.h5":{"bytes":2168171990,"sha256":"30c13e98994609b68da48eea9b9c7a24b0109af642ffc995894aa029d2682d79"},"file_list.pkl":{"bytes":2018854,"sha256":"9d504f3e7b879be564f2d76f7e6666e4fc4a3bba3fa594baaa54df6c71d0dfea"},"record_digests.jsonl":{"bytes":632765,"sha256":"327c6a375795482887e39316ae4944337938276d715d3a0416e19d51597fa6c3"}},"records":5101,"shard":"00144"},{"certificate_sha256":"9d7e921752f4a799e2f881dc3ad1c6793d9faf39a6baa4e99a738e02c1a2ab2a","files":{"0.h5":{"bytes":1877311159,"sha256":"2ea2b07544d66af2c7582acfe811a0cb9c8ca66af8e5a1321e646d614cb7fdec"},"file_list.pkl":{"bytes":1733391,"sha256":"c327c6accf8056c6a2001d73b834481543c67b30cb253d4722187c7e4defd24f"},"record_digests.jsonl":{"bytes":548340,"sha256":"af182425533a8b074e173d81dfd3bb71bfdffc62e4c9042c2fb16a9dcb820fce"}},"records":4421,"shard":"00168"},{"certificate_sha256":"f3888cca2c877d543a45b612f58c21adc9939d4a25bfa7450ee85f1db91a77a7","files":{"0.h5":{"bytes":2140358150,"sha256":"a98ab8373c2f00ff1cb89dd9dbe4cc7e5e8d8c35a878ced1000cc1d40d851347"},"file_list.pkl":{"bytes":2006734,"sha256":"fabf0b5a5cf3d56fa2dceb0c1b5de7fdd718db046f6904026b47bf481be224ab"},"record_digests.jsonl":{"bytes":623435,"sha256":"e616f516b5c8267278df6b4a51ada8a2639046d0b631fb892ba3a34386de53b9"}},"records":5027,"shard":"00180"},{"certificate_sha256":"2ef006dd853bcd496cb31b7d4a4e3b1dcbb7ded8deed85bcfbac779eb06099b4","files":{"0.h5":{"bytes":2158126107,"sha256":"0a45c8e8712e2192de6d8e47ca92889215156be13af133d551ab1314f9a4bb37"},"file_list.pkl":{"bytes":2078388,"sha256":"0a7c170e63013be096ef45848d03f6d4deb8db5e224c4f905b248c2ec41f31e1"},"record_digests.jsonl":{"bytes":624769,"sha256":"57f688a68ffc4e741c72ee2a2492644843a359e9fd1605c18488221c86396c5e"}},"records":5036,"shard":"00196"},{"certificate_sha256":"c2800bb6b4bfdcfd5cc79fe007a182be45c32764bf5a2bb1669add76c6a84570","files":{"0.h5":{"bytes":2128711608,"sha256":"8a5577a3cf33588cd7588d59883c9c71126430aced5f324f8a4a50eff257b452"},"file_list.pkl":{"bytes":2068488,"sha256":"96dbe0582fb7dac00a4c4b9273b4dd29bd1486cb0fbef41132cd3b334006a1da"},"record_digests.jsonl":{"bytes":621274,"sha256":"bdfaf593d73008de63d9e51a2bbb7af8e30d18041799c603209350726a86c682"}},"records":5009,"shard":"00198"},{"certificate_sha256":"fa2ba1dbbcfb7efb23562ff642b76e4301cd66519a482c12a331ab7d31e23ffc","files":{"0.h5":{"bytes":2200458395,"sha256":"7849d306d8e56b70b3c1c4bac267c2b88163680fe3bab3c616952a6f5dc5678c"},"file_list.pkl":{"bytes":2106774,"sha256":"03f0f47de433a5017110e6a8287073f57c66b8024ef1fe3aa3327a36a104251f"},"record_digests.jsonl":{"bytes":640135,"sha256":"6c9419fbe525404cfe36a834f7080991a0ac2e10d3e5859ba00c243b4e2949d0"}},"records":5161,"shard":"00218"},{"certificate_sha256":"2b62a40a6751f07e55cd11258a5b2810fdbc3d6acb55362fec52872dd9c84999","files":{"0.h5":{"bytes":2307005868,"sha256":"17dab2d355a652bf0e0887843a5ab046830708082165a2d3c3adbd12977a2822"},"file_list.pkl":{"bytes":2324590,"sha256":"574e99a69298fae0636fb0e3e66e0b1b4ee883e5a3fa2cea8973f2b2607f92ab"},"record_digests.jsonl":{"bytes":671456,"sha256":"38f5005f9eeea29f8fde59bd452fdc19e33afa5121ec368530d035e991377414"}},"records":5413,"shard":"00219"},{"certificate_sha256":"438a4fcc873ae1b61003e2781db307f1824c363e3c60ac8af15ff92ff6aa7c40","files":{"0.h5":{"bytes":2011107243,"sha256":"c5277eb24aa13ce01187e8caeccdcfaae3ccbab186f623022b1900dfbfce0a53"},"file_list.pkl":{"bytes":1962059,"sha256":"8921fc2e400d0c4d19a9af3875fa5766c2143788831d298b518a48546731cbc0"},"record_digests.jsonl":{"bytes":588005,"sha256":"1ba41ab751384d1eba5303781e58d81a63699bb4768cc9e6f5f756e03831cf4f"}},"records":4741,"shard":"00225"},{"certificate_sha256":"2a4365bf5686772684720c83097a412f3647e6c150e924d31fa0af86de8219e7","files":{"0.h5":{"bytes":2231896584,"sha256":"2d6a8c0d4af5ad0f71c5b8a6b3e392fa3138cce5b8fc152a4c529f7a3a9f3c29"},"file_list.pkl":{"bytes":2235651,"sha256":"e914547372075a117decad87d1a0735da53afa3766c08086b97c85e6428a36aa"},"record_digests.jsonl":{"bytes":642613,"sha256":"34b60fc5ee8909b750c586a757fd4ad585c9db6568b5402f6730e3084c0b183f"}},"records":5180,"shard":"00239"},{"certificate_sha256":"24b8e35e897334ad09f69a1625051724ed10f591437b4bc7fb12be9b93656543","files":{"0.h5":{"bytes":2203104609,"sha256":"1d9b3d168224b82f81f99503345f341404c7844167649f7784694952279519eb"},"file_list.pkl":{"bytes":2134610,"sha256":"29c1d92ed0d9134d5250f5c1d2fca57ebe747176f479d0760635c8ac8e5c94e5"},"record_digests.jsonl":{"bytes":638373,"sha256":"244862d998088f7b5041bc1ea430c620254b7c327de8417a2645cb46bcf0f1f8"}},"records":5147,"shard":"00250"},{"certificate_sha256":"cbd9025bb3f5a37fe1a6c707cf65ac07d4c1197520428c881a0b3b8239a3fde0","files":{"0.h5":{"bytes":2034421909,"sha256":"30babb6a7cf0c3fc36691b4f28aac8acbd03e0b176805bc162c366ee75a7bc82"},"file_list.pkl":{"bytes":1928300,"sha256":"d70c5008741ff44795c1fa029ef14f02104a26aa6f7e9230651f7dc9784401a0"},"record_digests.jsonl":{"bytes":593669,"sha256":"7f689c30990a073c46779704131383453edb3393b2d3c5e8a0061b1eb420fcde"}},"records":4788,"shard":"00256"},{"certificate_sha256":"f63335d5b187fdeaddd7acdecb9074d4cff08093cbc8acdfd8058bb627e695c5","files":{"0.h5":{"bytes":2003130239,"sha256":"0494c995a5c8b592f8916933478cb22c2da8c1974807cb6b152eb5fa042bbdd5"},"file_list.pkl":{"bytes":1930517,"sha256":"f7f63c8c40a636aeceeefd36b8bae4f26875f15c03d6ef12dc7dd55dca5e487e"},"record_digests.jsonl":{"bytes":583418,"sha256":"2153ddd30ff6e30ed3cde00692cd667fb5c38e0640c1959352b9de42aebff97b"}},"records":4704,"shard":"00268"},{"certificate_sha256":"971570d1bf3c1a2363e315116feb50a76f3d843885cc3dbc0106f472eceed211","files":{"0.h5":{"bytes":2192181238,"sha256":"b2a531f083ae246f5a5d1b676b93c08894a5d91c2d18a32f4db44e7f0481de2d"},"file_list.pkl":{"bytes":2129724,"sha256":"557f7c08bec7925b3adb2e920bb4b1946770431765a05bd0473d8dc5b0861756"},"record_digests.jsonl":{"bytes":638866,"sha256":"fef5415a6bb625104d8fb673969c2a9f98e533a4be3c73560d302324b4877ca2"}},"records":5150,"shard":"00276"},{"certificate_sha256":"ef94efe14139eca2bcc4859d6007f83625cb72582a177ff0288bff5aba8d1c79","files":{"0.h5":{"bytes":2135500066,"sha256":"48fca93688902972a899981850e9b7e6261021efe7566e72f94811c8a3d01d57"},"file_list.pkl":{"bytes":2117447,"sha256":"948c9f3c87cb0cc523d2eae07f851968838eb596c8ca591ac6e4997c9d84e1f1"},"record_digests.jsonl":{"bytes":620039,"sha256":"7769524db4d36bddfff7465fdba6ed9116451572a5a581c692f191c83cfb413b"}},"records":4998,"shard":"00279"},{"certificate_sha256":"f68d518a1d8c9480280f05152bd7e7241008c6dde6ddc4aeb19b9d2a99c40ca7","files":{"0.h5":{"bytes":2100688637,"sha256":"a5d06f0802fb115065e23d564440ef6046060ce9e210a36f59682cd7a9b9e447"},"file_list.pkl":{"bytes":2041127,"sha256":"a838add23245124bbd1b99c95b8c3943b2d6f368c3b5ea22b908825874efabfa"},"record_digests.jsonl":{"bytes":608726,"sha256":"3959ec4e7f745d1bddbe1ddfeb6638ea33d6c1b5315c718393c101f22e30110d"}},"records":4908,"shard":"00293"},{"certificate_sha256":"0acabaf183d6133cdc69b1a756a621707bf65a2e05551b1df98e87cfb3c143da","files":{"0.h5":{"bytes":2032889869,"sha256":"77bca6d54f6c85af523da60d508239d6540cf26e3037f88b95e89fb28eca1c23"},"file_list.pkl":{"bytes":2016259,"sha256":"90f033ad7efde552b194f28222882c0630d2367df82bd5a2abcde7ebca83b7a3"},"record_digests.jsonl":{"bytes":588439,"sha256":"ece0525cb6cecda7177b2b017c810c28aa5da37e665ba2c976c53fdfa72d2a27"}},"records":4744,"shard":"00300"},{"certificate_sha256":"a233117d55e39fce2b62b9e55089ab935b506720374eb75f875689b882ccc424","files":{"0.h5":{"bytes":2115197729,"sha256":"a8939a56fbcd56c3f270b5e66d89d8bc54068a8350b4f59ca5c1850afac5c529"},"file_list.pkl":{"bytes":2007262,"sha256":"081b2096663fbb83af9ecef29f25802bc30876697f0b1b7a4edc6856ded429d1"},"record_digests.jsonl":{"bytes":618178,"sha256":"9077dafac40e6ef4471fe4e6ef5049a8722db144392c26018cd5a8c0297276a7"}},"records":4984,"shard":"00302"},{"certificate_sha256":"0a9fe83a384c93cdb15d1f2cc31e3e24c9e10f679e213930026b1903a5cfe737","files":{"0.h5":{"bytes":1991354297,"sha256":"2b02ef8932468c6e3b7813aa20c21393b703d95d3b2d62438bb4863fdaf72ea1"},"file_list.pkl":{"bytes":1928676,"sha256":"22aba67b1d5349b4ac45928bf5035d19fccff07d62e80adf768048826cc1673d"},"record_digests.jsonl":{"bytes":575886,"sha256":"1497f8df3630ece74e888c9788459df8fdd2bb3daa95a624e66aa9a5f201a6f1"}},"records":4645,"shard":"00309"},{"certificate_sha256":"8b35a508732ec78eb83561a958878721d68735754fe18504a2e2e5d63d8eab35","files":{"0.h5":{"bytes":2150200414,"sha256":"59bfd83a6de7f48fc246e73dfcfe4edfeb83f524bb5024594907f4ad4f00a73b"},"file_list.pkl":{"bytes":2002266,"sha256":"e13f36cf5bb5e23edc69fe8000849013228f5b8105415238bc1cb755a293d43c"},"record_digests.jsonl":{"bytes":624850,"sha256":"30f769b2c1400e8b8e02d221b8e7d4554c2eff330841fdbf523321f50a83ad11"}},"records":5038,"shard":"00348"},{"certificate_sha256":"4d3372d1b9af79249a7701d1c4c77a8b06f42c2efb2ab01a4c8ecd12ca7d2a59","files":{"0.h5":{"bytes":2230245041,"sha256":"6b7af7515a44c6509f9935aa2f2aa1ee4b771b7fcf5e9712e0459e5b31fe90b7"},"file_list.pkl":{"bytes":2172930,"sha256":"fca84ca7391a9abfade0c77d0341ed3ab31b983b37655bd0d3048ebdc3f92697"},"record_digests.jsonl":{"bytes":645961,"sha256":"ab902e65e483e0ad83892cee69ad8124c72355716cc3025396aed74898d2656d"}},"records":5208,"shard":"00351"},{"certificate_sha256":"70fe1939d632aecc0cc6d7f8ba9f4254fa1e8f2788a1efa70d977e8cd081cc59","files":{"0.h5":{"bytes":1832785149,"sha256":"e68abc91849b39f52148c8bffe27b139aae76d4ffa83e23d295805a6cb276a77"},"file_list.pkl":{"bytes":1733377,"sha256":"3918e78eaf2bd56c0c371b532f4b735aa5ad1228f3f9de065df2263a0f43bfb2"},"record_digests.jsonl":{"bytes":530455,"sha256":"b625cac31f170273c6b9213fd658f349dda997c7c42b0bd7b60cae89926f2264"}},"records":4278,"shard":"00356"},{"certificate_sha256":"a6e1421fd345a21f0a9755df1758299cb6cc02fb5e8ae4142179a48115076324","files":{"0.h5":{"bytes":2048789144,"sha256":"da5ab44bd03b918a49bc4b4c597fcfa95c4e7317eacc79ff9dfeb87bc61d22bd"},"file_list.pkl":{"bytes":1981184,"sha256":"ebf8656f6d609c358b1fad04f1d3975144b4602c73e1baca64d19cc7a84c3e3e"},"record_digests.jsonl":{"bytes":595340,"sha256":"c86ad6dd8e0c8d789c01a3992a3fa0dfcdebb288ad0328b1a0c32002e10b19bd"}},"records":4800,"shard":"00378"},{"certificate_sha256":"5c389a0398d73bfa51d81849f9a33b2be177a741fec6a3599e2e207d0102b966","files":{"0.h5":{"bytes":2056471429,"sha256":"07d2ef2c9e22c321da41543ca14bfd8e9a49890cdb55ffeec94242a921ca8199"},"file_list.pkl":{"bytes":1940175,"sha256":"292cb4f32f6166e91d2a63a0a837f18ac2d7527dcde0953d35c3d463b2246fc2"},"record_digests.jsonl":{"bytes":597816,"sha256":"4264973398de47ea6256a2d5a0276a94d40e4b400c6321460a27302d650a9fb6"}},"records":4820,"shard":"00390"},{"certificate_sha256":"b563147306e4fd08219aadf22c6d8eac88d71faf83bb1308ba6b7cd5e6eb5156","files":{"0.h5":{"bytes":1989167014,"sha256":"fa58659af48e552b106b5f2d170a96761fd2efc09079e015bfeed7a80a2cbcf5"},"file_list.pkl":{"bytes":1932853,"sha256":"16d172945bb693be119b45f40052340278c3fcf94bc2554a4509bd9956082d10"},"record_digests.jsonl":{"bytes":582127,"sha256":"e6cff28948d89df50821f1da92bc854edc484b41267c0350d4d76d7bf3d46ea6"}},"records":4693,"shard":"00417"},{"certificate_sha256":"42872313e0a59b9f35bb3901aea1289ec866e3c2bd9c1a06946d173ecf7017b2","files":{"0.h5":{"bytes":2098288670,"sha256":"b7124b33ec615444931569c7fb9ae2c5b099974671dc756cadefafaa6631012c"},"file_list.pkl":{"bytes":2065150,"sha256":"616b55c17787feabd971b73a16a1ac630a835e67db38cfb2730fb20b983c89d1"},"record_digests.jsonl":{"bytes":616039,"sha256":"9a2363fe4ccea7e18478b36334e848bbe48ec3daaa272bec10fa7fc6ba48ac61"}},"records":4966,"shard":"00436"},{"certificate_sha256":"9d3e3f1647c6fd3970bf774a20f8f3a9a90aa9a697b3b7d48523e537efecf410","files":{"0.h5":{"bytes":2139941231,"sha256":"c23e4551867635280fd73520594401a5aa5528b04a3c603c6d0a3f8a05bc5a2f"},"file_list.pkl":{"bytes":2011601,"sha256":"da7c97fa33368167af629e4ae170d44b4bbf02555ab9b11358c4be6de49ccddd"},"record_digests.jsonl":{"bytes":621600,"sha256":"cb9281d04de72d454f3fb6bb7de6c0e3ec579b718c36a87792510c5bf99e5e0d"}},"records":5013,"shard":"00444"},{"certificate_sha256":"e195672b234722e7e828081007a0d121451231814bfd20ffa83da3a53546e281","files":{"0.h5":{"bytes":2062691569,"sha256":"47c78802c02832090c78f2d58ad82e8a3a07a0621482f102f709d5930e6aceb0"},"file_list.pkl":{"bytes":1939425,"sha256":"56f9c34f61cdabb3e10c7838b4e2e38bacaf9bffea09f422d99ea3169361776c"},"record_digests.jsonl":{"bytes":598980,"sha256":"8465b07b4d2bd98e2c4659a8d70911f1b3dfeacf9ba19bc1aa04060acf518185"}},"records":4830,"shard":"00451"},{"certificate_sha256":"81311994e89b9999dc48a126f0a12594c18ac59f0f490df3e4b8a596a0c9c5fc","files":{"0.h5":{"bytes":2101790543,"sha256":"6be8a78c92d105e593369a41e05430398d74b1c59e91673cb1d4355fce26321c"},"file_list.pkl":{"bytes":1998887,"sha256":"746a8214a0b6c9f9f5817b7435140a283ca019dcb9b5967fef4ecae9c9d52ba0"},"record_digests.jsonl":{"bytes":613154,"sha256":"c5f95a315abffbc3015c3279dc5b3ac85278ed304ebc13686ebe8a62de4d2b78"}},"records":4943,"shard":"00458"},{"certificate_sha256":"d0b6789d49d2aeb194ed4313a01a286491548d32968a8e9320bc276dca670ef7","files":{"0.h5":{"bytes":2043637193,"sha256":"1548a57b5ca8736a0cdb7db5404aacb75139e6a0b07e000a46e73ea03acef56d"},"file_list.pkl":{"bytes":1917684,"sha256":"41152482940266fbb04ea85395d7cc5de8a8f2d324a35b904bf74286e49bf766"},"record_digests.jsonl":{"bytes":595080,"sha256":"300b342c6aba60f9081e723d3b59cb7b4f0a185638134b92093d6866271439f2"}},"records":4799,"shard":"00476"},{"certificate_sha256":"4524ce6fc519881d48546f78451cb009db0ad57f62ed2df1bd0b4026bbaefc76","files":{"0.h5":{"bytes":2082858131,"sha256":"97b51712299e1fea089130993436d0fba6cbf49b406d4db5480f415ba0b22160"},"file_list.pkl":{"bytes":2016371,"sha256":"e2eb9235651ece2020245101e77e164889aa92acefef140ad868507e4982b1e0"},"record_digests.jsonl":{"bytes":609020,"sha256":"9ee390c68925bb9ca54942b0d01a17418e7409ad77b9b544b0e758a932c17a84"}},"records":4909,"shard":"00530"},{"certificate_sha256":"651ee8ccc418eba14b49aaadd526d6e75f4368fdc5951508f0274b922ae24431","files":{"0.h5":{"bytes":2075642348,"sha256":"4c17b9aa9f969753c356343bfd3f5d219d177304cc4baea580a16c9c08a4ed69"},"file_list.pkl":{"bytes":2061088,"sha256":"9ef068a4f62a9f2d6b9caa64546007ba75dec684a2f191b0fe6c8f4fe34362d5"},"record_digests.jsonl":{"bytes":601960,"sha256":"49c956eef0e1e187b319f88fd5996d568b3c1a5c4412de6f4215bffb7a215503"}},"records":4853,"shard":"00532"},{"certificate_sha256":"f08457db97536b7c585520c0733a03df58046787728feb85eea2eec01753053e","files":{"0.h5":{"bytes":1893475273,"sha256":"a4aa026474e9aee74e224d861bbb1255ac0f976ef5b9a5e7fc74f04fcbf0f2c1"},"file_list.pkl":{"bytes":1774239,"sha256":"439ef9fc1ed0371e79f0ed06088a1c763237cc71c6376a4162975df9d3199306"},"record_digests.jsonl":{"bytes":557067,"sha256":"ea79c8bfd141b5c75828a93e0c58152c8d167cb0815a41543ce51b191ba53fe1"}},"records":4492,"shard":"00534"},{"certificate_sha256":"519dff1d4e99cded10cdcda26193a5cf49c6d6ba4bdbd71f771855ea35cd825b","files":{"0.h5":{"bytes":2098860295,"sha256":"7d18e9416a436a7fbc8e7ff4aa70c93010f48f68e03c88681e1430cb9349ccdc"},"file_list.pkl":{"bytes":2034250,"sha256":"4c07f8a09559ec45cdc29d2594add85bc82989bb9fa60b5fc9d3bf49005c7991"},"record_digests.jsonl":{"bytes":607561,"sha256":"7f06cef67ce5491778b0d7c4221af19dd70b67b03a19263aa25a4ef7737b1703"}},"records":4899,"shard":"00537"},{"certificate_sha256":"67e92a6d518090559487716286bbb9458e628759729581fe4ed83bd2fa5be2fa","files":{"0.h5":{"bytes":1911698996,"sha256":"476d8d5577a846384a9ff9960c2117e9509a1d3f70765cd07c0cd6619b4077d4"},"file_list.pkl":{"bytes":1797539,"sha256":"aad612e9954c9ea3129f4149e213db645b7e18ac51b27cebf6e4890ce4f84f14"},"record_digests.jsonl":{"bytes":551690,"sha256":"2abca206154b40307a9aaab4ae4e78f16ebdf6de58213a0612ae7984786701b0"}},"records":4448,"shard":"00541"},{"certificate_sha256":"019b1ae573e796d4902168a3b32c6e5d4eec9bc8f112b7e949c785d67fe57588","files":{"0.h5":{"bytes":2102317140,"sha256":"8a9a61f926547fe1e77e5747f2869bc43254bff04a7ad254717194bd9a47f31f"},"file_list.pkl":{"bytes":2072180,"sha256":"fe38ebd13fb067caeeaf8f1a6a6f4277bae5e24dc75f91d71cd642ecd4f2c01c"},"record_digests.jsonl":{"bytes":614432,"sha256":"3b66eb170fa9ecb29c0dc6bcabba4cdeaf29efe208725dbf3d93d4503603156d"}},"records":4953,"shard":"00558"},{"certificate_sha256":"c08df18d88b0aa3169b3987aba26514a8e265402d72608936c00f16ce9577cad","files":{"0.h5":{"bytes":2083752394,"sha256":"13640da3ee4d7243f6c77abce7924b5acf50312e5e73fd4053200fa0215027eb"},"file_list.pkl":{"bytes":2053247,"sha256":"956ff94ab4b32c6953e466187bde70ef0e87225cdae97303c66751debc2f0ec5"},"record_digests.jsonl":{"bytes":604847,"sha256":"264346646909acbb90b160ab94b54f5489a08d8399ab35b701c03c299594a86b"}},"records":4877,"shard":"00570"},{"certificate_sha256":"4ac8cfe95d120cc39c362c02aeb94dddcb3a15e96088ea8675041707acd21bec","files":{"0.h5":{"bytes":2043720708,"sha256":"0099f32c20021a38aded8b9f97c7bf46cc440b210cabc26b49610ffb7ddd415e"},"file_list.pkl":{"bytes":2031923,"sha256":"a53276afc13b0a0ed435fc2c95dc23be1bd697efc53a7cbf3af937ac870e21ba"},"record_digests.jsonl":{"bytes":589148,"sha256":"d2704931016b9c5c38317f2a155dcc3dfbc9bca8decc926b4db06b0de75a6f14"}},"records":4749,"shard":"00573"},{"certificate_sha256":"d22329eb951f30b3ac4e5072bdcc2f40e856fa64c4c4cb968ef7e5e9234d5e09","files":{"0.h5":{"bytes":2282867850,"sha256":"cd959083a0c937c030b7c8e3c0fad411a37766723957f38a1fac3af22cc8a56b"},"file_list.pkl":{"bytes":2204297,"sha256":"67bdf50b2eece7e7954bbb907980ec118108d8d66a96cdaf983eea4ec9c4f332"},"record_digests.jsonl":{"bytes":664968,"sha256":"f144389525cbb889894aa5129d2f95d0783823b3c478837da7c4cc1d75f869e0"}},"records":5360,"shard":"00578"},{"certificate_sha256":"79f6bc09b2f063c9fa66d177538dc0f3dbee78841001677d6cfab79dcf88418c","files":{"0.h5":{"bytes":2032782618,"sha256":"6b945d5af165979d11182c7d49b30a7662b83cce22e8f313537f347f4b681950"},"file_list.pkl":{"bytes":1891715,"sha256":"dbee3dede63fbef9f5cf15261810f1a89f579b15ed4972940ce35117e9563fa6"},"record_digests.jsonl":{"bytes":589652,"sha256":"2b3b7471d0b3e4ac6933a83bd3923c752e542cd793e1ff184feb34e249c2fb96"}},"records":4755,"shard":"00590"},{"certificate_sha256":"813474836c0451ad0ed42e140dfdea20767f9e9f3810eb8364b817bc2bdc8803","files":{"0.h5":{"bytes":2209244858,"sha256":"cdefe184e8b1f8ea2642f07b85ba49cc32306eee615fd22f2836f534db386ba5"},"file_list.pkl":{"bytes":2054091,"sha256":"055439f14a00590ebfee5d6dd0d8f4f67cbc147c210415e20d4ba2fa3d10e8db"},"record_digests.jsonl":{"bytes":644698,"sha256":"9b18cd494d9dad395fda0610f538b60e238830e09dbd8fe89cf6b5784d6012f2"}},"records":5198,"shard":"00598"},{"certificate_sha256":"4b78c034f257e613e1e23460e0dc9c8dd1c16f7e8829684eb774fc1eeb4b45dd","files":{"0.h5":{"bytes":2131424153,"sha256":"e5c39c0bf1a59e7f345e80eb32d7e7f144003f5d20187e38889e2c1e551de1ac"},"file_list.pkl":{"bytes":2031453,"sha256":"770bdb0d5e4f9cb31c28aefc7179bd765ef0b3c2bee88ec191302f103935b5c1"},"record_digests.jsonl":{"bytes":621610,"sha256":"d944216037d3f2d07fef82af36314bdfd94b6e471ccf7c8017f29e01f30e16c6"}},"records":5011,"shard":"00603"},{"certificate_sha256":"6929fa8c42261419a58aee7d80804357dd999eabff9c67d8824ea05492f94fe4","files":{"0.h5":{"bytes":1895471830,"sha256":"5610c1676a8316cb1591228baab5b5a814e8416f04661ab87a75184ff1e1ac13"},"file_list.pkl":{"bytes":1768193,"sha256":"0eda9765f1ee66aaf913b7707749a046299fc213c4f4a5b4d02004134f379102"},"record_digests.jsonl":{"bytes":554375,"sha256":"6ceb37fdba19b7430bf2867a755a33e8bb19023f6491a6fa466499b598e096c5"}},"records":4470,"shard":"00604"},{"certificate_sha256":"d7661ba34be979424ea084e90cae31c8994d9f762241bf0fd919fc8059e2600a","files":{"0.h5":{"bytes":2026767128,"sha256":"7b3b810f2e1bee90ed2261214b4dff10d6492c6256dae33d9946c4199f345b29"},"file_list.pkl":{"bytes":1859425,"sha256":"7f4cbb80c19bcc6c520d621be44928a3f8fb8287ac8cfce0a10ea5900b13fa7f"},"record_digests.jsonl":{"bytes":591295,"sha256":"bdd98b0bf72fddc2e8350cc31066f0fa6589940be6b384a419a39bfa4f8ecb74"}},"records":4768,"shard":"00635"},{"certificate_sha256":"65d71894d0fe3e01e5afb023f5107ae55c66fecaade15def689be05882bc263b","files":{"0.h5":{"bytes":1978186767,"sha256":"33ee9f2eb6ff117b2877334c12e97a6ac1e8ddd67a92e48633ddf0ff71b7d661"},"file_list.pkl":{"bytes":1832311,"sha256":"dd44527707ca5c20cffe8fe6f128779d9852b051fca8e7685efe6473f9087402"},"record_digests.jsonl":{"bytes":576874,"sha256":"c789928e06f5bca0e3e42f604a1bb01b9b33bcccf7a52d15075f32ae1978a813"}},"records":4652,"shard":"00644"},{"certificate_sha256":"998547dab295a7ff1a7efe52c6a52f7658b1c9a794554017ea3fffb55104ae46","files":{"0.h5":{"bytes":1944361885,"sha256":"e6d1fb399acec23846af99fa64e843a11d15a8229f1ce5671b93972043797f64"},"file_list.pkl":{"bytes":1850305,"sha256":"e1d9d6652fed46ebc659f3984ab1f52101b72c43e6068e01f988544907cb801f"},"record_digests.jsonl":{"bytes":568342,"sha256":"3b242f822f1c0558af211c7b7fdeadcd983883ae21f0578451f863500c3d3594"}},"records":4583,"shard":"00651"},{"certificate_sha256":"9e70aba938296c236a589a0805337c8bc71e8bc173be159426b39e6dc91fdd5c","files":{"0.h5":{"bytes":1907952658,"sha256":"2142bf81278338adb4409d58fb81cc1f4287afd614ea8e7963cddf55ad8bc6cd"},"file_list.pkl":{"bytes":1758871,"sha256":"24db18b1601d7852bc22f7b865a0d0bbe4798c8ead61bc2c9b52338923c6cfb4"},"record_digests.jsonl":{"bytes":557833,"sha256":"1a5692c918bdc72fdcdc3248cb071255b6fcd58eb2a92b5883a5521e407e5d4c"}},"records":4498,"shard":"00658"},{"certificate_sha256":"70e2d4d9fbbb60997a40fb664a4f8bb47754164b955232fcf747f5a6135dd8fa","files":{"0.h5":{"bytes":2034692921,"sha256":"de89bf47e80105fd19ee1cec709cd79f809c06903b9571bb0a7a3594bbd64753"},"file_list.pkl":{"bytes":1902403,"sha256":"ceb929ea18ee25356fea62be3b53b2baff9bdfe482e4ddd01ee72fcffeda7b28"},"record_digests.jsonl":{"bytes":589570,"sha256":"c645f55287489f0ba2144af6127b8c6df2c01ac10c9a94b960bd38adcb9988d0"}},"records":4753,"shard":"00682"},{"certificate_sha256":"283a15fca4a68a489be27215ac6eab38e28cdbd383e170d8945ec93217dcc8a9","files":{"0.h5":{"bytes":2069623371,"sha256":"e9dd49d24cd36b9580c7788b6da19ef6922f71a82787763358231e7ca848375e"},"file_list.pkl":{"bytes":1963370,"sha256":"d142bef9a8d88da8c7fba1473f5c2329cb28ae1664936ea27f43dfba064fbaa5"},"record_digests.jsonl":{"bytes":604586,"sha256":"e31bdcb09ac0ae66d5644fb18ccf6ca08d3e48842b917111873ccd2e95060fca"}},"records":4875,"shard":"00688"},{"certificate_sha256":"6aca2c287988ffbc1275e3615d681832ff7373f8305015c7f72e5a3c91103266","files":{"0.h5":{"bytes":2213378981,"sha256":"6cb792be71c0b7c54a5baa9069744c7c6afd4d99697759f2c528b0cfeb0ced37"},"file_list.pkl":{"bytes":2161668,"sha256":"d07ad50b8faece85beb218f0d1c2d7565a723fe7fb974bf5b7d556bd58f9699a"},"record_digests.jsonl":{"bytes":640357,"sha256":"d633956e796bd801a97603d781220501640182623afb99db2d34b45aee177255"}},"records":5161,"shard":"00706"},{"certificate_sha256":"dc1470a0f71ba5bd0b831e166b2b5f9dc7f892e6de13771b9887198a19900882","files":{"0.h5":{"bytes":1875901127,"sha256":"9db827fe10b1225a74b37d545036f2f3b591499603625fedd018700e664372bf"},"file_list.pkl":{"bytes":1817474,"sha256":"0502ad484b67a6da74beefb2becab13da3ca05efdfe3807f9b09c419097aba80"},"record_digests.jsonl":{"bytes":551093,"sha256":"79579b39fe52f19badf02b5647e4b3ea4afd7286d0936e5f5b7dde797978568f"}},"records":4444,"shard":"00720"},{"certificate_sha256":"86cec1d54b101eced18305c479b80b0d0dd6877848ed422dd5c891d0bc72ea05","files":{"0.h5":{"bytes":2009186687,"sha256":"ece57266bdc06c43774f9d4d04386f8cb402dbcb11d5de219c24df9ce225b6d8"},"file_list.pkl":{"bytes":1898420,"sha256":"b891ca42fa8807eb3244d4adaa6283cfdd876a58c8bc8131248c2c12264cde34"},"record_digests.jsonl":{"bytes":587201,"sha256":"02f972684c1287ce189d3f17416efa4382f6beb984da03fd6544e83b044ab048"}},"records":4735,"shard":"00736"},{"certificate_sha256":"108be15a0dfec07111efaca4c8519271c04dda407b3d0310ecf0dd2d9ae5482d","files":{"0.h5":{"bytes":2056560623,"sha256":"6412d07f4e476fe40fda8c88ac56077d3d10eb7e31dbf623186f5f517fbe0bc1"},"file_list.pkl":{"bytes":1962998,"sha256":"2d1e6ce1483ecabea03d18053a23db1b6f979cbfc4f1d37b036345ed149a778b"},"record_digests.jsonl":{"bytes":598904,"sha256":"94229f2b0ba0a91533a16f8865ac8a5fd97abd18c0258206a93535cb4e013381"}},"records":4829,"shard":"00739"},{"certificate_sha256":"c2c002e7af0d2559bbe1eea19cf404a9616291497540ddf3b5b7209a2c85e2ed","files":{"0.h5":{"bytes":2125263913,"sha256":"9588e1cded55b5dde4fc2b8b80e92b59a9eb2f7c0f5e3913605438dfe9f04a72"},"file_list.pkl":{"bytes":1963353,"sha256":"d519f5dc679061c22118215e0a06015c89ebadcff69d3f35b612cfc1e8871fbc"},"record_digests.jsonl":{"bytes":616473,"sha256":"1d92799094ace68a5954e973adbc310edd748d3faf337ad467896041a472d545"}},"records":4971,"shard":"00743"},{"certificate_sha256":"d9e7a1772ff79990f3499c40166d9c34d178ce62fa210c043bec4b8c4316ce4e","files":{"0.h5":{"bytes":2053680190,"sha256":"42620a3a54727cf76ebf0894fccbb57f9ed57fbfb48d0434c1db279de9906666"},"file_list.pkl":{"bytes":1935805,"sha256":"7569c4235fe970c10c45f8f5f85a7edb177d18dcf9c9d676f83fd9a8aa460140"},"record_digests.jsonl":{"bytes":599380,"sha256":"a3ad129729bb6eb2017a4b7c26a8f59b9064a4755d5f7e748f1052838bbf0846"}},"records":4834,"shard":"00751"},{"certificate_sha256":"9d2a36d034c34c097b57446aa75867e0f751df96349b82df3fe9113b3d055ea5","files":{"0.h5":{"bytes":2056970260,"sha256":"b3a413d8fff02e8e32a461cdb2a84526461b09ddf1cb5c7628f6b64575f61fdf"},"file_list.pkl":{"bytes":2094843,"sha256":"2f7c771fe7075a4ffce5f09ac6f06b639422a0010877d4cc694cae88fc5b9bb1"},"record_digests.jsonl":{"bytes":596067,"sha256":"38763c1d91529d280002a8b2fc982a0cb783052fd10b1a8577ff35b2e8d5db6b"}},"records":4805,"shard":"00753"},{"certificate_sha256":"a8747c820589b008eb975266dd2cf97211c8258e033ea5ca4e84e2a597ac7166","files":{"0.h5":{"bytes":1964016275,"sha256":"fd39a9f8d05c73c378b4006da4bad3360168a85ecb927e75003e760b3adc26ac"},"file_list.pkl":{"bytes":1885426,"sha256":"31c0125c0ca9ef07a84795da058df8dd0f66624be3371aa0233dfc55cbcfea02"},"record_digests.jsonl":{"bytes":569053,"sha256":"6b8afe2635f9c01e4605ea63cff6cf045a2a7e3d07e4e6e2a2c496b5ad765979"}},"records":4589,"shard":"00779"},{"certificate_sha256":"3e18032d005283aeec47a552d85424059351fb43eb0604bbc66001613ae80d49","files":{"0.h5":{"bytes":2210839807,"sha256":"3c6cc67c93fd1588b3489873af5506da90bf8b333576ea20d6430780b800869b"},"file_list.pkl":{"bytes":2204366,"sha256":"59bdcba4703f2a60c090f46778aca2379030566897fa6582f64ff189565557d7"},"record_digests.jsonl":{"bytes":642294,"sha256":"5536857292618828ffd5488d02b08883d31d30c3fddfd0e952254c3763ca3d64"}},"records":5177,"shard":"00780"},{"certificate_sha256":"12eaaea8807f0eaf09a93672836cd56b593fa25944d48462ab951c616d72117b","files":{"0.h5":{"bytes":2253764211,"sha256":"8835fb1f2fa158c5e1e263305501ca55e3f3607c780cba6136135a4c5535303f"},"file_list.pkl":{"bytes":2245562,"sha256":"2f0a2ab29db00caa27767f15ab795eb90f0b4deb17d42d8aeab7288b29941bf9"},"record_digests.jsonl":{"bytes":655830,"sha256":"24a98b556241fd3cb5eba5919d0c95f2112391af86f898b1b880daf1d3506928"}},"records":5286,"shard":"00789"},{"certificate_sha256":"3441ad3e4c188a07eff172f72d071255c864e1004a5195fda2850754c21eadea","files":{"0.h5":{"bytes":1976327637,"sha256":"a69688c55981bb6870e721aaa4097159356bd6ac503c71496f590e0dbc1c16ef"},"file_list.pkl":{"bytes":1836549,"sha256":"bc2905848442512b5027b578b63722eb57e02a04995ce6ded4f7ccf2b9e69353"},"record_digests.jsonl":{"bytes":573855,"sha256":"d7c70065121af156960daac39570b037b8acb18d45d9a244d9d9b2aa964845ad"}},"records":4627,"shard":"00795"},{"certificate_sha256":"38f1eced18181db00048a7b540727ef51b7f2e1c2eee64b9998debd7d504cac6","files":{"0.h5":{"bytes":2032147669,"sha256":"e129b3d61a17270b7cec562de3bfbc07ee7d81bf33234c68d16b0536bc1381d2"},"file_list.pkl":{"bytes":1918982,"sha256":"831273c91c7820c10478c905f8b4d9939aee1d67c1b3a28d8947154cc0a87e9e"},"record_digests.jsonl":{"bytes":596339,"sha256":"7f6dbe7e866810a8482c1f54605a91cf76a190f36a166829b82163d5d03fcc31"}},"records":4808,"shard":"00800"},{"certificate_sha256":"7ca0e01aabdd62b4e8f4bf59131c2ce400a3906d89954c6fd0448ebf4c7204af","files":{"0.h5":{"bytes":1996862136,"sha256":"d6c2f59824b47855447bfe091272be22bea611f043b844728dc49a7a84d36a28"},"file_list.pkl":{"bytes":1909171,"sha256":"96260b3abf92bf709a31dc636e1367fd25948230a28e141995c88c51fa074b90"},"record_digests.jsonl":{"bytes":582238,"sha256":"775454ddf5d7db5a68bd3364755f5e9ad9065ff5bcfcb524e79904880dd122cc"}},"records":4694,"shard":"00821"},{"certificate_sha256":"6732079ea80528bc261d49237c7ccbc457ca66d81bb408de64a26883fe7ad14c","files":{"0.h5":{"bytes":2186092192,"sha256":"450a5d118a916c3b80fa82140bcdf48436182bcc131c4ee35e725466598d1216"},"file_list.pkl":{"bytes":2211988,"sha256":"6c52c88b09a4ecae4979743a911a82d68cbc8360e8f5154ea16182ea49a48280"},"record_digests.jsonl":{"bytes":633896,"sha256":"c4c7c1243295b342b710cee852c221d1c7171c2827548af6f61e3890fa79a9a4"}},"records":5109,"shard":"00829"},{"certificate_sha256":"c176212fcd56ac5d5a7f779848fa6aa7e65c65257d4ece4b474464e38f74ebf8","files":{"0.h5":{"bytes":1891307157,"sha256":"e1a9d2eec6a66ffdc002a1b943f233d9046e0567547e34a802c3fc36e99bdd45"},"file_list.pkl":{"bytes":1805928,"sha256":"95f89f9b58383f6badefa709d815e349fa1a80d95b86f1fa8592f289e11213ca"},"record_digests.jsonl":{"bytes":555180,"sha256":"a8d0588f2ee901f377ea6389e04527d890aedd43a49e131f95e68099f4a57c1b"}},"records":4477,"shard":"00844"},{"certificate_sha256":"dd4029ac314680b7f65fde260831dd2e6ed338709e82d90bc62b75ad599f923f","files":{"0.h5":{"bytes":1927910686,"sha256":"6f12244d8b19937af0cb230a5a1de5d33e1ac8e0fa025a856604688424df3d08"},"file_list.pkl":{"bytes":1771399,"sha256":"1b86a92e74af34533ec487ddb14952ed22014bda1ef623649427ec21e75b008f"},"record_digests.jsonl":{"bytes":564382,"sha256":"fc6ff075ea0973edf6700e72a7e31e8a9a3e7421ee7348880a610cb0e7fc5d13"}},"records":4551,"shard":"00849"},{"certificate_sha256":"134109425d6a3dbef011b3b21658da36d9f95f8522bae24beed7f66f1fbeb304","files":{"0.h5":{"bytes":2133489540,"sha256":"22d293f704910da1d1a46465b5a3659b33d5d5a766dd1dc4f5bf7c8f1d2aba8f"},"file_list.pkl":{"bytes":2029526,"sha256":"4dc5e3b36b329b43c4400d70c9cec4347b3c86aec6cb62fc7e1a35b1d39d3c29"},"record_digests.jsonl":{"bytes":619799,"sha256":"175f4dc1e97de3c6b1bb987aec5875bb9ff671c27f3241c66214883fb473c7d7"}},"records":4997,"shard":"00854"},{"certificate_sha256":"78fb69a139bac878c4b96a68e66acd3906e24d141a7fdb7ef71c0c0c691dc94d","files":{"0.h5":{"bytes":2024316269,"sha256":"0b77dd37114bc6efda079763525e639f1d76738184716952855e6451b72f6476"},"file_list.pkl":{"bytes":1805354,"sha256":"05518daed905c4cecf9671aef7e5e0ebfd6ef74e318d820e8684f0f49594413b"},"record_digests.jsonl":{"bytes":595556,"sha256":"56d29b96d03b3589173a542199290bb6198703e59622f0daddb7d99ee6ca164c"}},"records":4803,"shard":"00859"},{"certificate_sha256":"30a4143a2652bf8b322a8b8be493a75175051f8143133c0e89e5c1c485f94738","files":{"0.h5":{"bytes":2005657526,"sha256":"cec51419643a9fbbc1a24b8dc44937d2ad4730d3f0e08469f713d15503cbab8e"},"file_list.pkl":{"bytes":1994822,"sha256":"a0e31da293fa18f343dd1d6ddce74013103bf43d9173386f409835e8de67902c"},"record_digests.jsonl":{"bytes":583958,"sha256":"392ed2002e37732242148f712eb459170ec9b1dcb06f215e6da7db5288a9484d"}},"records":4708,"shard":"00874"},{"certificate_sha256":"0799a9bd06145971209efc5b012b8fc1de9c5098ce554ad3c7cd610104d89928","files":{"0.h5":{"bytes":2036340240,"sha256":"85ee2dae5066dc27ccc8c781c2d00d97fadf28f6728f6b1336d86541a2e84d6c"},"file_list.pkl":{"bytes":2005465,"sha256":"08f67df7b3d8fdbcd1606c08a031e96263b0a7fd0af44bbab79c7182eaee3839"},"record_digests.jsonl":{"bytes":590800,"sha256":"46dc1e21768633d009a637a83ffea8e779def36b5dcdedb4a0174d1a75d2e648"}},"records":4763,"shard":"00883"},{"certificate_sha256":"fc44c76c25a0c4f12216f851a71ef43bff6f3b26d539cdee186906fdaf2400fe","files":{"0.h5":{"bytes":1791648749,"sha256":"cfe65cc2dd4cfb331d475d8a3c0880440709bc1231a60622e52e9ac191582752"},"file_list.pkl":{"bytes":1694882,"sha256":"a3b5dedcbf43802c82806b13d0aa65c8e04be9efb0b62f21cc82655cf35c9179"},"record_digests.jsonl":{"bytes":520577,"sha256":"c73fd46795d9f8dfbb7e185c1ee574c9de25f85eb162ff709caf775ae69fc207"}},"records":4198,"shard":"00885"},{"certificate_sha256":"b04a909e22f6743a3828dae04d1e4cefb8b640f1bc369ed3a0bf8cb1abf97bfc","files":{"0.h5":{"bytes":2132429722,"sha256":"ac26a675f81e40767f496f767ad000318617103686d5f25ccf31eff33180f0f0"},"file_list.pkl":{"bytes":2000379,"sha256":"3f6a434865f851cf0254e9647e94626be3bf9f05e9ef001a7cdb30a9cc821bf7"},"record_digests.jsonl":{"bytes":619659,"sha256":"9155aab4e4451ca532b98ecb68e5995fc010f88a4ab65081601a2b8f329d92b5"}},"records":4996,"shard":"00887"},{"certificate_sha256":"f7f6f68488008e63bfc36c172a72971d7e3810c70a9fc27f83147106e02fed79","files":{"0.h5":{"bytes":2050307125,"sha256":"a1e334ade878a560b9956c714c73c43614ff8367df7748a26a1368922c221ddc"},"file_list.pkl":{"bytes":1965503,"sha256":"577c8cd5322871ba846d5522813bf77f8860a9ff96e24c250838ada20c318141"},"record_digests.jsonl":{"bytes":597188,"sha256":"e478de54d2ce2af6d8021b88078e4899968f4bb48563a4f914eba9d29ef03a92"}},"records":4816,"shard":"00894"},{"certificate_sha256":"802bc2a8d32e26a45fc7d00e0d9fd387aa423e70a7088f86d8a3539919744365","files":{"0.h5":{"bytes":2178008588,"sha256":"773d5b847a4536f71969a2630a371b62d2f80067568cf388e7218b87cdd5aabe"},"file_list.pkl":{"bytes":2071023,"sha256":"f60459ad360cc1a9ffb501781174f03510072b83d9e598cc5e49fc09c64adfd8"},"record_digests.jsonl":{"bytes":635557,"sha256":"ba03b75cc9a27a12e8e5579fd145359c96a10e35d1049d8464ffd3fbbb1abd69"}},"records":5125,"shard":"00900"},{"certificate_sha256":"2d37b1717d940e78604e3c5eb58b517e96c1ab5b499fe7e038adad2534c5e095","files":{"0.h5":{"bytes":1977237799,"sha256":"13543cfc6867dbf534c7c30d16ac97b1fa00a2fefecc881bc079be7f49ffd19e"},"file_list.pkl":{"bytes":1890112,"sha256":"6ccccb9e1ad0c41e6ce6670215c3e93f21d8ce9ffe5a07f953753264558776d4"},"record_digests.jsonl":{"bytes":575116,"sha256":"959cb3ece729a5b7a14295c7a1dd8dd4295bcc6ef5a16d4ff0ec377bab0bbc67"}},"records":4638,"shard":"00904"},{"certificate_sha256":"88f6df532a82ae091076dbe61b3ca7537f99fa4507df11b81977be5d8368ef01","files":{"0.h5":{"bytes":2190909176,"sha256":"09c4f51e7bfdfe5cdf3fc1a01c1356f14c7885efa25ccf2100a9b5cc82976456"},"file_list.pkl":{"bytes":2247311,"sha256":"c3ef28bae56c362be7247e5754ec97dc57b36c880ab29e04226b90208197fa44"},"record_digests.jsonl":{"bytes":632301,"sha256":"d48176782d1f456e22a22c7b77f6e2cf0cb3ee44a914641d46178a2cc33d1b44"}},"records":5096,"shard":"00906"},{"certificate_sha256":"cf27b7360a9ada626c06d6d432531167bfe6d6284de01fae4f00ea53d478d724","files":{"0.h5":{"bytes":2060139322,"sha256":"895c1ae32c128d475b50d346edc99caa3a83c58d895661598268a6e31b744cb5"},"file_list.pkl":{"bytes":1919538,"sha256":"82949eddcde5b5799e10c04ca92a63d3ce37529fcd880916abb9799856cdca93"},"record_digests.jsonl":{"bytes":603078,"sha256":"60ef6ff698f596fc512848e466d186b841e20f3f453d5791574f47c5dfab6f97"}},"records":4863,"shard":"00910"},{"certificate_sha256":"28d3ea071522dfa54afb8ec3a31896dacb42634d224de73314a757d4709c6ef8","files":{"0.h5":{"bytes":2075469674,"sha256":"2dc1f59bb7f26f2540c5e68d6bd02855795a42d027963fd4d9135517e4f6284e"},"file_list.pkl":{"bytes":2057476,"sha256":"32485bc3dc09655f568a2081955cd554264b09d49f2c6d04dc45e778399d0b4b"},"record_digests.jsonl":{"bytes":601804,"sha256":"725f6d1b4e901bfbe9ebba4c1a68a734f848aec4de6905d0176603410170a8f9"}},"records":4853,"shard":"00926"},{"certificate_sha256":"46df6bfb976746a3a2e7984f4b79e464b1f79b5c271aacb1bd8ad206ec1c5ff9","files":{"0.h5":{"bytes":2219347503,"sha256":"1ae77babbde618f366226e794ef6b33027ef1cefd1f5a65af15731faa23b14f0"},"file_list.pkl":{"bytes":2211428,"sha256":"cefe49f9bf541c9551ca1998ccd2c318a0a07df0b4f1cd2b73d1cffc8729fbb3"},"record_digests.jsonl":{"bytes":644010,"sha256":"4eeb924501e34df2d8704b65e82517f045b9651204244971ffeb3d475d78b270"}},"records":5191,"shard":"00931"},{"certificate_sha256":"b2c8a0713b402fb43ea979a6f003fc931d9fd21a1c2e3b97ab2b9742eac7a534","files":{"0.h5":{"bytes":2107090099,"sha256":"e65440400cf50802f292cbb8bb800811f4821c255d5d2890da8be7bfab750a5c"},"file_list.pkl":{"bytes":2050481,"sha256":"21e16edbae41b63157fd4aa19f30a7e00325233be416d9836a99efc0370330ea"},"record_digests.jsonl":{"bytes":612704,"sha256":"8bc3022f0661062384418f85f0f83e0a3d56548a6444be83b4a0ca835925eee1"}},"records":4940,"shard":"00939"},{"certificate_sha256":"1d65db8164797107fe33b9a2ce33d9147ddcff14d1c50e600dd6623ae5d6d077","files":{"0.h5":{"bytes":2190586172,"sha256":"4d35569f4ed477ec32250369710e4fef3a315159a215873c0475543fb2f6ed20"},"file_list.pkl":{"bytes":2208118,"sha256":"acb0683950375530321bb5e8d8d1a9b55daec731227eea7fa61a67340c45fe8e"},"record_digests.jsonl":{"bytes":639302,"sha256":"ff41da510bc723bcceec198942a0f3ded48ae64bd8e4bf01de7feab2e5537953"}},"records":5153,"shard":"00953"},{"certificate_sha256":"f1111a1c39867417f25970a54a550398a1dce1c577f5edcdac8711c565571fbd","files":{"0.h5":{"bytes":2076968937,"sha256":"516ba13dc77dc8cd52bfbabfc9d895c2783b33221f118a31dbd9b65c310af105"},"file_list.pkl":{"bytes":1999529,"sha256":"ecf2b814dd608c0aa6ff162f503dc4425a03f127868e8cb75296722ee0f69f4b"},"record_digests.jsonl":{"bytes":607253,"sha256":"6a4d2a2e05b1785f84e0927cb8a9f7043ee2cad80ba8051a7fd840df7a2c60bb"}},"records":4896,"shard":"00959"},{"certificate_sha256":"cb6984a31e3b1412803346b6181d05e8c62adb8a722de9d39ad0cc49e5046a37","files":{"0.h5":{"bytes":2221990668,"sha256":"464307f8eaf306853fcfd7e3c4b0b3a82aaa5e553fe6f83cc4d4391f5471db4c"},"file_list.pkl":{"bytes":2135601,"sha256":"a3431165c5c0f6224bc89cf73a66f5314b37e1c9ea907a589342b12cd42e0034"},"record_digests.jsonl":{"bytes":648178,"sha256":"6d2d27ba6c0b811c06d1fbb306c59ff7661e546064db811d8b2cbd248b0432d6"}},"records":5225,"shard":"00960"},{"certificate_sha256":"4183a713342ccc1966a53d19952b3d12ddc9f01d4a8ed7c6ef6697f7dc4826d8","files":{"0.h5":{"bytes":2093980148,"sha256":"676feed9fc4c6c6b64992b6bf8d72ba98e9e785ad0922c0bb11279b9df9606fb"},"file_list.pkl":{"bytes":1974173,"sha256":"26faab075c90fbfe7317cb69a6027c132844fc750d18245bf3009cc377ec3f63"},"record_digests.jsonl":{"bytes":610661,"sha256":"ebeba3edd34128ec63fbac6c24138aac49de1b94e8c4015c3d59a0bb7241075f"}},"records":4924,"shard":"00970"},{"certificate_sha256":"b2ef2143eb1c67b95392712c66201f505c57aefe5ebde8f8ef2a6696f15840e3","files":{"0.h5":{"bytes":2051386197,"sha256":"032bae9112a31e5fabe56a50278ffd19cb17ecc16ba878f1cdf994e82604fbd7"},"file_list.pkl":{"bytes":2004259,"sha256":"4c87667e79b45a5680edc38d70750f70329199c1c1a9fa7bcdf3d6856708f15b"},"record_digests.jsonl":{"bytes":594472,"sha256":"33bdfecbaaad4f03344429508364df8e600a10df874d4d906b3e75d406dc832c"}},"records":4793,"shard":"00975"},{"certificate_sha256":"72cb627e6c4d4b00117d140446db848344815bc24b662907b9632bd6f1593735","files":{"0.h5":{"bytes":1899432100,"sha256":"c8779834321a8f59e4cabdf8006fb834aff4aad76e0efddada754feaf6f752f3"},"file_list.pkl":{"bytes":1880539,"sha256":"36dc8b17666f552463517b5c32ca2a0b7ce7916b5db9119005ec14e806532bdf"},"record_digests.jsonl":{"bytes":555658,"sha256":"275a612e1106097eeef29e1816b511792185425753297c42f9a30e85d923d9c3"}},"records":4481,"shard":"00980"},{"certificate_sha256":"eee9488f935d86b13845cafffc291ea5faa7d596e62a712910aab25c5f5376b0","files":{"0.h5":{"bytes":2044180601,"sha256":"6e5f3fe048d11c34475217d646a79fe625090aaf4384b33657c9c2f194caad58"},"file_list.pkl":{"bytes":1946822,"sha256":"10906867487dd23d64b73e67d3906e03b3ef59303bf5f6527d754ba8c3aa713b"},"record_digests.jsonl":{"bytes":593501,"sha256":"cf8231b92ed2ea0bcdafc2574b53839bd3e5fcca57a4d07e3dfa7e0930a8173f"}},"records":4786,"shard":"00987"},{"certificate_sha256":"b0e4db173f57317feb1869882b49d6064682ae4bda4f86802d913736f1c24860","files":{"0.h5":{"bytes":2269040043,"sha256":"037166da9b59b243f7dabbeaaab39e55e08a93c45f6764db227ce1f7b1bee420"},"file_list.pkl":{"bytes":2257603,"sha256":"3cc43cde4d5c39a6fc6544f4d34fe19de752cb753a3417a8160c3891edd4cf95"},"record_digests.jsonl":{"bytes":662276,"sha256":"5346ff51b5a3f4e64a5a5f686f231488a46b7fd937052f4ad406c584c27881f4"}},"records":5339,"shard":"00994"}],"source_receipt_sha256":"829f98cad55c2476a8b33f4f74918fdc7d6470979e5e99030e69d3e91ce63139"}
SUPP09_SOURCE_MANIFEST
printf '%s  %s\n' e37132da305ebf93c53896e1fe4e6688e8bf258b1c0d2d42b81b4d546da364de womd_owner_mount_241.py da5b9fd62e896e899d59790ede22c8adc6200151582813c9f23996e2376421d1 source_manifest.json | sha256sum -c -
date -Ins
