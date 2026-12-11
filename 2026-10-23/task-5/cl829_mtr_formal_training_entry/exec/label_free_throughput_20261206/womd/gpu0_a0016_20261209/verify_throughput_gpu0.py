"""CL829 WOMD throughput acceptance checks (CPU, after card handback; also on the CPU dry-check outputs).

One function per acceptance-plan row. Each prints observed and expected values. With --negative, each
applicable row is run once more on an in-memory copy with exactly one field changed, and must fail.
Reads only: the throughput output dir, the input dir (INPUT.json, SELECTION.json, POPULATION.jsonl,
BUILD_RECEIPT.json and the input shards' zip member names), the bound run config, the native run's
run_end_record and checkpoint (T1a), and the wrapper's handback record (T4/X2). Writes one record (--record).

usage: python -B verify_throughput.py --mode {real,synthetic,format-check} --out DIR [--inputs DIR]
       --run-config PATH --run-config-sha256 HEX [--handback FILE] --record NEW_FILE [--negative]
"""
import argparse
import copy
import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
CODE = HERE.parent
WORK = CODE / 'cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work'
for _p in (CODE / 'cl722_mtr_trial_dispatch', WORK, CODE / 'cl131_post_seed2_tools/tools'):
    sys.path.insert(0, str(_p))

import numpy as np  # noqa: E402

import editor  # noqa: E402
import entry  # noqa: E402

# Expected values and their origins (acceptance plan, column "origin")
EXPECT_CONFIG_SHA = 'efdd98f83af87e7253b69a13630ef39fe98d30afc99f5137bb6b4b13d6fb9548'  # TARGET_NAS_PARSE_RECEIPT.json jobs[0].config.sha256
EXPECT_WINDOWS_SHA = 'cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f'  # supp06_womd_eval_history_241.py WINDOWS constant
EXPECT_EPOCH = 40                     # dispatch section 3: completed epoch 40 of seed 20261006
EXPECT_STOP_NEW = 2400.0              # dispatch section 2: no new batch after minute 40
EXPECT_BUDGET = 2700.0                # dispatch section 2: 45-minute total card time
EXPECT_TIMEOUT = 2640.0               # wrapper: timeout -k 50 2640 (2640 + 50 < 2700)
EXPECT_GPU_UUID = 'GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'  # run config required_process_env CUDA_VISIBLE_DEVICES
DRIVER_PID = '1693931'                # owner ruling 12-06 17:18: never signalled
K = 31
NOISE = {'n1': (1, 0), 'n1b': (3, 0), 'n2': (2, 1)}  # experiment number, registered amp_idx for this run


def sha_file(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 22), b''):
            digest.update(block)
    return digest.hexdigest()


