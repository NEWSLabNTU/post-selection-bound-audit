import ast, base64, hashlib, json, re, subprocess, sys
from pathlib import Path

T = Path(__file__).resolve().parents[2]
E = T / 'cl829_mtr_formal_training_entry/exec'
B = E / 'prepared_gpu_boundary_v4_r2'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
report = E / 'DELIVERY_CL829_GPU_BOUNDARY_V4_R2.md'
assert sha(report) == '58ac53808c73d2f3af774b8e6cea040275d03f1f084e08526a2fd9b58a1c42f7'
for doc in (report, E / 'GPU_BOUNDARY_V4_R2_ACCEPTANCE_CL829.md'):
    rows = re.findall(r'^C\d+ \| sha \| T5\\(.+?) \| ([0-9a-f]{64})$', doc.read_text(encoding='utf-8'), re.M)
    for path, digest in rows:
        assert sha(T / path.replace('\\', '/')) == digest, path
    print('DIRECT_BINDINGS', doc.name, len(rows), 'PASS')
manifest = json.loads((B / 'manifest.json').read_bytes())
for name, digest in manifest.items():
    assert sha(B / name) == digest, name
packet = json.loads((B / 'packet.json').read_bytes())
for name, item in packet['files'].items():
    raw = base64.b64decode(item['base64'], validate=True)
    assert hashlib.sha256(raw).hexdigest() == item['sha256']
    assert raw == (B / name).read_bytes(), name
tree = ast.parse((B / 'candidate_remote_program.py').read_text(encoding='utf-8'))
call = tree.body[-1].value
assert json.loads(ast.literal_eval(call.args[0].args[0])) == packet
assert ast.literal_eval(call.args[1]) == (B / 'gpu_boundary_v2_layout.py').read_text(encoding='utf-8')
assert (B / 'candidate_remote_program.py').read_bytes().startswith((E / 'gpu_boundary_v2_target.py').read_bytes())
for name in ('config.json', 'candidate_remote_program.py', 'candidate_outer_argv.json', 'candidate_inner_argv.json'):
    assert (B / name).read_bytes() == (E / 'prepared_gpu_boundary_v3' / name).read_bytes()
print('EXACT_PACKAGE_AND_REQUEST PASS', len(manifest), 'members')
result = subprocess.run([sys.executable, '-B', str(E / 'check_gpu_boundary_v4_r2_local.py')], capture_output=True, text=True, encoding='utf-8')
print(result.stdout, end='')
print(result.stderr, end='')
assert result.returncode == 0
assert result.stdout.count('GPU_V4_REGRESSION_CASE ') == 23
assert result.stdout.count('V2_LOCAL_CASE ') == 21
assert result.stdout.count('GPU_V4_CONCURRENCY_CASE ') == 20
client = (E / 'run_scope_validation_118_candidate.py').read_text(encoding='utf-8')
assert "directory = HERE / 'prepared_recovery_v1'" in client
assert "(HERE / 'supervise_scope_validation_118.py').read_bytes()" in client
print('OLD_CLIENT_BINDS_V1_NOT_CURRENT_PACKAGE confirmed')
print('REVIEW_COMPLETE local_acceptance_only no_remote_execution')
