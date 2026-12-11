"""Build the seed-08 gate package (dispatch 46d78c38 sections 2 and 3), derived from build_s07_package_r2.py (3cb091bc).

Bundle: seed 06's members from scopefix.tar.gz (b6939dcd...), each checked against its manifest line. 29 of the 30 stay
byte-identical. The member cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json (d23bf877...) carries the bytes of
the seed-08 bindings file PRODUCTION_BINDINGS_CL788_S08_20261206.json (e05e764a..., which adds the 20261008 checkpoint):
the gate entry (run_cl807_r2.py lines 87 and 183, unchanged in the revision) and the production modules read the bindings
at that bundle path, and the dispatch allows the revision to change only the digest constant (line 27). Four additions:
the seed-08 revision, the per-window record module, the dispatch and the seed-08 acceptance plan.
WAVE: seed 06's WAVE (46b3ad57...) with seed, checkpoint, formal, entrypoint, code manifest and the gates dispatch digest
changed; the checkpoint comes from the bundle's bindings entry 20261008, the formal INDEX digest from the formal_index entry
of seed 08's DELIVERY (PC copy c3e934b6...). B10_ORDERS.json: seed 06's bytes. Also packs the S4/S5 tools for the test
root. Writes a new folder records/package_s08_gates_r1 (exclusive).
usage: python -I -B build_s08_package.py PLAN_SHA256
"""
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import sys
import tarfile

