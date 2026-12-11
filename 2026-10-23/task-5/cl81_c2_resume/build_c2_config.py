"""CL v0.81 P2: derive the C-2 resume config from serial_config_v4.json (0fb017ff...) -- DRAFT_NOT_FROZEN, not deployed.

Plan C-2 = train-s02-batch-0002 -> 0003 -> 0004 -> 0005 -> 0001, fixed order; dev-v1 is not in the plan.  dev-v1 is
recorded as what it is (DEV_JUDGEMENT_FAILED + CLOSED_RESIDUAL, residual billed, ruling pending) -- not PASS, not
ACCEPTED, not skipped-as-done.  The old HELD 973eb53b stays untouched.  Changes, all from bound local evidence:
  status            BOUND_FOR_STAGE_B -> DRAFT_NOT_FROZEN
  revision          text of this derivation
  resume.start      train-s02-batch-0009 -> train-s02-batch-0002
  resume.prior_committed  + batches 9-20 (receipt path + SHA, token, task, output root from HANDOFF 9c20b9ec and
                    progress.jsonl.server 074964ee, cross-checked)
  resume.stopped_pending_ruling  (new key) dev-v1: token, task, output root, receipt 49df3b1b, residual tree_state
                    c9257f7b from HANDOFF stop.close_held.residual.tree_state_sha256, billed residual bytes
  c2                (new key) the plan, the exclusions and their meaning, the live items left to the server preflight
  sources           + the files this derivation read
Everything else, incl. sequence (= the driver's fixed ORDER), code_dir / code_sha256 (v4), external_inflight_bytes,
acceptance, is byte-for-byte the same value.  The v4 driver cannot run this config unchanged (see C2_LAUNCH_NOTES_DRAFT).
Writes SERIAL_CONFIG_C2_DRAFT.json and CONFIG_DIFF_C2.json ('xb')."""
import copy
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = Path(r'D:\Codex\2026-10-23\task-5')
BASE = (T5 / r'cl75_driver_v4\stage_b\SERIAL_CONFIG_v4_BOUND.json', '0fb017ff90be8f529b45283915c0c7e8d6a1308428351d98028096a5634d01c3')
HANDOFF = (T5 / r'cl75_driver_v4\HANDOFF.json', '9c20b9ec9fb86a2ade7a9c61d95caa670ce56f8813379220066d82d240d59322')
PROGRESS = (T5 / r'cl75_driver_v4\stage_c\evidence\receipt_reads\progress.jsonl.server',
            '074964ee202192bac5ab7e54b964793cbbdf4e1b7b2f2b250930880c276f72f0')
REPORT = (T5 / r'cl75_driver_v4\SERIAL_RUN_REPORT_v4.md', 'f283ea1c97807757bdb15de85c80415e7c7860d8fea8e6889fc9dd2be388566c')
PLAN = ['train-s02-batch-0002', 'train-s02-batch-0003', 'train-s02-batch-0004', 'train-s02-batch-0005', 'train-s02-batch-0001']
OLD_HELD = '973eb53b534e4845af2ae608751484f2'


def bound(pair):
    raw = pair[0].read_bytes()
    if hashlib.sha256(raw).hexdigest() != pair[1]:
        raise SystemExit('SHA mismatch: %s' % pair[0])
    return raw


