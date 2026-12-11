"""Re-render the local v2 candidate with v3 descriptor lifecycle tracing."""
import base64
import difflib
import hashlib
import json
from pathlib import Path

from prepare_gpu_boundary_v2_r2 import encode

here = Path(__file__).resolve().parent
previous = here / 'prepared_gpu_boundary_v2_r2'
manifest = json.loads((previous / 'manifest.json').read_bytes())
sha = lambda raw: hashlib.sha256(raw).hexdigest()
assert sha((previous / 'manifest.json').read_bytes()) == '965b41839cb447eb3c4ddf46a88e66543095cf2ad5a72e4eea0003db0ad7162a'
old = {name: (previous / name).read_bytes() for name in manifest}
assert all(sha(raw) == manifest[name] for name, raw in old.items())
old_layout = old['gpu_boundary_v2_layout.py'].decode()
fragment = "'%file,%process,%ipc,ioctl,write,writev,pwrite64,pwritev,pwritev2,'"
assert old_layout.count(fragment) == 1
layout = old_layout.replace(fragment, fragment[:-1] + "close,close_range,dup,dup2,dup3,fcntl,unshare,'")
target = (here / 'gpu_boundary_v2_target.py').read_bytes()
assert sha(target) == 'f962d3e9d1feb5540761586dfd8c1e9d5a088356ec5144663f0f2dbffb70f56f'
packet = json.loads(old['packet.json'])
packet['files']['gpu_boundary_v2_layout.py'] = {'sha256': sha(layout.encode()),
                                              'base64': base64.b64encode(layout.encode()).decode()}
assert all(packet['files'][name] == row for name, row in json.loads(old['packet.json'])['files'].items()
           if name != 'gpu_boundary_v2_layout.py')
request = target + ('\nrun(json.loads(' + repr(json.dumps(packet)) + '), ' + repr(layout) + ')\n').encode()
compile(request, 'candidate_remote_program.py', 'exec')
namespace = {'__name__': 'cl829_v3_layout'}
exec(compile(layout, 'gpu_boundary_v2_layout.py', 'exec'), namespace)
inner = namespace['command'](packet['environment'], sha(old['config.json']), set(namespace['DEVICES']))
prior_argv = json.loads(old['candidate_inner_argv.json'])
changes = [i for i, (a, b) in enumerate(zip(prior_argv, inner)) if a != b]
assert len(prior_argv) == len(inner) and len(changes) == 1 and inner[changes[0]].startswith('trace=')
previous_audit = (here / 'audit_gpu_boundary_v2.py').read_bytes()
audit = (here / 'audit_gpu_boundary_v3.py').read_bytes()
files = {name: old[name] for name in ('config.json', 'registration.json', 'gpu_boundary_v2_probe.py', 'candidate_outer_argv.json')}
files.update({'candidate_remote_program.py': request, 'packet.json': encode(packet),
              'candidate_inner_argv.json': encode(inner), 'gpu_boundary_v2_layout.py': layout.encode(),
              'audit_gpu_boundary_v3.py': audit, 'check_recovery_trace.py': (here / 'check_recovery_trace.py').read_bytes()})
for name, before, after in (
    ('layout.diff', old_layout, layout),
    ('audit.diff', previous_audit.decode(), audit.decode()),
    ('request.diff', old['candidate_remote_program.py'].decode(), request.decode()),
):
    files[name] = ''.join(difflib.unified_diff(before.splitlines(True), after.splitlines(True),
                                               fromfile='v2/' + name, tofile='v3/' + name)).encode()
hashes = {name: sha(raw) for name, raw in files.items()}
files['manifest.json'] = encode(hashes)
folder = here / 'prepared_gpu_boundary_v3'
folder.mkdir()
for name, raw in files.items():
    with (folder / name).open('xb') as out:
        out.write(raw)
print('GPU_V3_PREPARED', json.dumps({'manifest': sha(files['manifest.json']), 'files': hashes,
      'config_byte_identical': True, 'target_commands_sent': 0}, sort_keys=True))
