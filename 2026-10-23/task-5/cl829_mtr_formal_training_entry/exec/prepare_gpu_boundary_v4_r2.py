"""Package the v4 offline auditor alongside the unchanged v3 target inputs."""
import difflib
import hashlib
import json
from pathlib import Path


here = Path(__file__).resolve().parent
previous = here / 'prepared_gpu_boundary_v3'
manifest_raw = (previous / 'manifest.json').read_bytes()


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


assert digest(manifest_raw) == 'a7adf493334438ce31bbaf8aa2be6ee3cc97dfaffee0d289010f1f3a9aa6e0ef'
manifest = json.loads(manifest_raw)
old = {name: (previous / name).read_bytes() for name in manifest}
assert all(digest(raw) == manifest[name] for name, raw in old.items())
compile(old['candidate_remote_program.py'], 'candidate_remote_program.py', 'exec')
audit_name = 'audit_gpu_boundary_v4_r2.py'
audit = (here / audit_name).read_bytes()
compile(audit, audit_name, 'exec')
old_audit = 'audit_gpu_boundary_v3.py'
files = {name: raw for name, raw in old.items() if name not in {old_audit, 'audit.diff'}}
files[audit_name] = audit
files['audit.diff'] = b''.join(difflib.diff_bytes(
    difflib.unified_diff, old[old_audit].splitlines(True), audit.splitlines(True),
    b'v3/audit_gpu_boundary_v3.py', b'v4_r2/audit_gpu_boundary_v4_r2.py'))
hashes = {name: digest(raw) for name, raw in files.items()}
files['manifest.json'] = (json.dumps(hashes, indent=2, sort_keys=True) + '\n').encode()
bundle = here / 'prepared_gpu_boundary_v4_r2'
bundle.mkdir()
for name, raw in files.items():
    with (bundle / name).open('xb') as out:
        out.write(raw)
assert set(path.name for path in bundle.iterdir()) == set(files)
assert all((bundle / name).read_bytes() == raw for name, raw in files.items())
print('GPU_V4_PREPARED', json.dumps({
    'manifest': digest(files['manifest.json']), 'files': hashes,
    'unchanged_v3_members': sorted(set(files) & set(old) - {'audit.diff'}),
    'target_commands_sent': 0,
}, sort_keys=True))
