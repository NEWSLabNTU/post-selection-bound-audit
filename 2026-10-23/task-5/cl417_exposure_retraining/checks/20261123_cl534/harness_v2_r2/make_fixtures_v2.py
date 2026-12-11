"""Harness v2 fixtures: copy, by SHA, every real byte the rehearsal needs into one new folder.  Named files only.

Supersedes ../../20261122_cl526/make_fixtures.py for harness v2.  Four changes: TODAY.json is pinned to the digest the expected
reasons were written against; cl417_lib.py runs from its hashed source, not from cached bytecode; the package is bound to the SHAs recorded by rehearsal_01, and
every fixture, TODAY.json included, is listed in FIXTURES.sha256.

usage: python -I -B make_fixtures_v2.py PACKAGE_DIR NEW_FIXTURE_DIR"""
import importlib.util, json, os, sys

OLD = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), '20261122_cl526')
spec = importlib.util.spec_from_file_location('cl417_lib', os.path.join(OLD, 'cl417_lib.py'))
L = importlib.util.module_from_spec(spec)
with open(spec.origin, 'rb') as source:
    exec(compile(source.read(), spec.origin, 'exec'), L.__dict__)
sys.stdout.reconfigure(encoding='utf-8', newline='\n')
pkg, out = sys.argv[1:]
os.makedirs(out)
listing = []
frozen = {}
for ln in L.rd(os.path.join(OLD, 'records', 'rehearsal_01', 'package.sha256')).decode('utf-8').splitlines():
    h, name = ln.split(None, 1)
    frozen[name.lstrip('*').replace('./', '', 1)] = h


def new(rel, data):
    path = os.path.join(out, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'xb') as f:
        f.write(data)
    listing.append('%s  %s' % (L.sha(data), rel))


def put(rel, src, want):
    new(rel, L.rd(src, want))


put('v3/watch_241_v3.py', L.C + 'launch/watch_241_v3.py', '4fa3c8299af0c74cd893be96c2b504538cd8339a3a7f7191d6cec1d2c85664b8')
put('v3/SCRIPT_SHA256.json.b64.installer', L.C + 'launch/install_watch3_241.sh', 'ae7ad32ef91dd51032439e44d7b913c68c1c75eab8b26779e7a8e2b98c8ea24c')
pins = L.jload(os.path.join(pkg, 'SCRIPT_SHA256.json'), frozen['SCRIPT_SHA256.json'])
for rid in (L.MY_ID,) + L.SMOKE_IDS:
    want = L.MY_START if rid == L.MY_ID else pins['00000000_04_00.0/%s/start_241.sh' % rid]
    put('watch3_scripts/%s/start_241.sh' % rid, L.OUT + rid + '/start_241.sh', want)
for n in ('watch_241_v4.py', 'cpu_probe.py', 'start_241_my_cl526.sh', 'SCRIPT_SHA256.json', 'install_watch4_241.sh'):
    put('package/' + n, os.path.join(pkg, n), frozen[n])
put('rebuild/bin/diag_init.py', L.T5 + 'cl117_port_entry/sandbox/diag_init.py', L.DIAG_SHA)
for n, h in sorted(L.entry_shas().items()):
    put('rebuild/src/' + n, L.T5 + 'cl117_port_entry/rev11/src/' + n, h)
built = L.jload(L.REBUILD + 'built/BUILT.json')
put('rebuild/inputs/my.json', L.REBUILD + 'built/inputs/my.json', built['runs']['my']['input_sha256'])
put('job/job_formal_local.py', L.C + 'launch/job_formal_local.py', L.JOB_SHA)
put('job/mx_v2.job_payload.json', L.REBUILD + 'built/src/mx_v2.job_payload.json', L.MX_PAYLOAD)
put('job/mx_v2.job.json', L.REBUILD + 'built/src/mx_v2.job.json', '54f1e15f3c4c88f7e651b4f503df62988daf8d849ebbfa43b21416033be66b8e')
diag = [json.loads(ln.split('|', 2)[2]) for ln in L.rd(L.REBUILD + 'B.stdout.txt').decode('utf-8').splitlines() if ln.startswith('DIAG|my|')]
if len(diag) != 1:
    sys.exit('STOP: %d DIAG lines for M_Y in the 11-22 rebuild' % len(diag))
today = json.dumps({'diag': diag[0], 'env': built['runs']['my']['env']}, indent=1, sort_keys=True).encode('utf-8')
if L.sha(today) != '170a6582802587b42fceee1bc3acb4a79bd3c7daaa1d1a2c2008af9e17c558ee':
    sys.exit('STOP: TODAY.json is not the one the expected reasons were written against')
new('TODAY.json', today)
with open(os.path.join(out, 'FIXTURES.sha256'), 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(listing) + '\n')
print('\n'.join(listing))
