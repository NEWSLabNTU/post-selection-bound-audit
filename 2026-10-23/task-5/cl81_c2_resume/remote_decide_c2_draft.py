"""CL v0.81 P2: C-2 preflight criteria -- DRAFT_NOT_FROZEN, local only, never sent to the server by this task.

Built on stage C's remote_stage_c.py (4cebace2...): its four_gates() is reused unchanged (same formula, same
obligations: in-flight = RPC in-flight incl. the old HELD + max(configured external, fresh isolation total); next =
the start batch's reservation; future = every later batch of the plan; A = driver reading, B = future incl. next;
every ledger stage's cap; the 4 TB floor; live free).  Changed against stage C's decide(): start batch 2 instead of 9;
5 product dirs / commit tokens instead of 18; dev scenes are not needed (dev is not run); the control dir is the
stage-C end state; added: dev-v1 row CLOSED_RESIDUAL exactly as billed (not accepted), batches 9-20 COMMITTED with
their billed bytes, batch-1 full output root != the old HELD's sample-gate root.  All numbers are inputs: this
module never decides with the 09:07:41 snapshot values in place of live ones."""
import base64
from pathlib import Path

T5 = Path(r'D:\Codex\2026-10-23\task-5')
REMOTE_C = T5 / r'cl75_driver_v4\stage_c\remote_stage_c.py'
REMOTE_C_SHA = '4cebace281e84b35182b70fb6e559d810be1b4f312476de8811624ae625e12bf'
PLAN = ('train-s02-batch-0002', 'train-s02-batch-0003', 'train-s02-batch-0004', 'train-s02-batch-0005', 'train-s02-batch-0001')


def stage_c_module():
    import hashlib
    raw = REMOTE_C.read_bytes()
    if hashlib.sha256(raw).hexdigest() != REMOTE_C_SHA:
        raise SystemExit('remote_stage_c.py SHA mismatch')
    ns = {'PAYLOAD_B64': base64.b64encode(b'{}').decode(), '__name__': 'remote_stage_c'}
    exec(compile(raw.decode('utf-8'), 'remote_stage_c.py', 'exec'), ns)
    return ns