def derive():
    base_raw = bound(BASE)
    base = json.loads(base_raw)
    h = json.loads(bound(HANDOFF))
    prog = [json.loads(l) for l in bound(PROGRESS).decode('utf-8').splitlines()]
    bound(REPORT)
    cfg = copy.deepcopy(base)
    seq = {e['batch_id']: e for e in base['sequence']}
    hb = {b['batch_id']: b for b in h['batches']}
    pr = {r['batch_id']: r for r in prog}
    added = []
    for n in range(9, 21):
        bid = 'train-s02-batch-%04d' % n
        b, p, e = hb[bid], pr[bid], seq[bid]
        if not (b['status_label'] == 'PASS + COMMITTED' and p['status'] == 'COMMITTED' and p['token'] == b['token']
                and p['receipt_sha256'] == b['receipt_sha256'] and p['tree_state_sha256'] == b['tree_state_sha256']
                and p['committed_bytes'] == b['committed_bytes']):
            raise SystemExit('HANDOFF / progress disagree for ' + bid)
        added.append({'batch_id': bid, 'output_root': e['output_root'],
                      'receipt': {'path': p['receipt_path'], 'sha256': b['receipt_sha256']},
                      'task_id': e['task_id'], 'token': b['token']})
    cfg['resume']['prior_committed'] = base['resume']['prior_committed'] + added
    cfg['resume']['start'] = PLAN[0]
    stop = h['stop']
    d = pr['dev-v1']
    if not (stop['batch_id'] == 'dev-v1' and d['token'] == stop['ledger_row']['token'] and d['receipt_sha256'] == stop['receipt_sha256']):
        raise SystemExit('dev-v1 HANDOFF / progress disagree')
    cfg['resume']['stopped_pending_ruling'] = [{
        'batch_id': 'dev-v1', 'token': stop['ledger_row']['token'], 'task_id': stop['ledger_row']['task_id'],
        'output_root': stop['ledger_row']['output_root'],
        'receipt': {'path': d['receipt_path'], 'sha256': stop['receipt_sha256']},
        'outcome': stop['status_label'], 'ledger_state': stop['ledger_state'],
        'expected_tree_state_sha256': stop['close_held']['residual']['tree_state_sha256'],
        'tree_state_source': 'HANDOFF stop.close_held.residual.tree_state_sha256 (batches[].tree_state_sha256 is null)',
        'committed_residual_bytes': stop['close_held']['committed_residual_bytes'],
        'meaning': 'stopped at the dev judgement; not PASS, not ACCEPTED, not counted as done; residual stays billed; '
                   'the 783 missing ego await a ruling; C-2 neither depends on nor settles it'}]
    cfg['status'] = 'DRAFT_NOT_FROZEN'
    cfg['revision'] = ('CL v0.81 P2 C-2 resume draft derived from serial_config_v4.json %s; driver v4 cannot run it '
                       'unchanged (resume start / prior-batch coverage), see C2_LAUNCH_NOTES_DRAFT.md' % BASE[1])
    cfg['c2'] = {
        'status': 'DRAFT_NOT_FROZEN', 'plan': PLAN, 'start': PLAN[0], 'through': PLAN[-1],
        'order_source': 'serial_driver v4 ORDER (L43-L44): batches 2-5 then 1 follow dev-v1; argv start/through select '
                        'ORDER[index(start)..index(through)] (L1157-L1161, L1173, L1180)',
        'not_in_plan': {'dev-v1': 'stopped pending ruling (resume.stopped_pending_ruling); residual billed'},
        'untouched': {'old_held_token': OLD_HELD, 'note': 'old 1 GiB HELD of the batch-1 sample gate stays HELD'},
        'live_items_left_to_server_preflight': [
            'statvfs free of project_root', 'RPC status (all stages, reservations, inflight, reserve_free_bytes)',
            'isolation ledgers fresh ACTIVE+HELD total (immutable=1) -> external = max(configured, fresh)',
            'product dirs of batches 2-5 and 1 absent; no COMMITTED receipt for them',
            'control dir listing after stage C', 'code dir 15 files unchanged'],
        'derived_from': {'path': 'serial_config_v4.json', 'sha256': BASE[1]}}
    cfg['sources'] = dict(base['sources'], **{'serial_config_v4.json (C-2 base)': BASE[1], 'HANDOFF.json (cl75 stage C)': HANDOFF[1],
                                              'progress.jsonl (server copy)': PROGRESS[1], 'SERIAL_RUN_REPORT_v4.md': REPORT[1]})
    return base, cfg


def key_diff(old, new, path=''):
    rows = []
    if isinstance(old, dict) and isinstance(new, dict):
        for k in sorted(set(old) | set(new)):
            p = '%s.%s' % (path, k) if path else k
            if k not in old:
                rows.append({'key': p, 'change': 'added', 'new': new[k]})
            elif k not in new:
                rows.append({'key': p, 'change': 'removed', 'old': old[k]})
            elif old[k] != new[k]:
                rows += key_diff(old[k], new[k], p)
    elif isinstance(old, list) and isinstance(new, list) and len(new) > len(old) and new[:len(old)] == old:
        rows.append({'key': path, 'change': 'appended', 'old_len': len(old), 'new_len': len(new), 'appended': new[len(old):]})
    else:
        rows.append({'key': path, 'change': 'changed', 'old': old, 'new': new})
    return rows


def main():
    base, cfg = derive()
    raw = json.dumps(cfg, sort_keys=True, indent=1, ensure_ascii=False).encode('utf-8')
    rows = key_diff(base, cfg)
    top_same = sorted(k for k in base if k in cfg and base[k] == cfg[k])
    diff = {'schema': 'cl81-config-diff-v1', 'status': 'DRAFT_NOT_FROZEN', 'old_sha256': BASE[1],
            'new_sha256': hashlib.sha256(raw).hexdigest(), 'changes': rows,
            'top_level_unchanged': top_same, 'top_level_unchanged_count': len(top_same),
            'sequence_unchanged': base['sequence'] == cfg['sequence'],
            'code_sha256_unchanged': base['code_sha256'] == cfg['code_sha256']}
    with open(HERE / 'SERIAL_CONFIG_C2_DRAFT.json', 'xb') as h:
        h.write(raw)
    draw = json.dumps(diff, sort_keys=True, indent=1, ensure_ascii=False).encode('utf-8')
    with open(HERE / 'CONFIG_DIFF_C2.json', 'xb') as h:
        h.write(draw)
    print(json.dumps({'config_sha256': diff['new_sha256'], 'diff_sha256': hashlib.sha256(draw).hexdigest(),
                      'changed_keys': [r['key'] for r in rows], 'top_level_unchanged_count': len(top_same)}, indent=1))


if __name__ == '__main__':
    main()
