"""Assemble stage0/HANDOFF.json from the evidence files (local only)."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
S0 = HERE.parent


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def rows(p): return [json.loads(l) for l in Path(p).read_text(encoding='utf-8').splitlines() if l.startswith('{')]


assoc = json.loads((HERE / 'association/FIRST_BATCH_ASSOCIATION.json').read_text(encoding='utf-8'))
dev = json.loads((HERE / 'dev_allowlist/DEV_ALLOWLIST.json').read_text(encoding='utf-8'))
ro = rows(HERE / 'readonly_pass/stdout.jsonl')
held = next(r for r in ro if r['kind'] == 'old_held_root')
main = {r['kind']: r for r in rows(HERE / 'shell_validation/MAIN/stdout.jsonl')}
post = {r['kind']: r for r in rows(HERE / 'shell_validation/POSTCHECK/stdout.jsonl')}
v7b_lines = rows(HERE / 'shell_validation/V7B/stdout.jsonl')
tests = {p.stem.replace('.out', ''): json.loads(p.read_text(encoding='utf-8').strip().splitlines()[-1])
         for p in (HERE / 'local_tests').glob('*.out.json')}
v = {k: {'passed': main[k]['passed'], 'checks': main[k]['checks']} for k in ('V0', 'V1', 'V2', 'V3', 'V4', 'V5', 'V6', 'V7A', 'V8')}
v['V7B'] = {'passed': all('ActiveState=inactive' in u['show'] and not u['members'] for u in post['units']['units'].values())
            and not post['markers']['processes'],
            'checks': {'ssh_dropped_locally_at_s': json.loads((HERE / 'shell_validation/V7B/SSH_EXIT.json').read_text())['killed'],
                       'heartbeats_received_before_drop': sum(1 for r in v7b_lines if r['kind'] == 'supervisor_line'),
                       'postcheck_unit_inactive_no_members': post['units']['units'][[u for u in post['units']['units'] if 'v7b' in u][0]],
                       'postcheck_marker_processes': post['markers']['processes']}}
handoff = {
    'schema': 'cl61-stage0-handoff-v1',
    'prompt': {'path': str(S0.parent / 'PROMPT_CL_v0_61.md'), 'sha256_read': 'c5c97cf274fa481104a826432c465fd3c7d80468838d02cbbdaea5dec17ebb78',
               'note': '§1.3 executed with the rule from the user message of 2026-10-27 (start_token bridge); the §1.3 text in the file on disk still had the original rule when read.'},
    'stage0_status': 'ALL_ITEMS_PASSED' if all(x['passed'] for x in v.values()) and assoc['status'] == 'CLOSED' else 'STOPPED',
    'production_writes': False, 'production_ledger_opened': False, 'isolation_ledgers_opened': False,
    'item1_first_batch_association': {'status': assoc['status'], 'checks': assoc['checks'],
                                      'file': str(HERE / 'association/FIRST_BATCH_ASSOCIATION.json'),
                                      'sha256': sha(HERE / 'association/FIRST_BATCH_ASSOCIATION.json')},
    'item1_dev_allowlist': {'summary': dev['summary'], 'file': str(HERE / 'dev_allowlist/DEV_ALLOWLIST.json'),
                            'sha256': sha(HERE / 'dev_allowlist/DEV_ALLOWLIST.json')},
    'item1_production_entry_diff': {
        'dev_sha256': '550cc8e04d627ceba7c83a1890421a7f3253fcaa342da9d2057679868637bfae',
        'final_sha256': '996550b50c77a62bad01cd38431842da0fdffc6e5a829bdc3621b05cb076a654',
        'diff_file': str(HERE / 'production_entry_diff/production_entry_550cc8e0_vs_996550b5.diff'),
        'diff_sha256': sha(HERE / 'production_entry_diff/production_entry_550cc8e0_vs_996550b5.diff'),
        'differences': [
            'imports: + time, + typing.Any, + reservation_semantics_v1.reservation_for_logical_limit',
            'convert_scenarios gains keyword argument client',
            'runtime: dev requires runtime_root == output/.runtime and calls configure_process(runtime_root); final requires a separately reserved runtime guard (args.runtime_guard), prepare_only, runtime root disjoint from output, and does not call configure_process in convert_scenarios',
            'final calls runtime.authorize_remaining() before the session checkpoint and before/after each build_converted_anchor call',
            'final adds an export-name safety check (plain file name, not . or ..)',
            "final appends a 'published' row per scene (recording_id, actual_anchor_timestamp_us, export_name, scenario_id, sha256 of the pickled payload) and manifest keys 'published' and 'dispatch_context'",
            "end of conversion: dev calls session.commit() and returns COMMITTED; final calls session.checkpoint() and returns PREPARED_NOT_COMMITTED with a publish_snapshot",
            'exception path: dev ignores hold errors; final records ledger_hold / ledger_hold_error on the exception',
            'final adds reserve_h5_logical() and CLI commands reserve-logical and close-held; raw reserve is refused for H5 stages',
        ],
        'unchanged_lines_in_scene_path': ['export_name, materialized = build_converted_anchor(row, args.dbroot, args.map_root)',
                                          'payload = pickle.dumps(materialized, protocol=pickle.HIGHEST_PROTOCOL)',
                                          '_write_guarded(session, scenarios / export_name, payload)'],
    },
    'item2_code': json.loads((HERE / 'CODE_MANIFEST.json').read_text(encoding='utf-8')),
    'item2_local_tests': tests,
    'item3_shell_validation': v,
    'item3_observations': {
        'cpu_controller': 'scope cgroup has no cpu.max; user@1000090.service cgroup.controllers = "memory pids"; CPUQuota=100% accepted by systemd-run but not enforced',
        'landlock': main['V1']['result']['landlock'],
        'v7b_receipt': 'v7b/product/supervisor_receipt.json exists (2580 B); its content was not read back',
    },
    'item4_old_held': {'token': '973eb53b534e4845af2ae608751484f2', 'output_root': held['path'], 'exists': held['exists'],
                       'parent_exists': held['parent_exists'], 'parent_names': held['parent_names'],
                       'close_held_tree_state': 'would raise StateRejected("residual root is missing or a symlink") at cross_stage_ledger.py:86-87, called from close_held at :529'},
    'server_writes': {'root': post['isolation_listing']['root'], 'files': post['isolation_listing']['files'],
                      'allocated_bytes': post['isolation_listing']['allocated'],
                      'entries': [{k: e[k] for k in ('path', 'type', 'size', 'sha256')} for e in post['isolation_listing']['entries']]},
    'batch6_numbers_for_stage1': {'anchors': 3532, 'a_registered_targets': 41600, 'ego_anchors': 2581,
                                  'reservation_and_fsize_bytes': 36118081536,
                                  'source': 'local conversion_binding copy SHA 2bb4283a... joined with A 355221cd...'},
    'not_run_in_stage0': ['run_full_autobot_h5.py and verify_full_h5.py against real UniTraj/h5py (only their pure-Python parts ran locally)',
                          'd_parent.run_batch against the production ledger or any socket ledger',
                          'stage-1 config (future obligations, plan bindings) not built'],
}
out = json.dumps(handoff, ensure_ascii=False, indent=1).encode('utf-8')
(S0 / 'HANDOFF.json').write_bytes(out)
print(handoff['stage0_status'], {k: x['passed'] for k, x in v.items()}, sha(S0 / 'HANDOFF.json'))