def jload(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def load_segment(seg_dir):
    seg = {'header': jload(seg_dir / 'HEADER.json'),
           'ledger': [json.loads(x) for x in (seg_dir / 'LEDGER.jsonl').read_text(encoding='utf-8').splitlines()],
           'timing': [json.loads(x) for x in (seg_dir / 'TIMING.jsonl').read_text(encoding='utf-8').splitlines()],
           'shards': []}
    for row in seg['ledger']:
        path = seg_dir / row['file']
        with np.load(path, allow_pickle=False) as z:
            side = json.loads(bytes(z['side_json']).decode('utf-8'))
            shard = {'side': side, 'rows': int(z['probs'].shape[0]), 'members': sorted(z.files),
                     'sha256': sha_file(path)}
            for k in ('a_type', 'o_slot', 'i_index'):
                if k in z.files:
                    shard[k] = z[k].tolist()
        seg['shards'].append(shard)
    return seg


def load_context(a):
    ctx = {'mode': a.mode, 'out': Path(a.out)}
    raw = Path(a.run_config).read_bytes()
    ctx['config_sha_observed'] = hashlib.sha256(raw).hexdigest()
    ctx['config'] = json.loads(raw)
    if a.mode == 'format-check':
        ctx['identity'] = jload(ctx['out'] / 'FORMAT_CHECK.json')
        return ctx
    ctx['identity'] = jload(ctx['out'] / 'RUN_IDENTITY.json')
    ctx['throughput'] = jload(ctx['out'] / 'THROUGHPUT.json')
    inputs = Path(a.inputs)
    ctx['manifest'] = jload(inputs / 'INPUT.json')
    ctx['selection'] = jload(inputs / 'SELECTION.json')
    ctx['build'] = jload(inputs / 'BUILD_RECEIPT.json')
    ctx['population'] = {r['window_id']: r for r in
                         (json.loads(x) for x in (inputs / 'POPULATION.jsonl').read_text(encoding='utf-8').splitlines())}
    ctx['input_members'] = {}
    ctx['input_sha'] = {}
    for item in ctx['manifest']['windows']:
        path = inputs / item['file']
        with zipfile.ZipFile(path) as zf:
            ctx['input_members'][item['meta']['window_id']] = sorted(zf.namelist())
        ctx['input_sha'][item['meta']['window_id']] = sha_file(path)
    ctx['segments'] = {}
    for s in ctx['throughput']['segments']:
        if (ctx['out'] / s['segment']).is_dir():
            ctx['segments'][s['segment']] = load_segment(ctx['out'] / s['segment'])
    if a.handback:
        ctx['handback'] = Path(a.handback).read_text(encoding='utf-8')
    return ctx


def batches_of(n, size):
    full, tail = divmod(n, size)
    return [size] * full + ([tail] if tail else [])


def result(ok, observed, expected):
    return {'pass': bool(ok), 'observed': observed, 'expected': expected}


# ---------------------------------------------------------------- rows

def row_T1a(ctx):
    """Correct weights: the epoch-40 checkpoint of a0016 (format-check: the selected completed epoch)."""
    ck = ctx['identity']['checkpoint']
    observed = {'epoch': ck['epoch'], 'chain_epochs': ck['chain_epochs'], 'checkpoint_sha256': ck['checkpoint_sha256'],
                'config_sha256': ctx['identity']['run_config']['sha256'], 'config_sha_on_disk': ctx['config_sha_observed'],
                'tensor_digests_equal_receipt': ctx['identity']['model']['tensor_digests_equal_receipt']}
    if ctx.get('_ckpt_sha') is None:
        ctx['_ckpt_sha'] = sha_file(ck['checkpoint_path'])
    observed['file_sha_recomputed'] = ctx['_ckpt_sha']
    ok = (observed['config_sha256'] == EXPECT_CONFIG_SHA == observed['config_sha_on_disk']
          and observed['file_sha_recomputed'] == ck['checkpoint_sha256'] and observed['tensor_digests_equal_receipt'] is True
          and ck['epoch'] in ck['chain_epochs'] and ck['chain_epochs'] == list(range(1, len(ck['chain_epochs']) + 1)))
    expected = {'config_sha256': EXPECT_CONFIG_SHA, 'file_sha_recomputed': 'equal to checkpoint_sha256', 'chain': 'epochs 1..k'}
    if ctx['mode'] == 'real':
        if ctx.get('_end') is None:
            ctx['_end'] = jload(Path(ck['run_dir']) / 'run_end_record.json')
        end = ctx['_end']
        observed['run_end_record'] = {k: end[k] for k in ('terminal_state', 'completed_epochs', 'target_epochs', 'run_identity')}
        observed['run_end_last_complete'] = end['last_complete_checkpoint']
        formal_model = ctx['segments']['formal']['header']['model'] if 'formal' in ctx['segments'] else {}
        ok = ok and (ck['epoch'] == EXPECT_EPOCH and ck['chain_epochs'] == list(range(1, 41)) and end['terminal_state'] == 'finished'
                     and end['completed_epochs'] == 40 and end['last_complete_checkpoint']['epoch'] == 40
                     and end['last_complete_checkpoint']['checkpoint_sha256'] == ck['checkpoint_sha256']
                     and formal_model.get('checkpoint_sha256') == ck['checkpoint_sha256'])
        expected.update(epoch=40, terminal_state='finished', completed_epochs=40, ledger_header_checkpoint='equal')
    return result(ok, observed, expected)


def row_T1b(ctx):
    """Model built through the training route with the bound sources, strict load, FP32, training matmul precision."""
    fields = ctx['config']['fields']
    bound = fields['bound_source_sha256']['value']
    m = ctx['identity']['model']
    if ctx['mode'] == 'synthetic':
        ok = m['nms_source_sha256'] == bound['unitraj/models/mtr/motion_utils.py']
        return result(ok, {'nms_source_sha256': m['nms_source_sha256'], 'scope': 'synthetic stand-in: NMS source only'},
                      {'nms_source_sha256': bound['unitraj/models/mtr/motion_utils.py']})
    observed = {k: m.get(k) for k in ('strict_load', 'parameter_dtypes', 'float32_matmul_precision', 'deterministic', 'benchmark',
                                       'mtr_source_sha256', 'nms_source_sha256', 'bound_sources', 'num_future_frames')}
    observed['anchors_sha256'] = m['anchors']['sha256']
    expected = {'strict_load': True, 'parameter_dtypes': ['torch.float32'],
                'float32_matmul_precision': fields['float32_matmul_precision']['value'],
                'deterministic': fields['deterministic']['value'], 'benchmark': fields['benchmark']['value'],
                'mtr_source_sha256': bound['unitraj/models/mtr/MTR.py'], 'nms_source_sha256': bound['unitraj/models/mtr/motion_utils.py'],
                'bound_sources': len(bound), 'num_future_frames': 60, 'anchors_sha256': ctx['config']['mtr']['anchors']['sha256']}
    return result(observed == expected, observed, expected)


def row_T1c(ctx):
    """Label-free inputs: history/map members only, registered window list, S4(b) future independence (real)."""
    allowed = sorted(f + '.npy' for f in entry.INPUT_FIELDS)
    bad = {w: m for w, m in ctx['input_members'].items() if m != allowed}
    sha_bad = [i['meta']['window_id'] for i in ctx['manifest']['windows'] if ctx['input_sha'][i['meta']['window_id']] != i['sha256']]
    observed = {'windows': len(ctx['input_members']), 'member_set_mismatch': len(bad), 'sha_mismatch': len(sha_bad),
                'windows_jsonl_sha256': ctx['build']['windows_jsonl_sha256']}
    ok = not bad and not sha_bad and observed['windows_jsonl_sha256'] == EXPECT_WINDOWS_SHA
    expected = {'member_set': allowed, 'member_set_mismatch': 0, 'sha_mismatch': 0, 'windows_jsonl_sha256': EXPECT_WINDOWS_SHA}
    if ctx['mode'] == 'real':
        observed['s4b'] = ctx['identity']['s4b']
        ok = ok and ctx['identity']['s4b']['verdict'] == 'pass'
        expected['s4b_verdict'] = 'pass'
    if bad:
        observed['first_mismatch'] = next(iter(bad.items()))
    return result(ok, observed, expected)


def _selection(ctx):
    return {s['window_id']: s for s in ctx['selection']['windows']}


def _action_arrays(shard):
    side = shard['side']
    acts = editor.enumerate_actions(side['slot_ids'], side['cand_ids'])
    return ([a[0] for a in acts], [a[1] for a in acts], [a[2] for a in acts])


def _ledger_row(ctx, name, size):
    seg = ctx['segments'].get(name)
    if seg is None:
        return result(False, {'segment': 'absent'}, {'segment': 'present'})
    sel = _selection(ctx)
    problems = []
    for shard in seg['shards']:
        side = shard['side']
        s = sel[side['window_id']]
        want = s['formal_batches'] if size == 128 else [1] * s['n_actions']
        if side['batches'] != want:
            problems.append((side['window_id'], 'batches', side['batches'][:3], want[:3]))
        if side['n_actions'] != s['n_actions'] or shard['rows'] != s['n_actions']:
            problems.append((side['window_id'], 'n_actions', side['n_actions'], s['n_actions']))
        if (shard['a_type'], shard['o_slot'], shard['i_index']) != tuple(_action_arrays(shard)):
            problems.append((side['window_id'], 'action order'))
        if side['packing'] != name:
            problems.append((side['window_id'], 'packing', side['packing']))
    readback = ctx.get('_readback_' + name)
    if readback is None:
        try:
            rb = entry.readback(ctx['out'] / name)
            readback = {'ok': True, 'windows': len(rb['windows']), 'labels_read': rb['labels_read']}
        except Exception as exc:  # the readback's own refusal is the observation
            readback = {'ok': False, 'error': repr(exc)}
        ctx['_readback_' + name] = readback
    ok = not problems and readback['ok'] and readback.get('windows') == len(seg['shards']) and len(seg['shards']) > 0
    return result(ok, {'windows': len(seg['shards']), 'problems': problems[:5], 'n_problems': len(problems), 'readback': readback},
                  {'batches': '[128]*q + real tail' if size == 128 else 'all 1', 'action order': 'editor.enumerate_actions',
                   'readback': 'entry.readback ok, one summary per saved window', 'windows': '>0'})


def row_T2a(ctx):
    return _ledger_row(ctx, 'formal', 128)


def row_T2b(ctx):
    return _ledger_row(ctx, 'certificate', 1)


def row_T2c(ctx):
    sel = _selection(ctx)
    problems, counts = [], {}
    for name, (exp, amp_idx) in NOISE.items():
        seg = ctx['segments'].get(name)
        if seg is None:
            problems.append((name, 'segment absent'))
            continue
        counts[name] = len(seg['shards'])
        for shard in seg['shards']:
            side = shard['side']
            s = sel[side['window_id']]
            want_rows = s['n1_tries'] if name in ('n1', 'n1b') else s['n_actions']
            if side['n_rows'] != want_rows or shard['rows'] != want_rows:
                problems.append((name, side['window_id'], 'rows', side['n_rows'], want_rows))
            if side['batches'] != batches_of(want_rows, 128):
                problems.append((name, side['window_id'], 'batches'))
            if side['stream'] != [20261117, exp, amp_idx, s['noise_window_index']]:
                problems.append((name, side['window_id'], 'stream', side['stream']))
            if name in ('n1', 'n1b') and (s['L_mtr'] == 0 or side['L'] != s['L_mtr']):
                problems.append((name, side['window_id'], 'L', side['L'], s['L_mtr']))
            if name == 'n2' and (shard['a_type'], shard['o_slot'], shard['i_index']) != tuple(_action_arrays_from_sel(ctx, side['window_id'])):
                problems.append((name, side['window_id'], 'action order'))
    checks = ctx['identity']['construction_checks']
    cc = {k: v['pass'] for k, v in checks.items()}
    ok = not problems and cc == {'n1': True, 'n1b': True, 'n2': True} and all(counts.get(k, 0) > 0 for k in NOISE)
    return result(ok, {'windows': counts, 'problems': problems[:5], 'n_problems': len(problems), 'construction_checks': cc},
                  {'rows': 'n1/n1b 31*L, n2 full ledger', 'batches': '[128]*q + tail', 'stream': '[20261117, exp, amp_idx, window_idx]',
                   'amp_idx': {'n1': 0, 'n1b': 0, 'n2': 1}, 'construction_checks': 'all pass', 'windows': '>0 each'})


def _action_arrays_from_sel(ctx, wid):
    meta = next(i['meta'] for i in ctx['manifest']['windows'] if i['meta']['window_id'] == wid)
    acts = editor.enumerate_actions(meta['slot_ids'], meta['cand_ids'])
    return ([a[0] for a in acts], [a[1] for a in acts], [a[2] for a in acts])


def row_T3(ctx):
    """Count unit = saved input rows; wall includes load, edit, forward and write; r recomputes."""
    problems, obs = [], {}
    for s in ctx['throughput']['segments']:
        name = s['segment']
        seg = ctx['segments'].get(name)
        if seg is None:
            continue
        ledger_rows = sum(r['n_actions'] for r in seg['ledger'])
        timing_rows = sum(r['rows'] for r in seg['timing'])
        shard_rows = sum(x['rows'] for x in seg['shards'])
        sha_bad = sum(1 for r, x in zip(seg['ledger'], seg['shards']) if r['sha256'] != x['sha256'])
        wall = s['end_s'] - s['start_s']
        parts = sum(r['load_s'] + r['edit_s'] + r['forward_s'] + r['write_s'] for r in seg['timing'])
        r_re = ledger_rows / wall if ledger_rows else None
        obs[name] = {'saved_rows': s['saved_rows'], 'ledger_rows': ledger_rows, 'timing_rows': timing_rows, 'shard_rows': shard_rows,
                     'shard_sha_mismatch': sha_bad, 'wall_seconds': wall, 'timed_parts_seconds': parts,
                     'r_reported': s['rows_per_second'], 'r_recomputed': r_re}
        if not (s['saved_rows'] == ledger_rows == timing_rows == shard_rows) or sha_bad or parts > wall:
            problems.append(name)
        if (r_re is None) != (s['rows_per_second'] is None) or (r_re is not None and abs(r_re - s['rows_per_second']) > 1e-9 * r_re):
            problems.append(name + ':r')
    return result(not problems and bool(obs), {'segments': obs, 'problems': problems},
                  {'saved_rows': 'equal to LEDGER, TIMING and shard row counts', 'shard sha': 'equal to LEDGER',
                   'timed parts': '<= segment wall', 'r': 'saved_rows / (end_s - start_s)'})


def _handback(ctx):
    lines = ctx['handback'].splitlines()
    kv = {}
    apps = []
    for line in lines:
        if line.startswith('HB_APP '):
            apps.append(line.split()[1:])
        elif line.startswith('HB_') and '=' in line:
            k, v = line.split('=', 1)
            kv[k] = v.strip()
    return kv, apps


def row_T4(ctx):
    kv, apps = _handback(ctx)
    t = ctx['throughput']
    # HB_APP <pid> <gpu_uuid> <used_mib> <ours>: ours = yes when the process is in the measurement session (SID)
    leftover = [a for a in apps if len(a) >= 4 and a[1] == EXPECT_GPU_UUID and a[3] == 'yes']
    total = float(kv['HB_END_EPOCH']) - float(kv['HB_START_EPOCH'])
    late = [s['segment'] for s in t['segments'] if 'start_s' in s and s['start_s'] >= EXPECT_STOP_NEW]
    observed = {'total_card_seconds': total, 'stop_new_at_s': t['stop_new_at_s'], 'gpu_process_end_s': t['gpu_process_end_s'],
                'exit_code': kv.get('HB_EXIT'), 'our_processes_on_gpu_after_exit': leftover, 'segments_started_after_stop': late,
                'post_exit_gpu0_apps': [a for a in apps if len(a) >= 2 and a[1] == EXPECT_GPU_UUID]}
    ok = (total <= EXPECT_BUDGET and t['stop_new_at_s'] == EXPECT_STOP_NEW and t['gpu_process_end_s'] <= EXPECT_TIMEOUT
          and not leftover and not late and kv.get('HB_EXIT') == '0')
    return result(ok, observed, {'total_card_seconds': '<= 2700', 'stop_new_at_s': 2400, 'gpu_process_end_s': '<= 2640',
                                 'exit_code': '0', 'our_processes_on_gpu_after_exit': []})


def row_X1(ctx):
    """Every saved window's MTR natives matched exactly one label-free cache row (physical identity)."""
    bad = []
    for s in ctx['selection']['windows']:
        p = ctx['population'][s['window_id']]
        if 'failure' in p or p['match_unique'] != p['mtr_n_valid'] or p['match_zero'] or p['match_multi']:
            bad.append(s['window_id'])
    b = ctx['build']
    observed = {'prefix_windows': len(ctx['selection']['windows']), 'prefix_windows_not_uniquely_matched': len(bad),
                'population_windows_failed': b['windows_failed'], 'failure_reasons': b['failure_reasons'],
                'mtr_actions_formula_all_windows': b['mtr_actions_formula_all_windows'],
                'mtr_actions_matched_windows': b['mtr_actions_matched_windows'], 'documented_actions': b['documented_actions']}
    return result(not bad, observed, {'prefix_windows_not_uniquely_matched': 0,
                                      'count vs 3,150,786': 'reported, not a gate (dispatch section 5)'})


def row_X2(ctx):
    """Queue non-interference: launched only when GPU0 had no compute process, by the inner script whose bytes the plan binds
    (its text travelled inside the ssh_log request, which refuses any signal word)."""
    kv, _ = _handback(ctx)
    observed = {'gpu0_occupied_at_launch': kv.get('HB_GPU0_OCCUPIED_AT_LAUNCH'), 'inner_script_sha256': kv.get('HB_INNER_SHA256')}
    expected = {'gpu0_occupied_at_launch': 'no', 'inner_script_sha256': ctx['inner_sha256']}
    return result(observed == expected, observed, expected)


ROWS = {'T1a': row_T1a, 'T1b': row_T1b, 'T1c': row_T1c, 'T2a': row_T2a, 'T2b': row_T2b, 'T2c': row_T2c,
        'T3': row_T3, 'T4': row_T4, 'X1': row_X1, 'X2': row_X2}
APPLICABLE = {'real': list(ROWS), 'synthetic': ['T1b', 'T1c', 'T2a', 'T2b', 'T2c', 'T3', 'X1'],
              'format-check': ['T1a', 'T1b']}


def flip(hexstr):
    return hexstr[:-1] + ('0' if hexstr[-1] != '0' else '1')


def mutate(ctx, row):
    """Exactly one field changed per row."""
    c = copy.deepcopy({k: v for k, v in ctx.items() if not k.startswith('_')})
    c.update({k: v for k, v in ctx.items() if k.startswith('_readback')})
    if row == 'T1a':
        c['identity']['checkpoint']['checkpoint_sha256'] = flip(c['identity']['checkpoint']['checkpoint_sha256'])
        c['_ckpt_sha'] = ctx.get('_ckpt_sha')
        if '_end' in ctx:
            c['_end'] = ctx['_end']
        what = 'identity.checkpoint.checkpoint_sha256 last hex digit changed'
    elif row == 'T1b':
        c['identity']['model']['nms_source_sha256'] = flip(c['identity']['model']['nms_source_sha256'])
        what = 'identity.model.nms_source_sha256 last hex digit changed'
    elif row == 'T1c':
        w = next(iter(c['input_members']))
        c['input_members'][w] = sorted(c['input_members'][w] + ['obj_trajs_future_state.npy'])
        what = 'first input shard member list gains obj_trajs_future_state.npy'
    elif row in ('T2a', 'T2b'):
        name = 'formal' if row == 'T2a' else 'certificate'
        c['segments'][name]['shards'][0]['side']['batches'][-1] += 1
        what = '%s first shard side.batches[-1] + 1' % name
    elif row == 'T2c':
        c['segments']['n1']['shards'][0]['side']['stream'][2] = 1
        what = 'n1 first shard side.stream amp_idx 0 -> 1'
    elif row == 'T3':
        c['throughput']['segments'][0]['saved_rows'] += 1
        what = 'THROUGHPUT segments[0].saved_rows + 1'
    elif row == 'T4':
        c['handback'] += '\nHB_APP 999999 %s 1000 yes\n' % EXPECT_GPU_UUID
        what = 'handback gains one GPU1 compute app line marked as ours'
    elif row == 'X1':
        w = c['selection']['windows'][0]['window_id']
        c['population'][w]['match_multi'] = 1
        what = 'POPULATION first prefix window match_multi 0 -> 1'
    elif row == 'X2':
        c['handback'] = c['handback'].replace('HB_GPU0_OCCUPIED_AT_LAUNCH=no', 'HB_GPU0_OCCUPIED_AT_LAUNCH=yes')
        what = 'HB_GPU0_OCCUPIED_AT_LAUNCH no -> yes'
    return c, what


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--mode', choices=('real', 'synthetic', 'format-check'), required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--inputs')
    ap.add_argument('--run-config', required=True)
    ap.add_argument('--run-config-sha256', required=True)
    ap.add_argument('--handback')
    ap.add_argument('--inner-sha256', help='real mode: SHA-256 of the inner measurement script as bound by the plan')
    ap.add_argument('--record', required=True)
    ap.add_argument('--negative', action='store_true')
    a = ap.parse_args()
    record = Path(a.record)
    if record.exists():
        raise SystemExit('record exists')
    ctx = load_context(a)
    ctx['inner_sha256'] = a.inner_sha256
    if ctx['config_sha_observed'] != a.run_config_sha256:
        raise SystemExit('run config SHA differs from the argument')
    report = {'mode': a.mode, 'verifier_sha256': sha_file(Path(__file__)), 'rows': {}, 'negative': {}}
    for name in APPLICABLE[a.mode]:
        res = ROWS[name](ctx)
        report['rows'][name] = res
        print('ROW', name, 'PASS' if res['pass'] else 'FAIL', 'observed=' + json.dumps(res['observed'], sort_keys=True, default=str),
              'expected=' + json.dumps(res['expected'], sort_keys=True, default=str), flush=True)
        if a.negative:
            bad, what = mutate(ctx, name)
            neg = ROWS[name](bad)
            report['negative'][name] = {'mutation': what, 'check_failed_as_required': not neg['pass']}
            print('NEG', name, 'FAILED-AS-REQUIRED' if not neg['pass'] else 'DID-NOT-FAIL', what, flush=True)
    report['all_rows_pass'] = all(r['pass'] for r in report['rows'].values())
    report['all_negatives_fail'] = all(v['check_failed_as_required'] for v in report['negative'].values()) if a.negative else None
    record.write_text(json.dumps(report, indent=1, sort_keys=True, default=str) + '\n', encoding='utf-8')
    print('VERIFY_SUMMARY', json.dumps({'all_rows_pass': report['all_rows_pass'], 'all_negatives_fail': report['all_negatives_fail']}), flush=True)


if __name__ == '__main__':
    main()
