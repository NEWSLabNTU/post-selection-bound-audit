"""Rebind the accepted v4 r2 candidate after changing its logical write domain."""
import ast
import base64
import difflib
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
OLD_BUNDLE = HERE / 'prepared_gpu_boundary_v4_r2'
NEW_BUNDLE = HERE / 'prepared_gpu_boundary_v4_r2_config'
OLD_MANIFEST = 'b95cfae9670a0328a177108798be5a882097d6ff47dd7f4fd04705f3588a680d'
OLD_SENDER = HERE / 'run_gpu_v4_r2_scope_118.py'
NEW_SENDER = HERE / 'run_gpu_v4_r2_config_118.py'
OLD_SENDER_SHA = '2354684a53a73e62ec64df6d4cadca6e09d2873238e75c7cc523710a03d24c6c'
TARGET = HERE / 'gpu_boundary_v2_target.py'
TARGET_SHA = 'f962d3e9d1feb5540761586dfd8c1e9d5a088356ec5144663f0f2dbffb70f56f'


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def encode(value):
    return (json.dumps(value, indent=2, sort_keys=True) + '\n').encode()


def checked(path, digest):
    raw = path.read_bytes()
    if sha(raw) != digest:
        raise ValueError(f'Upstream binding differs: {path}')
    return raw


def replaced(raw, old, new):
    if raw.count(old) != 1:
        raise ValueError(f'Expected exactly one occurrence of {old!r}')
    return raw.replace(old, new)


def render(controller, packet, layout):
    return controller + ('\nrun(json.loads(' + repr(json.dumps(packet)) + '), ' + repr(layout) + ')\n').encode()


manifest_bytes = checked(OLD_BUNDLE / 'manifest.json', OLD_MANIFEST)
manifest = json.loads(manifest_bytes)
old = {name: checked(OLD_BUNDLE / name, digest) for name, digest in manifest.items()}
controller = checked(TARGET, TARGET_SHA)
sender = checked(OLD_SENDER, OLD_SENDER_SHA)
layout = old['gpu_boundary_v2_layout.py'].decode()
layout_namespace = {'__name__': 'bound_gpu_layout'}
exec(compile(layout, 'gpu_boundary_v2_layout.py', 'exec'), layout_namespace)
task, legacy = (layout_namespace[name] for name in ('TASK', 'LEGACY'))
old_request = old['candidate_remote_program.py']
invocation = ast.parse(old_request).body[-1].value
packet = json.loads(ast.literal_eval(invocation.args[0].args[0]))
if (packet != json.loads(old['packet.json']) or ast.literal_eval(invocation.args[1]) != layout
        or render(controller, packet, layout) != old_request):
    raise ValueError('Cannot reproduce the accepted target request')

config = old['config.json']
prefix = b'"write_domain": {\n      "value": "'
revised_config = replaced(config, prefix + legacy.encode() + b'"', prefix + task.encode() + b'"')
old_fields = json.loads(config)
old_fields['fields']['write_domain']['value'] = task
if json.loads(revised_config) != old_fields:
    raise ValueError('Unexpected configuration change')
digest = sha(revised_config)
packet['files']['config.json'].update(base64=base64.b64encode(revised_config).decode('ascii'), sha256=digest)
request = render(controller, packet, layout)
compile(request, 'candidate_remote_program.py', 'exec')
inner = layout_namespace['command'](packet['environment'], digest, set(layout_namespace['DEVICES']))
if inner != [*json.loads(old['candidate_inner_argv.json'])[:-1], digest]:
    raise ValueError('Inner argv changed beyond the final configuration hash')

files = dict(old, **{'config.json': revised_config, 'packet.json': encode(packet),
                     'candidate_remote_program.py': request, 'candidate_inner_argv.json': encode(inner)})
hashes = {name: sha(raw) for name, raw in files.items()}
new_manifest = encode(hashes)
new_manifest_sha = sha(new_manifest)
revised_sender = sender
for before, after in (
    (OLD_BUNDLE.name, NEW_BUNDLE.name),
    (OLD_MANIFEST, new_manifest_sha),
    ('CL829_GPU_V4_R2_118_AUTHORIZATION', 'CL829_GPU_V4_R2_CONFIG_118_AUTHORIZATION'),
    ('records/gpu_v4_r2_scope_validation_118', 'records/gpu_v4_r2_config_scope_validation_118'),
):
    revised_sender = replaced(revised_sender, before.encode(), after.encode())
compile(revised_sender, NEW_SENDER.name, 'exec')

changes = {name: (old[name], raw) for name, raw in files.items() if raw != old[name]}
changes.update({'manifest.json': (manifest_bytes, new_manifest), NEW_SENDER.name: (sender, revised_sender)})
diff = b''.join(part for name, (before, after) in changes.items() for part in difflib.diff_bytes(
    difflib.unified_diff, before.splitlines(True), after.splitlines(True),
    ('prior/' + (OLD_SENDER.name if name == NEW_SENDER.name else name)).encode(),
    ('revised/' + name).encode()))
NEW_BUNDLE.mkdir()
for name, raw in {**files, 'manifest.json': new_manifest}.items():
    with (NEW_BUNDLE / name).open('xb') as handle:
        handle.write(raw)
with NEW_SENDER.open('xb') as handle:
    handle.write(revised_sender)
with (HERE / 'gpu_v4_r2_target_config_revision.diff').open('xb') as handle:
    handle.write(diff)
print('CL829_TARGET_CONFIG_PREPARED', json.dumps({
    'manifest_sha256': new_manifest_sha, 'members': hashes, 'sender_sha256': sha(revised_sender),
    'diff_sha256': sha(diff), 'changed': list(changes), 'target_commands_sent': 0,
}, sort_keys=True))