TASK = Path(__file__).resolve().parents[1]
T5 = TASK.parent
SOURCE = TASK / 'records/package_scopefix_r2/scopefix.tar.gz'
DEST = TASK / 'records/package_s08_gates_r1'
PLAN_NAME = 'ACCEPTANCE_PLAN_CL807_S08_GATES_r1.md'
BINDINGS_MEMBER = 'cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json'
OLD_BINDINGS = 'd23bf8779ba17abb78f5b03f2d280d9eeec6dbdd9c1568ad01e7324566fd09ac'
NEW_BINDINGS_FILE = TASK / 'PRODUCTION_BINDINGS_CL788_S08_20261206.json'
NEW_BINDINGS = 'e05e764a9b7d165f924e4e49dae83ab90702b16825e4e4624e87f3a37f903aa4'
DELIVERY = T5 / 'cl788_wayformer_ledger_stage_b/records/s08_disposition_142_copies_20261206_02/DELIVERY.json'
DELIVERY_SHA = 'c3e934b67efe7770ce98ce75d740edd2a9d354abded27f3e43a2df8633764fe4'
digest = lambda data: sha256(data).hexdigest()
canon = lambda doc: json.dumps(doc, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()

plan_sha = sys.argv[1]
ADD = {
    'cl807_wayformer_noise_production/code/run_cl807_s08.py':
        '0545e0fb192c632cdf972b77ce2440029825d2848f3c754d86564ade27240741',
    'cl807_wayformer_noise_production/code/cl807_shard_records.py':
        '7bcde2f59f15e33f052cd6bdb9eafbdaa23104e8fc71011a7cedb678452b3324',
    'cl807_wayformer_noise_production/DISPATCH_CL807_S07_S08_GATES_20261206.md':
        '46d78c385a950abf81d114055b15cc48d886c1a3220bba20ba0c039fe7cd7c2b',
    f'cl807_wayformer_noise_production/{PLAN_NAME}': plan_sha,
}
TOOLS = {
    's4_job.sh': (TASK / 'records/s08_tools/s4_job.sh', '3b738a193f795c2481bf0d3661297796059045fec4c0ea4e93722f45f161fdbd'),
    's4_single_reference.py': (TASK / 'records/s08_tools/s4_single_reference.py',
                               'a19f48df79d274e548ac27b8cdb72dbb252570a0ecacc51972d3e0cbbe554679'),
    's4_compare.py': (TASK / 'records/s07_tools/s4_compare.py', '352813562f34630cb1ba45f1fe053864512b262b992682b0bf75d7ec353217ad'),
    's5_compare.py': (TASK / 'records/s08_tools/s5_compare.py', '51e3ff71084bb406c664800c0d54de79cfccf268ac571ff92c7cab51688d1ba5'),
    'test_cl807_shard_records_r3.py': (TASK / 'records/test_cl807_shard_records_r3.py',
                                       '66f6317daec952cdc8c8749c21c342d616661d1c3ad41956e2c21aefd8ade689'),
}

original = SOURCE.read_bytes()
if digest(original) != 'b6939dcd65c92a6cf137356c3bb00cb187b49f28d223be4dfd74aef46167783b':
    raise SystemExit('seed-06 package archive differs')
with tarfile.open(fileobj=BytesIO(original), mode='r:gz') as tar:
    parts = {p.name: tar.extractfile(p).read() for p in tar.getmembers()}
old_manifest = parts['BUNDLE_SHA256.txt']
if (len(parts), digest(old_manifest), digest(parts['WAVE.json']), digest(parts['B10_ORDERS.json'])) != (
        33, 'cf19c196b68c41521d037c19abaa5f71982ff756860e10215fe757761ec1c8bf',
        '46b3ad57e28ae9006cc328195465a5c5ebeda946e75d6938bf5c65d23afa3f7c',
        'f24504915c7e316937a41d7c9450a6c74de3d9ad0c16acd906c77f45d2ad39d6'):
    raise SystemExit('seed-06 package identity differs')
old_lines = old_manifest.decode('utf-8').splitlines()
for row in old_lines:
    sha, name = row.split('  ', 1)
    if digest(parts['bundle/' + name]) != sha:
        raise SystemExit('seed-06 member differs: ' + name)

files = {k.removeprefix('bundle/'): v for k, v in parts.items() if k.startswith('bundle/')}
if digest(files[BINDINGS_MEMBER]) != OLD_BINDINGS:
    raise SystemExit('seed-06 bindings member differs from d23bf877')
new_bindings = NEW_BINDINGS_FILE.read_bytes()
if digest(new_bindings) != NEW_BINDINGS:
    raise SystemExit('seed-08 bindings file differs from e05e764a')
files[BINDINGS_MEMBER] = new_bindings
for name, want in ADD.items():
    data = (T5 / name).read_bytes()
    if digest(data) != want or name in files:
        raise SystemExit('addition differs or already present: ' + name)
    files[name] = data
manifest = b''.join((digest(data) + '  ' + name + '\n').encode() for name, data in sorted(files.items()))
new_lines = manifest.decode('utf-8').splitlines()
old_bindings_line = f'{OLD_BINDINGS}  {BINDINGS_MEMBER}'
new_bindings_line = f'{NEW_BINDINGS}  {BINDINGS_MEMBER}'
if old_bindings_line not in old_lines or new_bindings_line not in new_lines:
    raise SystemExit('bindings manifest lines differ from the expected pair')
kept = set(old_lines) - {old_bindings_line}
if not kept <= set(new_lines) or len(new_lines) != len(old_lines) + len(ADD) or old_bindings_line in new_lines:
    raise SystemExit('a seed-06 manifest line other than the bindings member changed')

bindings = json.loads(new_bindings)
ckpt = bindings['checkpoints']['20261008']
delivery_bytes = DELIVERY.read_bytes()
if digest(delivery_bytes) != DELIVERY_SHA:
    raise SystemExit('seed-08 delivery copy differs')
formal_index = json.loads(delivery_bytes)['artefacts']['formal_index']
formal_dir = '/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/formal'
if formal_index['path'] != formal_dir + '/INDEX.json' or ckpt['epoch'] != 150:
    raise SystemExit('formal path or checkpoint epoch differs')

old_wave = json.loads(parts['WAVE.json'])
wave = dict(old_wave)
wave.update(seed=20261008,
            checkpoint=dict(path=ckpt['path'], sha256=ckpt['sha256']),
            formal=dict(path=formal_dir, sha256=formal_index['sha256']),
            entrypoint='cl807_wayformer_noise_production/code/run_cl807_s08.py',
            code_manifest_sha256=digest(manifest),
            gates_dispatch_sha256='46d78c385a950abf81d114055b15cc48d886c1a3220bba20ba0c039fe7cd7c2b')
wave_bytes = canon(wave) + b'\n'
changed = sorted(k for k in set(old_wave) | set(wave) if old_wave.get(k) != wave.get(k))

out = {'BUNDLE_SHA256.txt': manifest, 'WAVE.json': wave_bytes, 'B10_ORDERS.json': parts['B10_ORDERS.json']}
out.update({'bundle/' + name: data for name, data in files.items()})
tools = {}
for name, (path, want) in TOOLS.items():
    data = path.read_bytes()
    if digest(data) != want:
        raise SystemExit('tool differs: ' + name)
    tools['tools/' + name] = data
tool_manifest = b''.join((digest(data) + '  ' + name + '\n').encode() for name, data in sorted(tools.items()))
tools['tools/TOOLS_SHA256.txt'] = tool_manifest


def pack(members):
    stream = BytesIO()
    with tarfile.open(fileobj=stream, mode='w:gz') as tar:
        for name, data in sorted(members.items()):
            item = tarfile.TarInfo(name)
            item.size = len(data)
            tar.addfile(item, BytesIO(data))
    return stream.getvalue()


archive, tool_archive = pack(out), pack(tools)
DEST.mkdir()
for name, data in (('BUNDLE_SHA256.txt', manifest), ('WAVE.json', wave_bytes), ('B10_ORDERS.json', parts['B10_ORDERS.json']),
                   ('s08gates.tar.gz', archive), ('s08tools.tar.gz', tool_archive),
                   ('EXPECTED_MEMBERS.json', canon({k: dict(sha256=digest(v), bytes=len(v)) for k, v in out.items()}) + b'\n'),
                   ('EXPECTED_TOOLS.json', canon({k: dict(sha256=digest(v), bytes=len(v)) for k, v in tools.items()}) + b'\n')):
    with (DEST / name).open('xb') as handle:
        handle.write(data)
print('CL807_S08_PACKAGE', json.dumps(dict(
    archive_sha256=digest(archive), archive_bytes=len(archive), members=len(out), bundle_members=len(files),
    seed06_members_kept=len(kept), bindings_member=dict(path=BINDINGS_MEMBER, seed06_sha256=OLD_BINDINGS, now_sha256=NEW_BINDINGS),
    additions=sorted(ADD), manifest_sha256=digest(manifest),
    wave_sha256=digest(wave_bytes), wave_fields_changed=changed, wave=wave,
    tools_archive_sha256=digest(tool_archive), tools_archive_bytes=len(tool_archive), tools_manifest_sha256=digest(tool_manifest),
    tools={k: digest(v) for k, v in tools.items()}, b10_sha256=digest(parts['B10_ORDERS.json'])), sort_keys=True))
