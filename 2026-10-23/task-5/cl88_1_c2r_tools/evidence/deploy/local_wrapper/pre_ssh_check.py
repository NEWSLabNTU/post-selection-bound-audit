"""CL v0.88.1 stage B, local pre-SSH check.  Read only: no SSH, no evidence written, no bytecode.
Uses the bound runner's own functions; prints JSON."""
import hashlib
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
TOOLS = Path(r'D:\Codex\2026-10-23\task-5\cl88_1_c2r_tools')
sys.path.insert(0, str(TOOLS))
import run_c2r_v4_1 as R  # noqa: E402


def sha(b):
    return hashlib.sha256(b).hexdigest()


WANT_TOOLS = {'remote_c2r_v4_1.py': 'fa71d0e8f94a3a72da5b2c0c18b7c55d88df666a6f5aa9b2dffa97718b3cfb74',
              'run_c2r_v4_1.py': '0dd4117f1130f480c888708815e8a53befb30c189639dca0664da386cd263d0f',
              'poll_c2r.py': 'a794e692dd000a71aed98db1ceaa767d92074ce15b2c0aeec1962edf2b3f869a'}
WANT_FILES = {'APPROVAL_NOTE_CL_v0_88_1.md': (TOOLS / 'APPROVAL_NOTE_CL_v0_88_1.md', 4675, '96b4d6fafd1a60431232f62065cb1900c60b499b7df046be25dc0a26d1b5d38a'),
              'RESUME_EXCEPTION_RULING_dev-v1_c2r.json': (TOOLS / 'record/RESUME_EXCEPTION_RULING_dev-v1_c2r.json', 6035, '8280ade7a5c42681e9fdfd2d25c9006d0f72b4095d6ca00929a7b8d4182e4224'),
              'serial_config_c2r_v4_1.json': (TOOLS / 'config/SERIAL_CONFIG_C2R_v4_1_B.json', 109118, '0dc9a6528161def3216bc3e011b4660b24007f50f4ace45e236d458fcfe0b9e2')}
WANT_STDIN = 'e3de8e32fe37fcdb8777d2cab2cf307daf9957e3f593702255205d886424215a'
ADDENDUM = 'APPROVAL_NOTE_CL_v0_88_1_stage_B_deploy.md'
out = {}

out['tools'] = {n: {'sha256': sha((TOOLS / n).read_bytes()), 'match': sha((TOOLS / n).read_bytes()) == w} for n, w in WANT_TOOLS.items()}
out['deploy_files'] = {n: {'bytes': len(p.read_bytes()), 'sha256': sha(p.read_bytes()), 'match': len(p.read_bytes()) == b and sha(p.read_bytes()) == s}
                       for n, (p, b, s) in WANT_FILES.items()}

# the runner's own pre-SSH checks, in its own order
prov, prov_info = R.provenance_problems()
local = R.c2r_local_problems()
hist, hist_info = R.history_problems()
out['provenance_problems'] = prov
out['server_bindings'] = prov_info.get('server_bindings')
out['c2r_local_problems'] = local
out['history_problems'] = hist
out['history_checks'] = {k: v.get('problems') for k, v in hist_info.items()}

# with the addendum in place: nothing the checks read may mention it, and the manifest is otherwise unchanged
src = (TOOLS / 'run_c2r_v4_1.py').read_text(encoding='utf-8')
out['addendum_named_in_runner'] = ADDENDUM in src or 'stage_B_deploy' in src
out['addendum_named_in_remote'] = 'stage_B_deploy' in (TOOLS / 'remote_c2r_v4_1.py').read_text(encoding='utf-8')
out['runner_iterates_tools_dir'] = any(s in src for s in ('HERE.iterdir', 'HERE.rglob', 'HERE.glob'))
man = json.loads((TOOLS / 'evidence/final_manifest.json').read_bytes())
now = {p.relative_to(TOOLS).as_posix(): sha(p.read_bytes()) for p in sorted(TOOLS.rglob('*')) if p.is_file() and p.name not in ('REPORT.md', 'final_manifest.json')}
reg = {k: v['sha256'] for k, v in man['files'].items()}
out['manifest'] = {'sha256': sha((TOOLS / 'evidence/final_manifest.json').read_bytes()), 'listed': len(reg), 'added': sorted(set(now) - set(reg)),
                   'missing': sorted(set(reg) - set(now)), 'changed': sorted(k for k in set(now) & set(reg) if now[k] != reg[k])}

# regenerate the deploy stdin; the runner's own gate, with an evidence dir that must not exist yet
ev = TOOLS / 'evidence'
script = R.script_for(R.build_payload('deploy'))
got = sha(script)
n, gate = R.gate('deploy', ev / 'deploy', got)
out['deploy_stdin'] = {'sha256': got, 'bytes': len(script), 'want': WANT_STDIN, 'match': got == WANT_STDIN}
out['gate'] = {'attempt': n, 'problems': gate, 'evidence_deploy_exists': (ev / 'deploy').exists(), 'approval_line_needed': R.approval_line('deploy', n)}
p = R.build_payload('deploy')
out['payload'] = {'write_order': p['write_order'], 'control_dir': p['control_dir'], 'code_dir': p['code_dir'], 'code_files': len(p['code_files']),
                  'control_top_names': len(p['control_top_names']), 'file_items': {k: v['sha256'] for k, v in p['file_items'].items()}}
out['ssh_argv'] = R.SSH + [R.REMOTE]
out['timeout_s'] = R.TIMEOUT['deploy']
out['pycache_created'] = [str(x) for x in TOOLS.rglob('__pycache__')]
print(json.dumps(out, indent=1, ensure_ascii=False))
