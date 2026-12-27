"""CL1167 section 2: epoch32.ckpt and training_config.json of NDPNet 06 and 07 from 118 (read only) to this PC, then to 243, each checked by SHA-256 at every stop. New files only; nothing is replaced or deleted.
08's weight is already on 243 in the released folder. Usage: python -B relay_weights.py"""
import datetime, hashlib, subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(H.parents[1] / 'cl820_labdrive_loader/exec'))
from transport import ssh  # noqa: E402
SRC, DST = '/home/thsxw/ndpnet_womd_prep_20261202/formal_06_07', '/mnt/disk1/thsxw/cl1167_ndpnet_repeat243/weights'
WANT = {('20261006', 'epoch32.ckpt'): 'acf535295ab8535c826174e8bffb4393de57e02eaf60b7c045c273d4f0ef534b', ('20261006', 'training_config.json'): '032e2341a893c93b01fc4a9d9ae27f2b614c8b9cd068fb02db32d40ba95ce69b',
        ('20261007', 'epoch32.ckpt'): '6bfadb0329ab2de0f7bb7417088b9bb65935e6c862760f9ae531cf6b12e33f8e', ('20261007', 'training_config.json'): '0acf72e2f8b3799e4d0508b963b29e71925b5194fe41b4c513fe7f82b10a8225'}
to243 = lambda cmd: ['ssh', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes', '-o', 'ConnectTimeout=15', '-o', 'ServerAliveInterval=15', '-o', 'ServerAliveCountMax=4', 'thsxw@10.4.42.243', cmd]
log = (H / 'records/relay_weights_01.txt').open('x', encoding='utf-8', buffering=1)
def say(*a): print(datetime.datetime.now().astimezone().isoformat(timespec='seconds'), *a); print(datetime.datetime.now().astimezone().isoformat(timespec='seconds'), *a, file=log)
for (seed, name), want in WANT.items():
    p = H / 'data' / seed / name; p.parent.mkdir(exist_ok=True)
    with p.open('xb') as f: r = subprocess.run(ssh('118', ['cat', f'{SRC}/{seed}/{name}']), stdout=f, timeout=1200)
    got = hashlib.sha256(p.read_bytes()).hexdigest(); say('PC', seed, name, p.stat().st_size, got, 'rc', r.returncode); assert r.returncode == 0 and got == want
    d = f'{DST}/{seed}'
    with p.open('rb') as f: r = subprocess.run(to243(f'set -eu; mkdir -p {d}; set -C; cat > {d}/{name}; chmod 400 {d}/{name}; sha256sum {d}/{name}'), stdin=f, capture_output=True, timeout=1800)
    out = r.stdout.decode().strip(); say('243', out, 'rc', r.returncode, r.stderr.decode('utf-8', 'replace')[-300:]); assert r.returncode == 0 and out.split()[0] == want
say('RELAY_DONE 4 files')
