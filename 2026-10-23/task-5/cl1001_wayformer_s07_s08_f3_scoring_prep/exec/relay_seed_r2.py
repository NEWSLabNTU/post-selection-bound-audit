"""r2 of relay_seed.py (bf111d07): the certificate part also relays compare/DIFFERENCES.jsonl, which
packing_gate.access_gate reads beside RECEIPT.json (line 15), bound to DELIVERY 'differences'. Nothing else changed.
CL1001 P2 relay, derived from cl812 exec/dec05_relay.py (the accepted 06 certificate relay under supplement 09):
tar stream 142 -> PC memory -> 241, 1 MiB blocks, nothing written to the PC except manifests and per-batch receipts
(size, SHA-256 of the stream, D free bytes); every file verified at the receiver against the 142 manifest; resumable
(a batch whose receiver digests already match is skipped and recorded).
usage: python -B relay_seed.py SEED PART      PART in formal | certificate | receipts
 formal      : seed_S/formal/*                          -> ROOT/ledgers/formal/
 certificate : seed_S/certificate_r7_a01/{ledger/*, access_check.json, compare/RECEIPT.json} -> ROOT/pair_01/
 receipts    : cl807/sNN_gates_r1/records/production_{RANK,B10}.json -> ROOT/pair_01/
Bound digests (stop on mismatch before any copy): formal INDEX, certificate INDEX, access_check, compare RECEIPT from
the seed's DELIVERY. Stops when D: free < 80,000,000,000 bytes (supplement 09 item 2)."""
import hashlib
import json
import re
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

TASK = Path(__file__).resolve().parents[1]
T5 = TASK.parent
REC = TASK / 'records'
seed, part = int(sys.argv[1]), sys.argv[2]
assert seed in (20261007, 20261008) and part in ('formal', 'certificate', 'receipts')
nn = str(seed)[-2:]
DELIVERY = {20261007: ('cl788_wayformer_ledger_stage_b/records/S07_DELIVERY_20261206.json', 'cd018fd14de36df110050d3cab096634a37b366cf8da608b7fda668f7c005d84'),
            20261008: ('cl788_wayformer_ledger_stage_b/records/s08_disposition_142_copies_20261206_02/DELIVERY.json', 'c3e934b67efe7770ce98ce75d740edd2a9d354abded27f3e43a2df8633764fe4')}[seed]
raw = (T5 / DELIVERY[0]).read_bytes()
assert hashlib.sha256(raw).hexdigest() == DELIVERY[1]
art = json.loads(raw)['artefacts']
base = f'/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_{seed}'
root = f'/home/thsxw/cl812_s{nn}_rehearsal_01'
if part == 'formal':
    src, dst, select = base, root + '/ledgers', "find formal -maxdepth 1 -type f -printf '%p\\n'"
    bound = {'formal/INDEX.json': art['formal_index']['sha256']}
    pattern = r'formal/[\w.-]+'
elif part == 'certificate':
    src, dst = base + '/certificate_r7_a01', root + '/pair_01'
    select = "{ find ledger -maxdepth 1 -type f -printf '%p\\n'; echo access_check.json; echo compare/RECEIPT.json; echo compare/DIFFERENCES.jsonl; }"
    bound = {'ledger/INDEX.json': art['certificate_index']['sha256'], 'access_check.json': art['access_check']['sha256'],
             'compare/RECEIPT.json': art['compare']['sha256'], 'compare/DIFFERENCES.jsonl': art['differences']['sha256']}
    pattern = r'ledger/[\w.-]+|access_check\.json|compare/RECEIPT\.json|compare/DIFFERENCES\.jsonl'
else:
    src, dst = f'/tmp3/thsxw_wf/cl807/s{nn}_gates_r1/records', root + '/pair_01'
    select = "printf 'production_RANK.json\\nproduction_B10.json\\n'"
    bound = {}
    pattern = r'production_(?:RANK|B10)\.json'
ssh = ['ssh', '-oBatchMode=yes', '-oStrictHostKeyChecking=yes', '-oConnectTimeout=15']
a = ssh + ['-oUserKnownHostsFile=' + str(T5 / 'cl471_wayformer_training/remote/known_hosts_142'), 'thsxw@10.2.15.142']
b = ssh + ['thsxw@10.4.42.241']
tag = f's{nn}_{part}'
manifest_path = REC / f'RELAY_{tag}_MANIFEST.txt'
log_path = REC / f'RELAY_{tag}_TRANSFER.txt'


def output(host, command):
    return subprocess.check_output(host + [command])


def guard():
    free = shutil.disk_usage(TASK).free
    if free < 80_000_000_000:
        raise SystemExit(f'STOP: D disk guard {free}')
    return free


def copy_batch(names):
    args = ' '.join(map(shlex.quote, names))
    send = 'cd ' + src + ' && nice -n 19 ionice -c 3 tar -cf - -- ' + args
    recv = 'cd ' + dst + ' && umask 077 && nice -n 15 ionice -c 2 -n 7 tar --no-same-owner -xf -'
    h = hashlib.sha256()
    size = 0
    with subprocess.Popen(a + [send], stdout=subprocess.PIPE) as reader, subprocess.Popen(b + [recv], stdin=subprocess.PIPE) as writer:
        while block := reader.stdout.read(1024 * 1024):
            guard()
            writer.stdin.write(block)
            h.update(block)
            size += len(block)
        writer.stdin.close()
        assert reader.wait() == writer.wait() == 0
    return size, h.hexdigest()


guard()
if manifest_path.exists():
    manifest = manifest_path.read_bytes()
else:
    manifest = output(a, 'cd ' + src + ' && ' + select + ' | LC_ALL=C sort | xargs -r sha256sum')
    manifest_path.open('xb').write(manifest)
want = {}
for row in manifest.decode().splitlines():
    sha, name = row.split()
    assert re.fullmatch(pattern, name), name
    want[name] = sha
for name, digest in bound.items():
    print('BOUND', name, 'expected', digest, 'observed', want.get(name), flush=True)
    if want.get(name) != digest:
        raise SystemExit('STOP: bound digest differs ' + name)
print('MANIFEST', tag, len(want), 'files', hashlib.sha256(manifest).hexdigest(), flush=True)
output(b, 'umask 077; test -d ' + root + ' && mkdir -p ' + dst + ('/ledger ' + dst + '/compare' if part == 'certificate' else ''))
names = list(want)
done = 0
for i in range(0, len(names), 100):
    batch = names[i:i + 100]
    args = ' '.join(map(shlex.quote, batch))
    check = 'cd ' + dst + ' && sha256sum -- ' + args
    expected = ''.join(want[n] + '  ' + n + '\n' for n in batch).encode()
    already = subprocess.run(b + [check], capture_output=True)
    if already.returncode == 0 and already.stdout == expected:
        with log_path.open('a') as out:
            print(i, len(batch), 0, hashlib.sha256(expected).hexdigest(), guard(), 'already verified at receiver', file=out)
        continue
    size, digest = copy_batch(batch)
    assert output(b, check) == expected, 'receiver digest differs'
    done += size
    with log_path.open('a') as out:
        print(i, len(batch), size, digest, guard(), 'verified at receiver', file=out)
    print('BATCH', i, len(names), size, done, flush=True)
print('RELAY_DONE', tag, len(names), done, flush=True)