def decide_c2(obs, cfg, S, D, shared_budget, payload, M):
    checks = {}

    def check(name, ok, **detail):
        checks[name] = {'ok': bool(ok), **detail}
    check('nvidia_smi_rc0', obs['nvidia_smi'].get('returncode') == 0)
    check('config_sha', obs['config']['sha256'] == payload['config_sha256'], got=obs['config']['sha256'])
    check('load_config', obs['load_config'] == 'ok', result=obs['load_config'])
    check('config_code_sha256_as_payload', cfg['code_sha256'] == payload['code_files'])
    check('config_resume_start_is_batch2', cfg['resume']['start'] == payload['start'] == PLAN[0], start=cfg['resume']['start'])
    i0, i1 = S.ORDER.index(payload['start']), S.ORDER.index(payload['through'])
    sl = tuple(S.ORDER[i0:i1 + 1])
    check('plan_is_c2_without_dev', sl == PLAN and 'dev-v1' not in sl and tuple(cfg['c2']['plan']) == PLAN, plan=list(sl))
    want = {**payload['code_files'], **{'inputs/' + n: s for n, s in payload['inputs'].items()}}
    files = {k: v for k, v in obs['code_listing'].items() if v['kind'] != 'd'}
    bad = [k for k, s in want.items() if (files.get(k) or {}).get('sha256') != s or (files.get(k) or {}).get('mode') != '0o100444']
    check('code_dir_exact', set(files) == set(want) and not bad, extra=sorted(set(files) - set(want)), bad=bad)
    names = sorted(obs['control_listing'])
    check('control_dir_is_stage_c_end_state', names == sorted(payload['control_entries']),
          extra=sorted(set(names) - set(payload['control_entries'])), missing=sorted(set(payload['control_entries']) - set(names)))
    st = obs['status']
    check('ledger_status_rpc', obs['status_ok'] and bool(st))
    res = {r['token']: r for r in st.get('reservations', [])}
    nonterm = [r for r in st.get('reservations', []) if r['state'] not in ('COMMITTED', 'CLOSED_RESIDUAL')]
    check('non_terminal_only_old_held', [r['token'] for r in nonterm] == [payload['old_held']], non_terminal=nonterm)
    dev = cfg['resume']['stopped_pending_ruling'][0]
    row = res.get(dev['token']) or {}
    check('dev_v1_closed_residual_as_billed', row.get('state') == 'CLOSED_RESIDUAL'
          and row.get('actual_written_bytes') == dev['committed_residual_bytes'] and row.get('output_root') == dev['output_root'], row=row)
    check('batch8_closed_residual', (res.get(payload['accepted_token']) or {}).get('state') == 'CLOSED_RESIDUAL')
    bad9 = [b for b, (tok, n) in payload['committed_9_20'].items()
            if (res.get(tok) or {}).get('state') != 'COMMITTED' or (res.get(tok) or {}).get('actual_written_bytes') != n]
    check('batches_9_20_committed_as_billed', not bad9, bad=bad9)
    check('resume_start_problems_empty', obs['start_problems'] == [], problems=obs['start_problems'])
    check('commit_tokens_all_ok', len(obs['commit_tokens']) == 5 and all(t.get('ok') is True for t in obs['commit_tokens'].values()),
          not_ok=[b for b, t in obs['commit_tokens'].items() if t.get('ok') is not True])
    check('product_dirs_absent', len(obs['products']) == 5 and not any(p['exists'] for p in obs['products'].values()),
          existing=[b for b, p in obs['products'].items() if p['exists']])
    b1 = next(e for e in cfg['sequence'] if e['batch_id'] == 'train-s02-batch-0001')
    check('batch1_full_root_differs_from_old_held_root', b1['output_root'] != payload['old_held_output_root'],
          full=b1['output_root'], old_held=payload['old_held_output_root'])
    iso = obs['isolation']
    opened = [r for r in iso if r.get('open') == 'mode=ro&immutable=1']
    fresh = sum(r.get('active_held_reserved_sum', 0) for r in opened)
    changed = [r['path'] for r in opened if r.get('stat_before') != r.get('stat_after')]
    check('isolation_no_reference_all_opened_unchanged', obs['isolation_files']['proc_refs'] == [] and len(opened) == len(iso)
          and not changed, changed=changed)
    configured = cfg['external_inflight_bytes']
    check('isolation_fresh_not_above_configured', fresh <= configured, fresh=fresh, configured=configured)
    badb = [b['path'] for b in obs['bound'] if not (b.get('is_file') and b.get('stable') is True and b.get('sha256') in b['expected_sha256'])]
    check('bound_files_present_and_equal', not badb and len(obs['bound']) == payload['bound_count'], bad=badb)
    check('interpreter_present', obs['interpreter']['is_file'] and obs['interpreter']['executable'])
    check('user_manager_running', obs['loginctl'].get('user_manager') == 'running')
    gates = None
    if st:
        external = max(configured, fresh)
        gates = M['four_gates'](st, obs['free'], external, cfg['sequence'], i0, S, D, shared_budget)
        gates['external_basis'] = {'configured': configured, 'fresh_immutable': fresh, 'used': external, 'rule': 'max (contract §8.4)'}
        gates['future_items_ids'] = [i['batch_id'] for i in gates['future_items']]
    check('four_gates_A_driver', bool(gates) and gates['A_driver']['passed'] is True)
    check('four_gates_B_including_next', bool(gates) and gates['B_including_next']['passed'] is True)
    stop = [k for k, v in checks.items() if not v['ok']]
    return {'all_pass': not stop, 'stop_reasons': stop, 'checks': checks, 'four_gate_dry_run': gates}
