"""CL v0.72 preflight analysis (local, no network): reads stdout.jsonl of the one read-only preflight and writes
PREFLIGHT_RESULT.json (every check with its raw numbers, the four-gate dry run for the first batch) and
preflight_bindings.json (the 18 sample file_list.pkl SHAs for finalize_config.py).  Any failed check is listed in
stop_reasons; nothing is launched from here."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
L72 = HERE.parents[1]
ROOT = L72.parent
S0_CODE = Path(r'D:\Codex\2026-10-23\task-5\cl61_h5_contract\stage0\code')
OLD_HELD = '973eb53b534e4845af2ae608751484f2'
CL62 = '809f58f195f14fd3b1b294789db16a61'
R2 = 'c8f9bda2e52743e59083faea2f10922b'


def analyze(rows, payload, template, D, S, shared_budget, expected_dev=2915):
    stop, checks = [], {}

    def check(name, ok, **detail):
        checks[name] = {'ok': bool(ok), **detail}
        if not ok:
            stop.append(name)
    kinds = [r['kind'] for r in rows]
    by_kind = {}
    for r in rows:
        by_kind.setdefault(r['kind'], []).append(r)
    one = lambda k: (by_kind.get(k) or [None])[0]
    check('nvidia_smi_first', kinds[:1] == ['nvidia_smi'] and one('nvidia_smi').get('returncode') == 0,
          returncode=(one('nvidia_smi') or {}).get('returncode'))
    check('script_completed', kinds[-1:] == ['done'])

    ls = one('ledger_status') or {}
    status = ls.get('status') or {}
    check('ledger_status_rpc', ls.get('ok') is True and bool(status), error=ls.get('error'))
    res = {r['token']: r for r in status.get('reservations', [])}
    token_rows = {}
    for e in template['sequence']:
        ct = e['commit_tokens']
        toks = list(ct['recordings']) + list(ct['index'])
        states = {t: (res.get(t) or {}).get('state') for t in toks}
        mism = [t for t, want in (ct.get('expected_ledger') or {}).items()
                if any((res.get(t) or {}).get(k) != v for k, v in want.items())]
        token_rows[e['batch_id']] = {'tokens': len(toks), 'committed': sum(s == 'COMMITTED' for s in states.values()),
                                     'not_committed': [t for t, s in states.items() if s != 'COMMITTED'],
                                     'expected_ledger_mismatch': mism}
    check('commit_tokens_committed', all(not v['not_committed'] and not v['expected_ledger_mismatch'] for v in token_rows.values()),
          per_batch=token_rows)
    non_terminal = [r for r in status.get('reservations', []) if r['state'] not in ('COMMITTED', 'CLOSED_RESIDUAL')]
    check('non_terminal_only_old_held', [r['token'] for r in non_terminal] == [OLD_HELD], non_terminal=non_terminal)
    check('cl62_closed_residual_and_r2_committed',
          (res.get(CL62) or {}).get('state') == 'CLOSED_RESIDUAL' and (res.get(R2) or {}).get('state') == 'COMMITTED',
          cl62=res.get(CL62), r2=res.get(R2))

    files_row = one('isolation_ledger_files') or {}
    iso = by_kind.get('isolation_ledger', [])
    opened = [r for r in iso if r.get('open') == 'mode=ro&immutable=1']
    with_res = [r for r in opened if 'active_held_reserved_sum' in r]
    total = sum(r['active_held_reserved_sum'] for r in with_res)
    unwritten = sum(r['active_held_unwritten_sum'] for r in with_res)
    wal = [{'path': r['path'], 'wal': (r.get('stat_before') or {}).get('-wal'), 'shm': (r.get('stat_before') or {}).get('-shm')}
           for r in opened if (r.get('stat_before') or {}).get('-wal')]
    changed = [r['path'] for r in opened if r.get('stat_before') != r.get('stat_after')]
    check('isolation_no_active_reference', files_row.get('proc_refs') == [], proc_refs=files_row.get('proc_refs'))
    check('isolation_all_opened_immutable', len(opened) == len(iso) == files_row.get('count') and not any('error' in r for r in opened),
          files=files_row.get('count'), opened=len(opened), errors=[r for r in opened if 'error' in r])
    check('isolation_files_unchanged_by_reading', not changed, changed=changed)
    check('isolation_total_equals_configured', total == template['external_inflight_bytes'],
          fresh_active_held_reserved_total=total, fresh_active_held_unwritten_total=unwritten,
          configured=template['external_inflight_bytes'], ledgers_with_reservations=len(with_res),
          other_schema=len(opened) - len(with_res), ledgers_with_wal=wal)

    absent = by_kind.get('absent_check', [])
    check('paths_absent', len(absent) == len(payload['must_not_exist']) and not any(r['exists'] for r in absent),
          existing=[r['path'] for r in absent if r['exists']], checked=len(absent))

    frows = {r['path']: r for r in by_kind.get('file', [])}
    missing = [f['path'] for f in payload['files'] if not (frows.get(f['path']) or {}).get('is_regular_file')]
    bad_sha = [f['path'] for f in payload['files'] if f['sha256'] and (frows.get(f['path']) or {}).get('sha256') != f['sha256']]
    unstable = [p for p, r in frows.items() if r.get('is_regular_file') and r.get('stable') is not True]
    check('bound_files_exist_and_match', not missing and not bad_sha and not unstable and len(frows) == len(payload['files']),
          files=len(payload['files']), missing=missing, sha_mismatch=bad_sha, unstable=unstable)
    file_lists = {e['sample']['file_list']['path']: (frows.get(e['sample']['file_list']['path']) or {})
                  for e in template['sequence'] if e['sample']}
    check('sample_file_lists_found', len(file_lists) == 18 and all(r.get('sha256') for r in file_lists.values()),
          found=sum(bool(r.get('sha256')) for r in file_lists.values()),
          sizes={p: r.get('size') for p, r in file_lists.items()})

    dev = by_kind.get('dev_file', [])
    dev_bad = [payload['dev_files'][r['i']]['path'] for r in dev
               if not r['exists'] or r.get('sha256') != payload['dev_files'][r['i']]['sha256'] or r.get('stable') is not True]
    check('dev_allowlist_files', len(dev) == len(payload['dev_files']) == expected_dev and not dev_bad,
          checked=len(dev), bad=dev_bad[:20], bad_count=len(dev_bad), seconds=(one('dev_files_done') or {}).get('seconds'))

    free_row = one('free_bytes') or {}
    free = free_row.get('f_bavail_x_f_frsize')
    gate = None
    if status and free is not None:
        seq = template['sequence']
        future = S.future_obligations(seq, 0, D)
        nxt = S.reservation_of(seq[0], D)

        def dry(external):
            sums = {'unwritten': status['inflight_unwritten_bytes'] + external,
                    'artifacts': [{'stage': s, 'actual_allocated_bytes': v['committed_bytes']} for s, v in status['stages'].items()],
                    'reservations': [r for r in status['reservations'] if r['state'] in ('ACTIVE', 'HELD')]}
            budgets = {s: {'cap_bytes': v['cap_bytes'], 'fixed_overhead_bytes': v['fixed_overhead_bytes']} for s, v in status['stages'].items()}
            return shared_budget.evaluate(sums, {'reserve_free_bytes': status['reserve_free_bytes'], 'budgets': budgets},
                                          free, {'autobot_h5': future['total']}, {'autobot_h5': nxt})
        gate = {'first_batch': seq[0]['batch_id'], 'free': free, 'production_inflight': status['inflight_unwritten_bytes'],
                'next_reservation': nxt, 'future_obligations': future['total'],
                'configured_external': dry(template['external_inflight_bytes']),
                'fresh_isolation_external': dry(total)}
    check('four_gates_dry_run', gate is not None and gate['configured_external']['passed'] is True,
          passed=gate and gate['configured_external']['passed'])
    return {'all_pass': not stop, 'stop_reasons': stop, 'checks': checks, 'four_gate_dry_run': gate,
            'loginctl': one('loginctl'), 'identity': one('identity'), 'ledger_stages': status.get('stages'),
            'ledger_free_seen_by_scheduler': status.get('current_free_bytes')}, \
        {'file_sha256': {p: r.get('sha256') for p, r in file_lists.items()}}


def main():
    sys.path[:0] = [str(ROOT), str(S0_CODE)]
    import d_parent as D
    import serial_driver as S
    import shared_budget
    rows = [json.loads(l) for l in (HERE / 'stdout.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()]
    payload = json.loads((HERE / 'PAYLOAD.json').read_text(encoding='utf-8'))
    template = json.loads((L72 / 'SERIAL_CONFIG_TEMPLATE_v0_72.json').read_bytes())
    result, bindings = analyze(rows, payload, template, D, S, shared_budget)
    (HERE / 'PREFLIGHT_RESULT.json').write_text(json.dumps(result, indent=1, sort_keys=True, default=str), encoding='utf-8')
    (HERE / 'preflight_bindings.json').write_text(json.dumps(bindings, indent=1, sort_keys=True), encoding='utf-8')
    print(json.dumps({'all_pass': result['all_pass'], 'stop_reasons': result['stop_reasons']}, indent=1))


if __name__ == '__main__':
    main()
