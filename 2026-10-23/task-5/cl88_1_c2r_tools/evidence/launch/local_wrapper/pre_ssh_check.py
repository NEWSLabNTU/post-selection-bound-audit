"""CL v0.88.1 stage C, local pre-SSH check.  Read only: no SSH, no evidence written, no bytecode.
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


def fsha(p):
    return sha(p.read_bytes()) if p.is_file() else None


WANT_NOTES = {'APPROVAL_NOTE_CL_v0_88_1_stage_C_launch.md': 'af0cd33c1963f74b70c79a03029d015a1f36f91e1341525e24e4d5b6e564519a',
              'REPORT.md': '03ade3eba122c874ba2e3f57b2a1cf10d0f57f09ea211853012ec7d3e170e1af',
              'STAGE_B_DEPLOY_REPORT.md': 'cb402d0039bce975109a1994b14e8af20281c73811c6f8e6ce0b65fffd0c92d3',
              'PREFLIGHT_REPORT.md': '7cdcca06aa462c7bfdd97c656571c2080838632528b26afa463b30efc2075cc5',
              'APPROVAL_NOTE_CL_v0_88_1.md': '96b4d6fafd1a60431232f62065cb1900c60b499b7df046be25dc0a26d1b5d38a',
              'APPROVAL_NOTE_CL_v0_88_1_stage_B_deploy.md': 'c583fb6dd135c1750a05823694b9ebb1fa46c11143389ff5dc761aa1936d7ae0',
              'APPROVAL_NOTE_CL_v0_88_1_preflight.md': '887e3725218c029c4256e432e8bfe469cda65ecb8830a31d5f3562ebe52162cf',
              'APPROVAL_NOTE_CL_v0_88_1_preflight_v2.md': '5a16cc7c62ba47bc9118ad6c1314effe0aec552673865cc4e58267e88524bef5'}
WANT_TOOLS = {'remote_c2r_v4_1.py': 'fa71d0e8f94a3a72da5b2c0c18b7c55d88df666a6f5aa9b2dffa97718b3cfb74',
              'run_c2r_v4_1.py': '0dd4117f1130f480c888708815e8a53befb30c189639dca0664da386cd263d0f',
              'poll_c2r.py': 'a794e692dd000a71aed98db1ceaa767d92074ce15b2c0aeec1962edf2b3f869a'}
WANT_FILES = {'APPROVAL_NOTE_CL_v0_88_1.md': (TOOLS / 'APPROVAL_NOTE_CL_v0_88_1.md', 4675, '96b4d6fafd1a60431232f62065cb1900c60b499b7df046be25dc0a26d1b5d38a'),
              'RESUME_EXCEPTION_RULING_dev-v1_c2r.json': (TOOLS / 'record/RESUME_EXCEPTION_RULING_dev-v1_c2r.json', 6035, '8280ade7a5c42681e9fdfd2d25c9006d0f72b4095d6ca00929a7b8d4182e4224'),
              'serial_config_c2r_v4_1.json': (TOOLS / 'config/SERIAL_CONFIG_C2R_v4_1_B.json', 109118, '0dc9a6528161def3216bc3e011b4660b24007f50f4ace45e236d458fcfe0b9e2')}
WANT_DEPLOY = {'stdout.jsonl': 'bd6442199065f4d0c2d4070f8ecc8f91ca9434a6b9466ae01dc3704c934c4b61',
               'stderr.raw': 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855',
               'attempt.json': 'fb23db3c13f18365852a281f246d5ea4b2d3ac707d5c05db1e9b948c97492817',
               'SSH_EXIT.json': '3c35005694a4e0530f210c2cbc48d51081d0bfaaf58976fae1136b643166d240',
               'PAYLOAD.json': 'de18448d612f062f4025a51ada7b59f57099d0a6cec2420bb888c2e07339a099',
               'stdin.sha256': '5d7eb9822d6b180f6692c4241ed9ba19e431a5f6da0a439b5bc3875c9039f264'}
WANT_PREFLIGHT = {'attempt.json': 'd0996d693883cce1d21356b2ecdb77485266fc21bef7880ead0379a84543d5d6',
                  'PAYLOAD.json': 'e6655c331be4ee299972068af37be974691ef5020d633062a92aa464d0067cef',
                  'SSH_EXIT.json': 'df0d2cf23c0dc33cdb66025afaa4e698dfa404ed846948c5b6a1140e9fbb2faf',
                  'stderr.raw': 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855',
                  'stdin.sha256': '59d54882611893294de909c012f4df248b9c4b5abe216f05f04486eba513e849',
                  'stdout.jsonl': 'a9b58ce6a7c9d60cfa6e05044613878e0caf14aa0e8c38c90e931776fc71233c'}
WANT_STDIN = '3309611c1e3b65bfe7e2e5918cfe71727e016622c3a9530277dd8bf675d1b61b'
WANT_OTHER_STDIN = {'deploy': 'e3de8e32fe37fcdb8777d2cab2cf307daf9957e3f593702255205d886424215a',
                    'preflight': '19fb7173f0a07e44d62fa74621acb3397a35d5c30c3e630a7d9543ccbd2e78c1'}
ADDED_NOTES = ['APPROVAL_NOTE_CL_v0_88_1_preflight.md', 'APPROVAL_NOTE_CL_v0_88_1_preflight_v2.md', 'APPROVAL_NOTE_CL_v0_88_1_stage_B_deploy.md',
               'APPROVAL_NOTE_CL_v0_88_1_stage_C_launch.md', 'STAGE_B_DEPLOY_REPORT.md', 'PREFLIGHT_REPORT.md']
out = {}

out['notes'] = {n: {'sha256': fsha(TOOLS / n), 'match': fsha(TOOLS / n) == w} for n, w in WANT_NOTES.items()}
out['tools'] = {n: {'sha256': fsha(TOOLS / n), 'match': fsha(TOOLS / n) == w} for n, w in WANT_TOOLS.items()}
out['deployed_files_local'] = {n: {'bytes': len(p.read_bytes()), 'sha256': sha(p.read_bytes()), 'match': len(p.read_bytes()) == b and sha(p.read_bytes()) == s}
                               for n, (p, b, s) in WANT_FILES.items()}

# the runner's own pre-SSH checks, in its own order
prov, prov_info = R.provenance_problems()
local = R.c2r_local_problems()
hist, hist_info = R.history_problems()
out['provenance_problems'] = prov
out['server_bindings'] = prov_info.get('server_bindings')
out['bindings_full'] = prov_info.get('bindings_full')
out['provenance_items'] = prov_info.get('items')
out['c2r_local_problems'] = local
out['history_problems'] = hist
out['history_checks'] = {k: v.get('problems') for k, v in hist_info.items()}

# the new note and preflight attempt_01: nothing the checks read may name or iterate them
src = (TOOLS / 'run_c2r_v4_1.py').read_text(encoding='utf-8')
rem = (TOOLS / 'remote_c2r_v4_1.py').read_text(encoding='utf-8')
out['names_in_tools'] = {s: {'runner': s in src, 'remote': s in rem} for s in ('stage_C_launch', 'stage_B_deploy', 'preflight_v2', 'PREFLIGHT_REPORT', 'STAGE_B_DEPLOY_REPORT',
                                                                                'evidence/preflight', 'preflight/attempt_01', 'evidence/deploy', 'deploy/attempt_01')}
out['runner_iterates_tools_dir'] = any(s in src for s in ('HERE.iterdir', 'HERE.rglob', 'HERE.glob'))
out['deploy_evidence_files'] = {n: {'sha256': fsha(TOOLS / 'evidence/deploy/attempt_01' / n), 'match': fsha(TOOLS / 'evidence/deploy/attempt_01' / n) == w} for n, w in WANT_DEPLOY.items()}
out['preflight_evidence_files'] = {n: {'sha256': fsha(TOOLS / 'evidence/preflight/attempt_01' / n), 'match': fsha(TOOLS / 'evidence/preflight/attempt_01' / n) == w} for n, w in WANT_PREFLIGHT.items()}
a = json.loads((TOOLS / 'evidence/preflight/attempt_01/attempt.json').read_text(encoding='utf-8'))
out['preflight_attempt'] = {k: a.get(k) for k in ('mode', 'attempt', 'exit_code', 'note', 'stdin_sha256', 'stderr_bytes')}
rows = [json.loads(l) for l in (TOOLS / 'evidence/preflight/attempt_01/stdout.jsonl').read_text(encoding='utf-8').splitlines()]
kinds = [r['kind'] for r in rows]
out['preflight_done'] = {k: rows[-1].get(k) for k in ('kind', 'deployed', 'launched')}
out['preflight_launch_events'] = sorted(set(kinds) & {'launch_command', 'driver_started', 'launch_failed'})
v = next(r for r in rows if r['kind'] == 'preflight_verdict')
out['preflight_verdict'] = {'all_pass': v['all_pass'], 'stop_reasons': v['stop_reasons']}
man = json.loads((TOOLS / 'evidence/final_manifest.json').read_bytes())
now = {p.relative_to(TOOLS).as_posix(): sha(p.read_bytes()) for p in sorted(TOOLS.rglob('*')) if p.is_file() and p.name not in ('REPORT.md', 'final_manifest.json')}
reg = {k: v['sha256'] for k, v in man['files'].items()}
added = sorted(set(now) - set(reg))
out['manifest'] = {'sha256': fsha(TOOLS / 'evidence/final_manifest.json'), 'listed': len(reg), 'added': added,
                   'added_outside_expected': [x for x in added if x not in ADDED_NOTES and not x.startswith(('evidence/deploy/', 'evidence/preflight/'))],
                   'missing': sorted(set(reg) - set(now)), 'changed': sorted(k for k in set(now) & set(reg) if now[k] != reg[k])}

# regenerate the launch stdin; the runner's own gate, with an evidence dir that must not exist yet
ev = TOOLS / 'evidence'
payload = R.build_payload('launch')
script = R.script_for(payload)
got = sha(script)
n, gate = R.gate('launch', ev / 'launch', got)
out['launch_stdin'] = {'sha256': got, 'bytes': len(script), 'want': WANT_STDIN, 'match': got == WANT_STDIN}
out['other_stdin_unchanged'] = {m: {'sha256': sha(R.script_for(R.build_payload(m))), 'match': sha(R.script_for(R.build_payload(m))) == w} for m, w in WANT_OTHER_STDIN.items()}
out['gate'] = {'attempt': n, 'problems': gate, 'evidence_launch_exists': (ev / 'launch').exists(), 'evidence_polls_exists': (ev / 'polls').exists(),
               'approval_line_needed': R.approval_line('launch', n)}
out['payload'] = {'mode': payload['mode'], 'has_file_items': 'file_items' in payload, 'bound_count': payload['bound_count'], 'start': payload['start'],
                  'through': payload['through'], 'config_name': payload['config_name'], 'config_sha256': payload['config_sha256'],
                  'control_dir': payload['control_dir'], 'code_dir': payload['code_dir'], 'control_top_names': len(payload['control_top_names']),
                  'control_expected': len(payload['control_expected']), 'control_record_only': payload['control_record_only'],
                  'committed_billed': len(payload['committed_billed']), 'autobot_committed_baseline': payload['autobot_committed_baseline'],
                  'new_0003': payload['new_0003'], 'progress': payload['progress']}
out['ssh_argv'] = R.SSH + [R.REMOTE]
out['timeout_s'] = R.TIMEOUT['launch']
out['pycache_created'] = [str(x) for x in TOOLS.rglob('__pycache__')]
print(json.dumps(out, indent=1, ensure_ascii=False))
