"""r3: creates ROOT/pair_01 if absent (r2 99ed9bec stopped at the 241 mkdir guard because pair_01 did not yet exist;
nothing was written on 241); outputs renamed _r3. Nothing else changed.
r2 of relay_disposition.py (6787d116): remote paths as PurePosixPath (r1 turned them into Windows paths on the PC
and stopped at the 142 cd, before any copy); outputs renamed _r2. Nothing else changed.
CL1001, ruling of 2026-12-07 (bwrap private view), items 1-2: copy the seed's decision, investigation and owner
files unchanged into ROOT/pair_01/disposition/ on 241, SHA-256 before and after, each equal to the digest the DELIVERY
terminal record and the decision file name; stop on any difference.
Source: 07 from 142 continuation_20261206_01 (read only; tar stream 142 -> PC memory -> 241); 08 from the complete local
copies T5/cl788.../records/s08_disposition_records_20261206_02 (ruling item 1: 142 only if the local copies are incomplete).
Also writes records/DISP_EXPECT_sNN_r1.json for check_disposition_241.py.
usage: python -B relay_disposition.py SEED"""
import hashlib
import io
import json
import subprocess
import sys
import tarfile
from pathlib import PurePosixPath
from pathlib import Path

TASK = Path(__file__).resolve().parents[1]
T5 = TASK.parent
REC = TASK / 'records'
seed = int(sys.argv[1])
nn = str(seed)[-2:]
DELIVERY = {20261007: ('cl788_wayformer_ledger_stage_b/records/S07_DELIVERY_20261206.json', 'cd018fd14de36df110050d3cab096634a37b366cf8da608b7fda668f7c005d84'),
            20261008: ('cl788_wayformer_ledger_stage_b/records/s08_disposition_142_copies_20261206_02/DELIVERY.json', 'c3e934b67efe7770ce98ce75d740edd2a9d354abded27f3e43a2df8633764fe4')}[seed]
raw = (T5 / DELIVERY[0]).read_bytes()
assert hashlib.sha256(raw).hexdigest() == DELIVERY[1]
D = json.loads(raw)
term, art = D['terminal'], D['artefacts']
names = {'decision': 'decision.json', 'investigation': 'investigation.json', 'owner': 'owner.json'}
want = {}
cont = None
for key, name in names.items():
    p = PurePosixPath(term[key]['path'])
    assert p.name == name
    cont = cont or str(p.parent)
    assert str(p.parent) == cont
    want[name] = term[key]['sha256']
root = f'/home/thsxw/cl812_s{nn}_rehearsal_01'
dst = root + '/pair_01/disposition'
ssh = ['ssh', '-oBatchMode=yes', '-oStrictHostKeyChecking=yes', '-oConnectTimeout=15']
a = ssh + ['-oUserKnownHostsFile=' + str(T5 / 'cl471_wayformer_training/remote/known_hosts_142'), 'thsxw@10.2.15.142']
b = ssh + ['thsxw@10.4.42.241']
log = REC / f'RELAY_s{nn}_disposition_r3.txt'
out = log.open('x')


def say(*x):
    print(*x, flush=True)
    print(*x, file=out, flush=True)


def parse(text):
    return {row.split()[1]: row.split()[0] for row in text.decode().splitlines()}


order = list(names.values())
say('SEED', seed, 'continuation', cont, 'expected', json.dumps(want))
if seed == 20261007:
    before = parse(subprocess.check_output(a + ['cd ' + cont + ' && sha256sum -- ' + ' '.join(order)]))
    say('BEFORE source 142', json.dumps(before))
    assert before == want, 'STOP: 142 source digest differs'
    data = subprocess.check_output(a + ['cd ' + cont + ' && tar -cf - -- ' + ' '.join(order)])
else:
    local = T5 / 'cl788_wayformer_ledger_stage_b/records/s08_disposition_records_20261206_02'
    before = {n: hashlib.sha256((local / n).read_bytes()).hexdigest() for n in order}
    say('BEFORE source local', str(local), json.dumps(before))
    assert before == want, 'STOP: local copy digest differs'
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode='w', format=tarfile.USTAR_FORMAT) as t:
        for n in order:
            t.add(str(local / n), arcname=n, recursive=False)
    data = buf.getvalue()
dec = None
with tarfile.open(fileobj=io.BytesIO(data)) as t:
    got = {}
    for m in t:
        assert m.isfile() and m.name in want, m.name
        body = t.extractfile(m).read()
        got[m.name] = hashlib.sha256(body).hexdigest()
        if m.name == 'decision.json':
            dec = json.loads(body)
say('STREAM', len(data), 'bytes', hashlib.sha256(data).hexdigest(), json.dumps(got))
assert got == want, 'STOP: streamed digest differs'
refs = {'investigation.json': dec['investigation'], 'owner.json': dec['owner_disposition']}
for n, r in refs.items():
    say('DECISION_REF', n, r['path'], r['sha256'])
    assert r['sha256'] == want[n] and r['path'] == cont + '/' + n, 'STOP: decision reference differs'
subprocess.run(b + ['umask 077; test -d ' + root + ' && mkdir -p ' + root + '/pair_01 && test ! -e ' + dst + ' && mkdir ' + dst], check=True)
subprocess.run(b + ['cd ' + dst + ' && umask 077 && tar --no-same-owner -xf -'], input=data, check=True)
after = parse(subprocess.check_output(b + ['cd ' + dst + ' && sha256sum -- ' + ' '.join(order)]))
say('AFTER receiver 241', json.dumps(after))
assert after == want, 'STOP: receiver digest differs'
E = dict(seed=seed, root=root, continuation=cont, files=want, decision_refs={n: r for n, r in refs.items()},
         packing_sha256=art['compare']['sha256'], formal_sha256=art['formal_index']['sha256'],
         certificate_sha256=art['certificate_index']['sha256'], access_check_sha256=art['access_check']['sha256'])
ep = REC / f'DISP_EXPECT_s{nn}_r3.json'
with ep.open('xb') as f:
    f.write(json.dumps(E, indent=1).encode())
say('DISP_EXPECT', ep.name, hashlib.sha256(ep.read_bytes()).hexdigest())
say('RELAY_DISPOSITION_DONE', seed)
