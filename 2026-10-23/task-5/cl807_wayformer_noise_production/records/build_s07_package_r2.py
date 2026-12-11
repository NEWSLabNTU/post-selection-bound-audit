"""r2, supersedes build_s07_package.py (adc4236b..., run once 2026-12-06, stopped with KeyError before writing
anything): the formal_index entry sits under "artefacts" in S07_DELIVERY_20261206.json. Nothing else changed.

Build the seed-07 gate package (dispatch 46d78c38 sections 2 and 3) from seed 06's installed package bytes.

Bundle: seed 06's 30 members byte-identical (taken from scopefix.tar.gz b6939dcd..., each checked against its manifest
line), plus four additions: the seed-bound revision, the per-window record module, this dispatch and the acceptance plan.
WAVE: seed 06's WAVE (46b3ad57...) with seed, checkpoint, formal, entrypoint, code manifest and the gates dispatch
digest changed; the checkpoint comes from the bundle's PRODUCTION_BINDINGS_CL788.json (d23bf877...) entry 20261007, the
formal INDEX digest from the formal_index entry of S07_DELIVERY_20261206.json (cd018fd1...). B10_ORDERS.json: seed 06's
bytes. Also packs the S4/S5 tools for the test root. Writes a new folder records/package_s07_gates_r1 (exclusive).
usage: python -B build_s07_package.py PLAN_SHA256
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
DEST = TASK / 'records/package_s07_gates_r1'
PLAN_NAME = 'ACCEPTANCE_PLAN_CL807_S07_GATES_r1.md'
digest = lambda data: sha256(data).hexdigest()
canon = lambda doc: json.dumps(doc, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()

plan_sha = sys.argv[1]
ADD = {
    'cl807_wayformer_noise_production/code/run_cl807_s07.py':
        'ee11728638acb624e1f75d73220f4fbd5c4e4719f5210c651f8e3caac6fe0722',
    'cl807_wayformer_noise_production/code/cl807_shard_records.py':
        '7bcde2f59f15e33f052cd6bdb9eafbdaa23104e8fc71011a7cedb678452b3324',
    'cl807_wayformer_noise_production/DISPATCH_CL807_S07_S08_GATES_20261206.md':
        '46d78c385a950abf81d114055b15cc48d886c1a3220bba20ba0c039fe7cd7c2b',
    f'cl807_wayformer_noise_production/{PLAN_NAME}': plan_sha,
}
TOOLS = {
    's4_job.sh': TASK / 'records/s07_tools/s4_job.sh',
    's4_single_reference.py': TASK / 'records/s07_tools/s4_single_reference.py',
    's4_compare.py': TASK / 'records/s07_tools/s4_compare.py',
    's5_compare.py': TASK / 'records/s07_tools/s5_compare.py',
    'test_cl807_shard_records_r3.py': TASK / 'records/test_cl807_shard_records_r3.py',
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
for name, want in ADD.items():
    data = (T5 / name).read_bytes()
    if digest(data) != want or name in files:
        raise SystemExit('addition differs or already present: ' + name)
    files[name] = data
manifest = b''.join((digest(data) + '  ' + name + '\n').encode() for name, data in sorted(files.items()))
new_lines = manifest.decode('utf-8').splitlines()
if not set(old_lines) <= set(new_lines) or len(new_lines) != len(old_lines) + len(ADD):
    raise SystemExit('a seed-06 manifest line changed')

bindings = json.loads(files['cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json'])
if digest(files['cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json']) != \
        'd23bf8779ba17abb78f5b03f2d280d9eeec6dbdd9c1568ad01e7324566fd09ac':
    raise SystemExit('model bindings differ')
ckpt = bindings['checkpoints']['20261007']
delivery_bytes = (T5 / 'cl788_wayformer_ledger_stage_b/records/S07_DELIVERY_20261206.json').read_bytes()
if digest(delivery_bytes) != 'cd018fd14de36df110050d3cab096634a37b366cf8da608b7fda668f7c005d84':
    raise SystemExit('seed-07 delivery differs')
formal_index = json.loads(delivery_bytes)['artefacts']['formal_index']
formal_dir = '/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/formal'
if formal_index['path'] != formal_dir + '/INDEX.json' or ckpt['epoch'] != 150:
    raise SystemExit('formal path or checkpoint epoch differs')

old_wave = json.loads(parts['WAVE.json'])
wave = dict(old_wave)
wave.update(seed=20261007,
            checkpoint=dict(path=ckpt['path'], sha256=ckpt['sha256']),
            formal=dict(path=formal_dir, sha256=formal_index['sha256']),
            entrypoint='cl807_wayformer_noise_production/code/run_cl807_s07.py',
            code_manifest_sha256=digest(manifest),
            gates_dispatch_sha256='46d78c385a950abf81d114055b15cc48d886c1a3220bba20ba0c039fe7cd7c2b')
wave_bytes = canon(wave) + b'\n'
changed = sorted(k for k in set(old_wave) | set(wave) if old_wave.get(k) != wave.get(k))

out = {'BUNDLE_SHA256.txt': manifest, 'WAVE.json': wave_bytes, 'B10_ORDERS.json': parts['B10_ORDERS.json']}
out.update({'bundle/' + name: data for name, data in files.items()})
tools = {}
for name, path in TOOLS.items():
    tools['tools/' + name] = path.read_bytes()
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
                   ('s07gates.tar.gz', archive), ('s07tools.tar.gz', tool_archive),
                   ('EXPECTED_MEMBERS.json', canon({k: dict(sha256=digest(v), bytes=len(v)) for k, v in out.items()}) + b'\n'),
                   ('EXPECTED_TOOLS.json', canon({k: dict(sha256=digest(v), bytes=len(v)) for k, v in tools.items()}) + b'\n')):
    with (DEST / name).open('xb') as handle:
        handle.write(data)
print('CL807_S07_PACKAGE', json.dumps(dict(
    archive_sha256=digest(archive), archive_bytes=len(archive), members=len(out), bundle_members=len(files),
    seed06_members_kept=len(old_lines), additions=sorted(ADD), manifest_sha256=digest(manifest),
    wave_sha256=digest(wave_bytes), wave_fields_changed=changed, wave=wave,
    tools_archive_sha256=digest(tool_archive), tools_archive_bytes=len(tool_archive), tools_manifest_sha256=digest(tool_manifest),
    tools={k: digest(v) for k, v in tools.items()}, b10_sha256=digest(parts['B10_ORDERS.json'])), sort_keys=True))
