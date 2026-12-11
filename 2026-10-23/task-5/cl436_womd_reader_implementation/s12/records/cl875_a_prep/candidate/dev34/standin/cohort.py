"""Synthetic cohorts in the exact formal on-disk formats (spec "Stand-in end-to-end run", line 462; Port:75-91).

Writes, under <root>:
  formal/cache/{WINDOWS.jsonl, meta/*.json, npz/*.npz}        CL250 cache layout (history only, future_zero)
  formal/stage0/windows.jsonl, formal/EXCLUDED_INPUT_WINDOWS.jsonl
  formal/cl279_port/{FOLDS_WOMD.csv, FEATURES_WOMD_HISTORY.csv, FEATURES_WOMD_S0_s<seed>.csv}
  formal/ledger_<seed>/{INDEX.json, HEADER.json, ACTION_IDENTITIES.jsonl, w/*.npz}   original ledgers (+order, full_s0)
  truth/STANDIN_TRUTH.npz                                         synthetic provider source (outside the formal tree)
Shared futures follow the CL279 stand-in: last-two-valid CV (cl247_core.cv_pred) + (a t + b t^2/2, c t^2/2), a, b, c ~
N(0, 0.4 / 0.15 / 0.3) from PCG64(SeedSequence([20261118, 279, stored_index])). Validity masks are explicit.
No factual claim comes from these values.
"""
import csv
import hashlib
import io
import json
import os

import numpy as np

SEEDS = (20261006, 20261007, 20261008)
CONTROL_NAMES = ('native_input', 'repeat_forward', 'write_back', 'slot_identity')
GATE_NAMES = ('ROSTER', 'P', 'T', 'U', 'K', 'R', 'V', 'pseudo_reference_array', 'positive_seal', 'code_pin')
T = np.arange(1, 31, dtype=float) / 10
REGISTERED_CKPT = {20261006: '6857f4393a3c3301e41baed28f105e649e34d89e7ce7b8bc362d8809613fe567',
                   20261007: '980bb3dc41051df222b9a5234807eb039e18cac84e6d9aecc5d87e169f7cb67d',
                   20261008: '240f55a9597592490e21ed548f21d09f71cc95c390746cc15467f2db9bb7b5a5'}


def hx(label):
    """Deterministic 64-hex stand-in digest for an identity that is not a file here."""
    return hashlib.sha256(('cl436-standin|' + label).encode('utf-8')).hexdigest()


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def put(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'xb') as f:
        f.write(data)
    return sha(data)


def npz_bytes(arrays):
    buf = io.BytesIO()
    np.savez(buf, **arrays)
    return buf.getvalue()


def csv_bytes(columns, rows):
    buf = io.StringIO(newline='')
    w = csv.writer(buf, lineterminator='\n')
    w.writerow(columns)
    w.writerows(rows)
    return buf.getvalue().encode('utf-8')


CELLS = ['P3=%s' % p for p in ('static', 'mid', 'high')] + \
        ['P3=%s|a0=%s' % (p, a) for p in ('static', 'mid', 'high') for a in ('dec', 'flat', 'acc')]


def make_cl429(root, rng, small_cell='P3=static|a0=acc', empty_cell='P3=mid|a0=dec', t_high=None):
    """Synthetic CL429 tables in the real writer's schema (cl429_tables.py:116-194; cl254 mean_median): own seed,
    upstream RECORDS digest, record counts, P3 cells summing to the records, a0 cells inside them (some records in no a0
    cell), an empty cell ({'n': 0} only) and a small cell (count and mean, small_cell flag, no median / HSM)."""
    names = {}
    up = sha(b'synthetic-records')
    p3 = {'static': 5118, 'mid': 12268, 'high': 19468}                # registered: 36,854 / 31,736 moving / 19,468
    a0 = {}
    for p, nrec in p3.items():
        k = [int(nrec * 0.3), int(nrec * 0.3), int(nrec * 0.3)]                # 10% of records: a0 not estimable
        a0.update({'P3=%s|a0=%s' % (p, a): k[i] for i, a in enumerate(('dec', 'flat', 'acc'))})
    a0[small_cell], a0[empty_cell] = 4, 0
    counts = dict({'P3=%s' % p: v for p, v in p3.items()}, **a0)
    n_records = sum(p3.values())
    layer = [3173 + d for d in (-40, -20, -10, 0, 5, 10, 15, 20, 25, 1)]   # unequal, sum 31,736 = mid + high
    assert sum(layer) == p3['mid'] + p3['high']
    # u is the CV error (seed independent): cv_e = -u from the same array (cl429_tables.py:186-189)
    ustat = {c: {tk: (float(rng.normal(-0.1, 0.3)), float(rng.normal(-0.1, 0.3)), float(rng.normal(-0.1, 0.3)))
                 for tk in ('t10', 't20', 't30')} for c in CELLS}
    for seed in SEEDS:
        cuts = np.linspace(0.6, 9.0, 9)
        values = 0.05 * rng.standard_normal((10, 30, 2))
        b = npz_bytes({'cuts': cuts, 'values': values})
        names['C_TRAIN_%d.npz' % seed] = put(os.path.join(root, 'C_TRAIN_%d.npz' % seed), b)
        meta = {'seed': seed, 'input_sha256': up, 'n_records': n_records, 'n_fast': sum(layer), 'minimum_speed': 0.5,
                'cuts': [float(c) for c in cuts], 'cuts_repr': [repr(float(c)) for c in cuts], 'layer_counts': layer,
                'error_field': 'e_%d' % seed, 'rule': 'synthetic', 'load': 'CorrectionTable(**numpy.load(...))',
                'file': 'C_TRAIN_%d.npz' % seed}
        names['C_TRAIN_%d_META.json' % seed] = put(os.path.join(root, 'C_TRAIN_%d_META.json' % seed),
                                                   json.dumps(meta).encode('utf-8'))
        t = {'seed': seed, 'input_sha256': up, 'n_records': n_records, 'weighting': 'record-equal', 'component': 'x',
             'times': {'t10': '1 s', 't20': '2 s', 't30': '3 s'},
             'small_cell_rule': 'n <= 4: count and mean only (no median, no HSM), addendum 04 section 7',
             'cells_count': counts}
        for src in ('top1_e', 'mix_e', 'cv_e', 'u'):
            t[src] = {}
            for c in CELLS:
                t[src][c] = {}
                for tk in ('t10', 't20', 't30'):
                    nn = counts[c]
                    mean, median = float(rng.normal(0.2, 0.3)), float(rng.normal(0.2, 0.3))
                    if src in ('u', 'cv_e'):
                        sign = 1.0 if src == 'u' else -1.0
                        mean, median = sign * ustat[c][tk][0], sign * ustat[c][tk][1]
                    if src == 'top1_e' and c == 'P3=high' and tk == 't30' and t_high is not None:
                        mean = float(t_high[seed])
                    if nn == 0:
                        leaf = {'n': 0}
                    elif nn <= 4:
                        leaf = {'n': nn, 'mean': mean, 'small_cell': True}
                    else:
                        leaf = {'n': nn, 'mean': mean, 'median': median}
                        if src == 'u':
                            leaf['hsm'] = ustat[c][tk][2]
                    t[src][c][tk] = leaf
        names['TABLE_12B_%d.json' % seed] = put(os.path.join(root, 'TABLE_12B_%d.json' % seed),
                                                json.dumps(t).encode('utf-8'))
    lines = ['%s  %s' % (h, k) for k, h in sorted(names.items())] + ['%s  /synthetic/RECORDS.npz' % up]
    lst = put(os.path.join(root, 'TABLES_SHA256SUMS.txt'), ('\n'.join(lines) + '\n').encode('utf-8'))
    return {'dir': root, 'list_sha256': lst, 'records_sha256': up,
            '_counts': {'records': n_records, 'fast_records': sum(layer), 'high_speed_records': p3['high'],
                        'records_sha256': up}}


NOISE_FIELDS = {'N1': ('probs', 'top1', 'traj'), 'N1b': ('probs', 'top1', 'traj'),
                'N2': ('a_type', 'i_index', 'o_slot', 'probs', 'top1', 'traj')}
NOISE_AMPS = {'N1': (0.1, 0.3, 1.0, 3.0), 'N1b': (0.1, 0.3, 1.0, 3.0), 'N2': (0.01, 0.1)}
NOISE_EXP = {'N1': 1, 'N2': 2, 'N1b': 3}


def _jsonl(rows):
    return ''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows).encode('utf-8')


ROW_ORDER = {'N1': 'q ascending', 'N1b': 'q ascending',
             'N2': 'formal main-action order (native, deletions, replacements o outermost)'}
WINDOW_ORDER = 'lexical UTF-8 byte order of scenario_id (w ascending)'
PRODUCER_VERSION = 'cl308-noise-producer-1'
PARTS = [(m, a) for m in ('N1', 'N1b', 'N2') for a in range(len(NOISE_AMPS[m]))]


def common_source(seeds, ledgers, guard_body, root_seed_line='ROOT_SEED = 20261117'):
    """A synthetic cl308_common.py with the real file's top-level seed tables (cl308_common.py:118-140 layout)."""
    led = ',\n'.join("    '%d': {'HEADER.json': '%s', 'INDEX.json': '%s', 'ACTION_IDENTITIES.jsonl': '%s'}" % (
        s, ledgers[str(s)]['header_sha256'], ledgers[str(s)]['index_sha256'], ledgers[str(s)]['identities_sha256'])
        for s in seeds)
    ck = ',\n'.join("    '%d': {'path': '/synthetic/s%d/'\n                         'epoch=100.ckpt',\n"
                    "                'sha256': '%s',\n                'lineage_sha256': '%s'}" % (
                        s, s, REGISTERED_CKPT[s], hx('lineage|%d' % s)) for s in seeds)
    tc = ',\n'.join("    '%d': ('/synthetic/configs/womd-s%d-v2.json',\n                 '%s')" % (s, s, hx('tc|%d' % s))
                    for s in seeds)
    return '\n'.join([
        '"""CL308 common constants (synthetic stand-in of the pinned wave file)."""',
        'import os', 'import sys', '', '',
        'def install_guards():',
        guard_body, '', '',
        "SEEDS = (%s)                            # wave seeds" % ', '.join("'%d'" % s for s in seeds) +
        (',' if len(seeds) == 1 else ''),
        "ALL_SEED_SLOTS = ('20261006', '20261007', '20261008')",
        'LEDGER_SHA = {', led + '}',
        'CHECKPOINT = {', ck + '}',
        'TRAIN_CONFIG = {', tc + '}',
        root_seed_line,
        "EXP = {'N1': 1, 'N2': 2, 'N1b': 3}", ''])


def config_source(seeds, tamper_earlier=False):
    """A synthetic cl308_config.json with the real file's per-seed 'binds' blocks (cl308_config.json:3-88): bound import
    and source digests, the training-configuration path and digest of each seed (as TRAIN_CONFIG of cl308_common.py)."""
    binds = {}
    for s in seeds:
        binds[str(s)] = {'bound_import_sha256': {'torch/serialization.py': hx('imp|torch'),
                                                 'lightning_fabric/utilities/seed.py': hx('imp|seed')},
                         'bound_source_sha256': {'unitraj/train.py': hx('src|train'),
                                                 'unitraj/configs/config.yaml': hx('src|yaml')},
                         'path': '/synthetic/configs/womd-s%d-v2.json' % s, 'sha256': hx('tc|%d' % s)}
    if tamper_earlier:
        binds[str(seeds[1])]['sha256'] = hx('tampered-config-block')
    doc = {'batch_size': 128, 'binds': binds, 'deterministic': True, 'device': 'cuda:0', 'matmul_precision': 'highest',
           'store': 'xy30', 'yaml_shas': {'unitraj/configs/config.yaml': hx('src|yaml')}}
    return json.dumps(doc, indent=1, sort_keys=True) + '\n'


def sandbox_source(ledger_parent, seeds, guard_env=True, unrelated_bind=False):
    """A synthetic sandbox.sh with the real file's per-seed bindings (sandbox.sh:16-21 variables, :31-32 read-only
    binds inside the bwrap argument array). guard_env: the w1r4 environment line (absent in the deploy_s03 version)."""
    s3 = [s for s in seeds if s not in (20261006, 20261007)]
    lines = ['#!/bin/bash',
             '# CL308 confined worker launcher (synthetic stand-in of the pinned sandbox.sh layout).',
             'set -euo pipefail', 'T=/synthetic/cl308', 'MODE="$1"; shift', 'ENVD=/synthetic/env',
             'LEDGER=%s' % ledger_parent, 'TRAIN=/synthetic',
             'CK6=$TRAIN/s20261006/epoch=100.ckpt', 'CK7=$TRAIN/s20261007/epoch=100.ckpt']
    lines += ['CK8=$TRAIN/s20261008/epoch=100.ckpt' for _ in s3]
    lines += ['CF6=$TRAIN/configs/womd-s20261006-v2.json', 'CF7=$TRAIN/configs/womd-s20261007-v2.json']
    lines += ['CF8=$TRAIN/configs/womd-s20261008-v2.json' for _ in s3]
    lines += ['A=(--unshare-all --new-session --die-with-parent --cap-drop ALL --clearenv',
              '   --ro-bind /usr /usr --ro-bind "$ENVD" "$ENVD"',
              '   --ro-bind "$LEDGER/ledger_20261006" "$LEDGER/ledger_20261006" '
              '--ro-bind "$LEDGER/ledger_20261007" "$LEDGER/ledger_20261007"']
    lines += ['   --ro-bind "$LEDGER/ledger_20261008" "$LEDGER/ledger_20261008"' for _ in s3]
    lines += ['   --ro-bind "$CK6" "$CK6" --ro-bind "$CK7" "$CK7" --ro-bind "$CF6" "$CF6" --ro-bind "$CF7" "$CF7"']
    lines += ['   --ro-bind "$CK8" "$CK8" --ro-bind "$CF8" "$CF8"' for _ in s3]
    if unrelated_bind:
        lines += ['   --ro-bind /etc/hostname /etc/hostname']
    lines += ['   --ro-bind "$T/code" "$T/code" --bind "$T/work" "$T/work"']
    if guard_env:
        lines += ['   --setenv USER thsxw --setenv LOGNAME thsxw']
    lines += ['   --chdir "$T/work")', 'exec bwrap "${A[@]}" "$ENVD/bin/python" "$@"', '']
    return '\n'.join(lines)


def make_noise_and_gates(root, scenes, ledgers, cidx, cache_rows, rng_seed, opt, extra=None):
    """Synthetic CL308 package in two waves (supplement 04; plan A, RULINGS_2026-11-21_1612):

    wave 1 (seeds 20261006, 20261007) under root/w1: the six shared receipts (ROSTER, P, T, U, K, PSEUDOTRUTH) recorded
    under the old deploy_s03 code digests of cl308_common.py and sandbox.sh and reused through GUARD_CHANGE_RECORD.json
    (real fields: files {deploy_s03, w1r3, w1r4_now}, reused_receipts, reuse_checks, dispatches); R / V under the pinned
    code; CODE_PIN.json; IDENTITY_MAP.jsonl with formal shards of the two seeds; partitions and seals.
    wave 2 (seed 20261008) under root/w2: cl308_common.py with 20261008 appended to SEEDS, LEDGER_SHA, CHECKPOINT and
    TRAIN_CONFIG only; a new pin that differs only in that digest; a deviation record naming both digests with the full
    diff; an identity map adding the seed's formal shards with the earlier entries unchanged; its own K, PSEUDOTRUTH, R,
    V, ten partitions and seal; the wave-1 ROSTER / P / T / U shared.
    Schemas otherwise as the pinned producer writes them (cl308_cpu.py:176-200,340-372,560-624; cl308_forward.py:222-311;
    cl308_gpu.py:236-272,380-460,462-608). Supplement 05: cl308_config.json and sandbox.sh are real text files in both
    waves; wave 2 adds only the 20261008 seed block / variables and read-only binds. Options: gate_fail, receipt_mismatch,
    drop_partition, n2_zero_H, wave2_common_extra_line, wave2_imap_changes_earlier, guard_is_blocked,
    wave2_config_changes_earlier, wave2_sandbox_unrelated_bind, wave2_pin_fourth_file. Supplement 06: each pin carries
    the parsed cl308_config.json as 'config' (cl308_gpu.py:424); all-code digests carry stage.sh (wave 1 d7a06ea0, wave 2
    the RESUME7 0e88a38b); wave 2 re-runs ROSTER for the three seeds and its pin lists that ROSTER (ruling item 3).
    Options: wave2_pin_config_mismatch, wave2_stage_sh_third, wave2_roster_not_listed."""
    import difflib
    import womdr.common as CM
    crow = {r['scenario_id']: r for r in cache_rows}
    lex = sorted(scenes, key=lambda s: s['sid'].encode('utf-8'))
    wof = {s['sid']: i for i, s in enumerate(lex)}
    k = {s['sid']: s['n_occ'] for s in scenes}
    L = {s['sid']: s['L'] for s in scenes}
    tot = {'windows': len(scenes), 'sum_k': sum(k.values()), 'sum_L': sum(L.values()),
           'sum_kL': sum(k[x] * L[x] for x in k), 'replaceable': sum(1 for x in L if L[x] >= 1)}
    tot['n2_actions'] = tot['windows'] + tot['sum_k'] + tot['sum_kL']
    lidx = {}
    for seed in SEEDS:
        with open(os.path.join(ledgers[str(seed)]['dir'], 'INDEX.json'), encoding='utf-8') as f:
            lidx[seed] = {r['scenario_id']: r for r in json.load(f)}
    W1, W2 = SEEDS[:2], SEEDS[2:]
    d1, d2 = os.path.join(root, 'w1'), os.path.join(root, 'w2')
    g1, g2 = os.path.join(d1, 'gates'), os.path.join(d2, 'gates')
    data1, data2 = os.path.join(d1, 'data'), os.path.join(d2, 'data')

    def fput(path, text):
        return [path, put(path, text.encode('utf-8'))]

    def jput(gdir, name, obj):
        p = os.path.join(gdir, name)
        return [p, put(p, (json.dumps(obj, indent=1, sort_keys=True) + '\n').encode('utf-8'))]
    # ---------------------------------------------------------------- code files and digests
    guard_old = "    sys.meta_path.insert(0, _Blocker())                 # deploy_s03: raises on every lookup"
    guard_mid = "    for b in BLOCKED:\n        sys.modules.setdefault(b, None)   # w1r3"
    guard_new = "    for b in BLOCKED:\n        sys.modules.setdefault(b, None)\n    patch_h5py()                     # w1r4"
    src_old = common_source(W1, ledgers, guard_old)
    src_mid = common_source(W1, ledgers, guard_mid)
    src_w1 = common_source(W1, ledgers, guard_new)
    src_w2 = common_source(SEEDS, ledgers, guard_new, 'ROOT_SEED = 20261118' if opt.get('wave2_common_extra_line')
                           else 'ROOT_SEED = 20261117')
    common1 = fput(os.path.join(d1, 'code', 'cl308_common.py'), src_w1)
    common2 = fput(os.path.join(d2, 'code', 'cl308_common.py'), src_w2)
    lpar = os.path.dirname(ledgers[str(SEEDS[0])]['dir'])
    sb_old = sandbox_source(lpar, W1, guard_env=False)
    sandbox1 = fput(os.path.join(d1, 'code', 'sandbox.sh'), sandbox_source(lpar, W1))
    sandbox2 = fput(os.path.join(d2, 'code', 'sandbox.sh'),
                    sandbox_source(lpar, SEEDS, unrelated_bind=bool(opt.get('wave2_sandbox_unrelated_bind'))))
    config1 = fput(os.path.join(d1, 'code', 'cl308_config.json'), config_source(W1))
    config2 = fput(os.path.join(d2, 'code', 'cl308_config.json'),
                   config_source(SEEDS, tamper_earlier=bool(opt.get('wave2_config_changes_earlier'))))
    other = {f: hx('producer|' + f) for f in ('cl308_forward.py', 'cl308_gpu.py', 'cl308_cpu.py', 'cl308_kernel.py',
                                              'cl308_consumer.py', 'tests/cl308_reference.py')}
    pf1 = dict(other, **{'cl308_common.py': common1[1], 'sandbox.sh': sandbox1[1], 'cl308_config.json': config1[1]})
    pf2 = dict(pf1, **{'cl308_common.py': common2[1], 'sandbox.sh': sandbox2[1], 'cl308_config.json': config2[1]})
    if opt.get('wave2_pin_fourth_file'):
        pf2['cl308_forward.py'] = hx('producer-wave2|cl308_forward.py')
    stage1 = 'd7a06ea080792629ec9149d32c85926c175ba4680f3dba12bc5d275e9567bb2e'
    stage2 = hx('stage.sh third version') if opt.get('wave2_stage_sh_third') else \
        '0e88a38bc94aaeb1f1c4d666b658d97cadd32538c124d0ebc803b6fbcc1e97e4'
    code1 = dict(pf1, **{'other.py': hx('other'), 'stage.sh': stage1})
    code2 = dict(pf2, **{'other.py': hx('other'), 'stage.sh': stage2})
    code_old = dict(code1, **{'cl308_common.py': sha(src_old.encode('utf-8')), 'sandbox.sh': sha(sb_old.encode('utf-8'))})
    tools = hx('tools')
    formal = {str(s): {'HEADER.json': ledgers[str(s)]['header_sha256'], 'INDEX.json': ledgers[str(s)]['index_sha256'],
                       'ACTION_IDENTITIES.jsonl': ledgers[str(s)]['identities_sha256']} for s in SEEDS}

    def bind(code, seeds):
        return {'code_sha256': code, 'tools_sha256': tools, 'cache_windows_sha256': cidx,
                'formal_ledger_sha256': {str(s): formal[str(s)] for s in seeds},
                'runtime': {'python': '3.10', 'numpy': 'synthetic'}}

    # ---------------------------------------------------------------- identity maps
    def imap_rows(seeds):
        out = []
        for s in lex:
            sid = s['sid']
            out.append({
                'scenario_id': sid, 'superset_index': s['idx'], 'w': wof[sid], 'slot_ids': s['slot_ids'],
                'cand_ids': s['cand_ids'], 'k': k[sid], 'L': L[sid], 'fold': CM.fold_of(sid),
                'meta_file': crow[sid]['meta_file'], 'meta_sha256': crow[sid]['meta_sha256'],
                'npz_file': crow[sid]['npz_file'], 'npz_sha256': crow[sid]['npz_sha256'],
                'formal_shards': {str(se): {'file': lidx[se][sid]['file'], 'sha256': lidx[se][sid]['sha256']}
                                  for se in seeds},
                'counts': {'N1': k[sid] * L[sid], 'N1b': k[sid] * L[sid], 'N2': 1 + k[sid] + k[sid] * L[sid],
                           'order': k[sid]},
                'compact_eligible_ordinal': None, 'bootstrap_row': None})
        return out
    rows1, rows2 = imap_rows(W1), imap_rows(SEEDS)
    if opt.get('wave2_imap_changes_earlier'):
        rows2[0]['formal_shards'][str(SEEDS[0])]['sha256'] = hx('tampered')
    imap1 = fput(os.path.join(g1, 'IDENTITY_MAP.jsonl'), ''.join(canonical(r) + '\n' for r in rows1))
    imap2 = fput(os.path.join(g2, 'IDENTITY_MAP.jsonl'), ''.join(canonical(r) + '\n' for r in rows2))
    # ---------------------------------------------------------------- receipts
    exp = {'P_rows_N1': tot['sum_kL'], 'P_rows_N1b': tot['sum_kL'], 'windows': tot['windows']}
    exp.update({'T_rows_%s_%d' % (m, i): tot['sum_kL'] for m in ('N1', 'N1b') for i in range(4)})
    exp.update({'T_rows_N2_%d' % i: tot['n2_actions'] for i in range(2)})
    exp.update({'U_vectors_N1_%d' % i: tot['sum_kL'] for i in range(4)})
    exp.update({'U_vectors_N1b_%d' % i: 14 * tot['sum_kL'] for i in range(4)})
    exp.update({'U_vectors_N2_%d' % i: tot['sum_k'] + tot['sum_L'] for i in range(2)})
    g = {'ROSTER': jput(g1, 'GATE_ROSTER.json', {'gate': 'ROSTER', 'totals': tot, 'identity_map_sha256': imap1[1],
                                                 'bindings': bind(code_old, W1), 'lexical_independent_equal': True,
                                                 'passed': True})}
    for nm in ('P', 'T', 'U'):
        g[nm] = jput(g1, 'GATE_%s.json' % nm, {
            'gate': nm, 'windows': tot['windows'], 'subset': None, 'counts': dict(exp, other_counter=7), 'expected': exp,
            'bindings': bind(code_old, W1), 'failures': 0, 'fail_samples': [], 'truth_read': False,
            'model_called': False, 'passed': True,
            'seed_independence': 'inputs, draws and keys carry no model seed; one traversal covers both seed slots'})
    rows = {'N1': tot['sum_kL'], 'N1b': tot['sum_kL'], 'N2': tot['n2_actions']}

    def gate_k(gdir, seeds, code):
        kc, ps = {}, {}
        for s_ in seeds:
            for m, i in PARTS:
                kc['K_rows|%d|%s|%d' % (s_, m, i)] = rows[m]
                ps['%d|%s|%d' % (s_, m, i)] = {'seconds': 1.0, 'restart_test': False}
            for i in range(2):
                kc.update({'K_kind_0|%d|N2|%d' % (s_, i): tot['windows'], 'K_kind_1|%d|N2|%d' % (s_, i): tot['sum_k'],
                           'K_kind_2|%d|N2|%d' % (s_, i): tot['sum_kL']})
        return jput(gdir, 'GATE_K.json', {'gate': 'K', 'counts': kc, 'partition_stats': ps, 'rows_ok': True,
                                          'aligned_ok': True, 'zero_count_ok': True, 'n2_kinds_ok': True, 'failures': 0,
                                          'bindings': bind(code, seeds), 'passed': True})

    def gate_pseudo(gdir, seeds, code):
        return jput(gdir, 'GATE_PSEUDOTRUTH.json', {
            'gate': 'PSEUDOTRUTH', 'per_seed': {str(s_): {'windows': tot['windows'], 'actions': tot['n2_actions'],
                                                          'scorable': tot['windows'], 'max_D_mm': 0.0} for s_ in seeds},
            'real_passed': True, 'fixtures_passed': True, 'status': 'array arithmetic PASS / production equivalence pending',
            'bindings': bind(code, seeds), 'h5_opened': False, 'truth_provider': None, 'passed': True})
    K1, PS1 = gate_k(g1, W1, code_old), gate_pseudo(g1, W1, code_old)
    K2, PS2 = gate_k(g2, W2, code2), gate_pseudo(g2, W2, code2)
    rv = {}
    for si, s_ in enumerate(SEEDS):
        gdir, code = (g1, code1) if s_ in W1 else (g2, code2)
        inv = si == 1                                  # real shape: investigation needed and explained
        r_pass = opt.get('gate_fail') != (s_, 'R')
        rv[('R', s_)] = jput(gdir, 'GATE_R_%d.json' % s_, {
            'gate': 'R', 'seed': str(s_), 'counts': {'windows': tot['replaceable'], 'rows': tot['sum_kL'],
                                                     'rows_observed': tot['sum_kL']},
            'max_abs_traj_xy30_m': 2e-4 if inv else 1e-6, 'top1_diff': 0, 'needs_investigation_gt_1e-4_m': inv,
            'investigation': {'explained': True, 'windows': 3} if inv else None, 't1d_stop': False,
            'numeric_ok': r_pass, 'coverage_ok': True, 'bindings': {'code_sha256': code}, 'passed': r_pass})
        v_pass = opt.get('gate_fail') != (s_, 'V')
        rv[('V', s_)] = jput(gdir, 'GATE_V_%d.json' % s_, {
            'gate': 'V', 'seed': str(s_), 'counts': {'shards': tot['windows'], 'equal': tot['windows'],
                                                     'actions': tot['n2_actions']},
            'files_left': 0, 'bindings': {'code_sha256': code}, 'passed': v_pass})
    shared = {n: g[n][1] for n in ('ROSTER', 'P', 'T', 'U')}
    guard = {'record': 'CL308 guard and sandbox-environment changes before the pin (synthetic)',
             'dispatches': {'RESUME3': '13ae51e77e9b9ce30729a52fd89bc2092631e563d5e91cec48497d26087873cf',
                            'RESUME4': 'babba77190a4f6b4b830e6526cff63a97dd59129769415db123bd189a140a9c5'},
             'files': {'cl308_common.py': {'deploy_s03': code_old['cl308_common.py'],
                                           'w1r3': sha(src_mid.encode('utf-8')), 'w1r4_now': pf1['cl308_common.py']},
                       'sandbox.sh': {'deploy_s03': code_old['sandbox.sh'], 'w1r4_now': pf1['sandbox.sh']}},
             'reused_receipts': dict(shared, K=K1[1], PSEUDOTRUTH=PS1[1]),
             'reuse_checks': {'only_install_guards_and_BLOCKED_changed': True, 'logs': {
                 st: {'h5py': 0, 'is_blocked': 1 if (opt.get('guard_is_blocked') and st == 'k') else 0, 'unitraj': 0,
                      'log_sha256': hx('log|' + st)} for st in ('roster', 'ptu', 'k', 'pseudo')}}}
    guard_ent = jput(g1, 'GUARD_CHANGE_RECORD.json', guard)
    gr1 = dict(shared, K=K1[1], PSEUDOTRUTH=PS1[1])
    gr1.update({'%s_%d' % (x, s_): rv[(x, s_)][1] for x in ('R', 'V') for s_ in W1})
    pin_common = {'tools_sha256': tools, 'producer_version': PRODUCER_VERSION, 'batch_size': 128,
                  'schema': {m: list(NOISE_FIELDS[m]) for m in NOISE_FIELDS},
                  'stream_map': {'root': 20261117, 'exp': NOISE_EXP}, 'python': '3.10.22', 'numpy': '2.2.6'}
    cfg_doc1 = json.loads(open(config1[0], encoding='utf-8').read())
    cfg_doc2 = cfg_doc1 if opt.get('wave2_pin_config_mismatch') else json.loads(open(config2[0], encoding='utf-8').read())
    pin1 = jput(g1, 'CODE_PIN.json', dict(pin_common, pin='wave 1 pin (synthetic)', producer_files=pf1,
                                          all_code_sha256=code1, gate_receipts=gr1, config=cfg_doc1))
    # wave 2 re-runs ROSTER for all three seeds under the wave-2 code (plan section 3.3, ruling item 3)
    roster2 = jput(g2, 'GATE_ROSTER.json', {'gate': 'ROSTER', 'totals': tot, 'identity_map_sha256': imap2[1],
                                            'bindings': bind(code2, SEEDS), 'lexical_independent_equal': True,
                                            'passed': True})
    gr2 = dict(shared, ROSTER=roster2[1], K=K2[1], PSEUDOTRUTH=PS2[1])
    gr2.update({'%s_%d' % (x, s_): rv[(x, s_)][1] for x in ('R', 'V') for s_ in W2})
    pin2 = jput(g2, 'CODE_PIN.json', dict(pin_common, pin='wave 2 pin (synthetic; plan A)', producer_files=pf2,
                                          all_code_sha256=code2, gate_receipts=gr2, config=cfg_doc2))
    def udiff(ent1, ent2, name):
        a, b = (open(e[0], encoding='utf-8').read().splitlines(True) for e in (ent1, ent2))
        return {'old_sha256': ent1[1], 'new_sha256': ent2[1],
                'diff': ''.join(difflib.unified_diff(a, b, '%s (wave 1)' % name, '%s (wave 2)' % name))}
    dfiles = {'cl308_common.py': udiff(common1, common2, 'cl308_common.py'),
              'cl308_config.json': udiff(config1, config2, 'cl308_config.json'),
              'sandbox.sh': udiff(sandbox1, sandbox2, 'sandbox.sh')}
    dev = jput(g2, 'DEVIATION_cl308_wave2.json', dict(
        dfiles['cl308_common.py'], ruling='fef85b266440b84bc6d0490dd5b8cd21af94f4b88448d6880b3af807ac15e290',
        files=dfiles))
    waves = [{'name': 'wave1', 'gates_dir': g1, 'data_dir': data1, 'code_pin': pin1, 'identity_map': imap1,
              'common_py': common1, 'config_json': config1, 'sandbox_sh': sandbox1, 'guard_change': guard_ent},
             {'name': 'wave2', 'gates_dir': g2, 'data_dir': data2, 'code_pin': pin2, 'identity_map': imap2,
              'common_py': common2, 'config_json': config2, 'sandbox_sh': sandbox2, 'deviation': dev}]
    # ---------------------------------------------------------------- partitions and seals
    drop = tuple(extra['drop_partition']) if extra and extra.get('drop_partition') else None
    seals, out_gates, root30 = {}, {}, []
    for si, seed in enumerate(SEEDS):
        w1 = seed in W1
        gates, data, pin, imap, code = (g1, data1, pin1, imap1, code1) if w1 else (g2, data2, pin2, imap2, code2)
        producer = {'pin_sha256': pin[1], 'producer_files': pf1 if w1 else pf2, 'tools_sha256': tools}
        nrng = np.random.Generator(np.random.PCG64(rng_seed * 7000 + si))
        ldir = ledgers[str(seed)]['dir']
        ckpt = {'path': '/synthetic/s%d/epoch=100.ckpt' % seed, 'sha256': REGISTERED_CKPT[seed],
                'lineage_sha256': hx('lineage|%d' % seed)}
        manifest, pstats = [], {}
        for method, ai in PARTS:
            amp = NOISE_AMPS[method][ai]
            rel_d = '%d/%s/a%d' % (seed, method, ai)
            d = os.path.join(data, rel_d)
            lines, index = [], []
            st = {'files': 0, 'rows': 0, 'bytes': 0, 'zero_count': 0}
            for s in lex:
                sid = s['sid']
                n = (1 + k[sid] + k[sid] * L[sid]) if method == 'N2' else k[sid] * L[sid]
                if n == 0:
                    index.append({'scenario_id': sid, 'w': wof[sid], 'k': k[sid], 'L': L[sid], 'n_rows': 0, 'q': [0, 0],
                                  'file': None, 'sha256': None, 'bytes': 0, 'cache_npz_sha256': crow[sid]['npz_sha256']})
                    st['zero_count'] += 1
                    continue
                with np.load(os.path.join(ldir, lidx[seed][sid]['file'])) as z:
                    if method == 'N2':
                        arr = {f_: z[f_] for f_ in NOISE_FIELDS['N2']}
                    else:
                        t0, p0 = z['traj'][0], z['probs'][0]
                if method == 'N2':
                    shp = arr['traj'].shape[:2] + (1, 2)
                    arr['traj'] = (arr['traj'] + amp * 0.5 * nrng.standard_normal(shp)).astype(np.float32)
                    if extra and tuple(extra.get('n2_zero_H', ())) == (seed, ai):
                        sw = arr['a_type'] == 2
                        arr['traj'][sw] = arr['traj'][0][None] + 5.0          # every swap worse than S0': H' = 0
                    pr = np.abs(arr['probs'] + 0.01 * nrng.standard_normal(arr['probs'].shape)).astype(np.float64)
                else:
                    arr = {'traj': (t0[None] + amp * 0.05 * nrng.standard_normal((n, 6, 1, 2))).astype(np.float32)}
                    pr = np.abs(p0[None] + 0.02 * nrng.standard_normal((n, 6))).astype(np.float64)
                arr['probs'] = (pr / pr.sum(axis=1, keepdims=True)).astype(np.float32)
                arr['top1'] = np.argmax(arr['probs'], axis=1).astype(np.int16)
                b = npz_bytes(arr)
                fname = 'w/' + os.path.basename(crow[sid]['npz_file'])
                h = put(os.path.join(d, fname), b)
                index.append({'scenario_id': sid, 'w': wof[sid], 'k': k[sid], 'L': L[sid], 'n_rows': n, 'q': [0, n],
                              'file': fname, 'sha256': h, 'bytes': len(b), 'n_batches': -(-n // 128),
                              'cache_npz_sha256': crow[sid]['npz_sha256']})
                lines.append({'path': '%s/%s' % (rel_d, fname), 'bytes': len(b), 'sha256': h, 'kind': 'shard',
                              'scenario_id': sid, 'w': wof[sid], 'q': [0, n], 'rows': n,
                              'cache_npz_sha256': crow[sid]['npz_sha256']})
                st['files'] += 1
                st['rows'] += n
                st['bytes'] += len(b)
            hdr = {'version': PRODUCER_VERSION, 'seed': str(seed), 'method': method, 'exp': NOISE_EXP[method], 'a': ai,
                   'amplitude': amp, 'root_seed': 20261117, 'batch_size': 128, 'store': 'xy30',
                   'fields': list(NOISE_FIELDS[method]), 'row_order': ROW_ORDER[method], 'cache_windows_sha256': cidx,
                   'formal_ledger': formal[str(seed)], 'checkpoint': ckpt, 'tools_sha256': tools, 'producer': producer,
                   'window_order': WINDOW_ORDER}
            launch = {'time': '2026-11-21T00:00:00+08:00', 'pid': 1, 'pin': dict(producer), 'code_sha256_at_launch': code}
            lb = (canonical(launch) + '\n').encode('utf-8')
            run = {'seed': str(seed), 'method': method, 'a': ai, 'amplitude': amp, 'finished': '2026-11-21T00:01:00+08:00',
                   'stats': {'written': st['files'], 'zero_count': st['zero_count']}, 'launch_record_sha256': sha(lb)}
            for kind, blob in (('HEADER.json', (json.dumps(hdr, indent=1, sort_keys=True) + '\n').encode('utf-8')),
                               ('INDEX.jsonl', ''.join(canonical(r) + '\n' for r in index).encode('utf-8')),
                               ('LAUNCHES.jsonl', lb), ('RUNS.jsonl', (canonical(run) + '\n').encode('utf-8'))):
                h = put(os.path.join(d, kind), blob)
                lines.append({'path': '%s/%s' % (rel_d, kind), 'bytes': len(blob), 'sha256': h, 'kind': kind})
                if kind == 'HEADER.json':
                    hsha = h
                if kind == 'INDEX.jsonl':
                    isha = h
            root30.append({'seed': str(seed), 'method': method, 'a': ai, 'index_sha256': isha, 'header_sha256': hsha})
            pstats['%d|%s|%d' % (seed, method, ai)] = {'counts': {x: v for x, v in st.items() if v}, 'failures': 0}
            if drop != (seed, method, ai):
                manifest.extend(dict(x, seed=str(seed), method=method, a=ai, amplitude_m=amp) for x in lines)
        manifest.sort(key=lambda x: x['path'].encode('utf-8'))
        mp = os.path.join(gates, 'SEED_MANIFEST_%d.jsonl' % seed)
        ms = put(mp, ''.join(canonical(x) + '\n' for x in manifest).encode('utf-8'))
        kk, pp = (K1, PS1) if w1 else (K2, PS2)
        ro = g['ROSTER'] if w1 else roster2
        sgr = dict(shared, ROSTER=ro[1], K=kk[1], PSEUDOTRUTH=pp[1])
        sgr.update({'R_%d' % seed: rv[('R', seed)][1], 'V_%d' % seed: rv[('V', seed)][1]})
        seal = {'seed': str(seed), 'started': '2026-11-21T00:02:00+08:00', 'seconds': 1.0, 'partitions': pstats,
                'fail_samples': [], 'files': len(manifest), 'bytes': sum(x['bytes'] for x in manifest), 'manifest': mp,
                'manifest_sha256': ms, 'code_pin_sha256': pin[1], 'gate_receipts_sha256': sgr,
                'checkpoint': ckpt, 'formal_ledger': formal[str(seed)], 'cache_windows_sha256': cidx,
                'identity_map_sha256': imap[1], 'passed': True, 'stub': False, 'truth_read': False}
        sp = jput(gates, 'SEED_SEAL_%d.json' % seed, seal)
        seals[str(seed)] = sp[1]
        if not w1 and opt.get('wave2_roster_not_listed'):
            ro = g['ROSTER']                         # 20261008 binds wave 1's ROSTER, not the one its wave pin lists
        out_gates[str(seed)] = {'ROSTER': ro, 'P': g['P'], 'T': g['T'], 'U': g['U'], 'K': kk,
                                'pseudo_reference_array': pp, 'R': rv[('R', seed)], 'V': rv[('V', seed)],
                                'positive_seal': sp, 'code_pin': pin, 'guard_change': guard_ent}
        rm = opt.get('receipt_mismatch')
        if rm and rm[0] == seed and rm[1] in out_gates[str(seed)]:
            out_gates[str(seed)][rm[1]] = [out_gates[str(seed)][rm[1]][0], '0' * 64]
    noise = {'seal_sha256': seals, 'cache_windows_sha256': cidx, 'waves': waves,
             '_root30': {'sets': root30, 'seed_seals': dict(seals)}}
    return noise, out_gates


def default_layout(rng, n_cached=160):
    """Scene structure list: L values cover 0, 1, 2, 32, 33 and small grids; v0 covers P3 strata and both cuts."""
    Ls = [0, 0, 0, 1, 1, 2, 2, 2, 32, 33, 40] + list(rng.integers(2, 7, size=n_cached - 11))
    v0 = list(rng.uniform(0.0, 12.0, size=n_cached))
    v0[0], v0[1], v0[2], v0[3] = 0.5, 5.0, 0.2, 7.0                 # exact P3 cut values and both sides
    return [{'L': int(L), 'v0': float(v)} for L, v in zip(Ls, v0)]


def make_cohort(root, layout, seed_bias=None, rng_seed=7, native_failures=2, invalid_cached=(5, 12),
                annotate_min_L=2, extra=None, options=None):
    """Return the run configuration (dict) for the production entry. `layout`: list of {'L', 'v0'} per cached scene.
    native_failures: count of represented native failures (first one future-valid, the rest future-invalid).
    invalid_cached: positions (in stored order) of cached scenes made ineligible (bits 0 and 29 respectively)."""
    from cl244_core import s0_summary
    from cl247_core import cv_pred
    from features import ALL_NAMES, COUNTS, S0_NAMES
    from cl162 import features_v1 as FV
    opt = options or {}
    rng = np.random.Generator(np.random.PCG64(rng_seed))
    formal = os.path.join(root, 'formal')
    n_c = len(layout)
    n_pre = n_c + native_failures
    # IDs: lexical byte order differs from stored order; stored indices gapped; non-ASCII ID included
    raw = ['%s%04d' % (('zx', 'ab', 'Mq', 'q-')[j % 4], (j * 7919) % 9973) for j in range(n_pre)]
    raw[3] = '場景-%04d' % 3
    stored = np.cumsum(rng.integers(1, 4, size=n_pre)).astype(int)          # gapped, increasing
    order = rng.permutation(n_pre)
    nf_pos = set(int(x) for x in order[:native_failures])
    cached_pos = [i for i in range(n_pre) if i not in nf_pos]
    ids = raw
    scenes = []
    cache_rows, stage0_rows, excl_rows = [], [], []
    truth_ids, truth_valid, truth_gt, truth_has = [], [], [], []
    for j in range(n_pre):
        sid = ids[j]
        is_nf = j in nf_pos
        if is_nf:
            L, v0 = 3, 2.0
        else:
            spec = layout[len([x for x in cached_pos if x < j])]
            L, v0 = spec['L'], spec['v0']
        n_occ = 14 if L > 0 else int(rng.integers(0, 15))
        slot_ids = ['ego%04d' % j] + ['c%04d_%02d' % (j, o) for o in range(1, n_occ + 1)] + [None] * (14 - n_occ)
        cand_ids = ['%d' % (100000 + j * 100 + i) for i in range(L)]
        # ego history: straight path along +x with speed v0, a few invalid frames early
        hist = np.zeros((15, 21, 39), dtype=np.float32)
        hmask = np.zeros((15, 21), dtype=bool)
        tt = (np.arange(21) - 20) * 0.1
        hist[0, :, 0] = (v0 * tt + 0.05 * rng.standard_normal(21)).astype(np.float32)
        hist[0, :, 1] = (0.02 * rng.standard_normal(21)).astype(np.float32)
        hmask[0, :] = True
        hmask[0, :int(rng.integers(0, 4))] = False
        if not is_nf and len([x for x in cached_pos if x < j]) in opt.get('cv_missing', ()):
            hmask[0, :] = False
            hmask[0, 0::2] = True                                           # no consecutive valid pair
            hmask[0, 20] = True
            hmask[0, 19] = False
        for o in range(1, n_occ + 1):
            hist[o, :, 0:2] = rng.standard_normal((21, 2)).astype(np.float32)
            hmask[o, :] = True
        cv = cv_pred(hist[0, :, :2], hmask[0])
        g = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261118, 279, int(stored[j])])))
        a, b, c = g.normal(0, 0.4), g.normal(0, 0.15), g.normal(0, 0.3)
        gt = cv + np.column_stack((a * T + 0.5 * b * T ** 2, 0.5 * c * T ** 2))
        valid = np.ones(30, dtype=bool)
        if is_nf:
            if sorted(nf_pos).index(j) >= opt.get('valid_native_failures', 1):
                valid[int(rng.integers(0, 30))] = False                     # first k failures future-valid
        elif opt.get('all_invalid'):
            valid[3] = False
        elif len([x for x in cached_pos if x < j]) in invalid_cached:
            pos = len([x for x in cached_pos if x < j])
            valid[0 if pos == invalid_cached[0] else 29] = False           # boundary frames 21 and 50
        ctx = [{'track_id': slot_ids[o], 'object_type': ('VEHICLE', 'PEDESTRIAN', 'CYCLIST')[o % 3], 'rank': o,
                'current_valid': True, 'current_distance': float(2.0 * o + rng.uniform(0, 1)),
                'sorting_distance': float(2.0 * o), 'history_valid_frames': int(rng.integers(1, 12))}
               for o in range(1, n_occ + 1)]
        out = [{'track_id': cand_ids[i], 'object_type': ('VEHICLE', 'PEDESTRIAN', 'CYCLIST', 'OTHER')[i % 4],
                'rank': 15 + i, 'current_valid': bool(i != 1), 'current_distance': float(40.0 + 1.5 * i),
                'sorting_distance': float(40.0 + 1.5 * i), 'history_valid_frames': int(rng.integers(1, 12))}
               for i in range(L)]
        if L >= 3:
            out[2]['current_distance'] = out[0]['current_distance']           # exact boundary tie -> ledger order
        if L >= 1 and n_occ and j % 11 == 6:                                  # invalid outgoing anchor (null distance)
            ctx[n_occ - 1]['current_valid'] = False
        if L >= 1 and j % 13 == 4:                                            # every outside anchor invalid
            for x in out:
                x['current_valid'] = False
        for x in ctx + out:                                                   # formal writer: null when invalid
            if not x['current_valid']:
                x['current_distance'] = None
        stage0_rows.append({'scenario_id': sid, 'superset_index': int(stored[j]), 'sdc_id': slot_ids[0], 'N': n_occ + L,
                            'context_occupancy': n_occ, 'L': L, 'context': ctx, 'outside': out})
        truth_ids.append(sid)
        truth_valid.append(valid)
        truth_gt.append(gt if not is_nf else np.full((30, 2), np.nan))
        truth_has.append(not is_nf)
        if is_nf:
            excl_rows.append({'exception_type': opt.get('exception_type', 'IndexError'), 'message': 'synthetic empty mask', 'file': 'synthetic.py',
                              'line': 0, 'function': 'find_true_segments', 'scenario_id': sid,
                              'superset_index': int(stored[j])})
            continue
        meta = {'L_w': L, 'N_w': n_occ + L, 'cand_ids': cand_ids, 'future_zero': True, 'n_occ': n_occ,
                'scenario_id': sid, 'slot_ids': slot_ids, 'status': 'cached', 'superset_index': int(stored[j]),
                't1': {'native_equal': True, 'slot_identity': True}, 'window_id': sid}
        mb = (json.dumps(meta, ensure_ascii=False) + '\n').encode('utf-8')
        cand = rng.standard_normal((L, 21, 39)).astype(np.float32)
        nb = npz_bytes({'s0_obj_trajs': hist, 's0_obj_trajs_mask': hmask,
                        's0_obj_trajs_pos': rng.standard_normal((15, 21, 3)).astype(np.float32),
                        's0_obj_trajs_last_pos': rng.standard_normal((15, 3)).astype(np.float32),
                        'cand_obj_trajs': cand, 'cand_obj_trajs_mask': np.ones((L, 21), dtype=bool),
                        'cand_obj_trajs_pos': rng.standard_normal((L, 21, 3)).astype(np.float32),
                        'cand_obj_trajs_last_pos': rng.standard_normal((L, 3)).astype(np.float32),
                        'w_map_polylines': rng.standard_normal((4, 20, 29)).astype(np.float32),
                        'w_map_polylines_mask': rng.random((4, 20)) > 0.2,
                        'w_map_polylines_center': rng.standard_normal((4, 3)).astype(np.float32),
                        'w_track_index_to_predict': np.int64(0),
                        'w_center_objects_world': rng.standard_normal(10).astype(np.float32),
                        'w_map_center': rng.standard_normal(3).astype(np.float32),
                        'w_center_objects_type': np.int64(1)})
        mrel, nrel = 'meta/%06d.json' % stored[j], 'npz/%06d.npz' % stored[j]
        msha, nsha = put(os.path.join(formal, 'cache', mrel), mb), put(os.path.join(formal, 'cache', nrel), nb)
        cache_rows.append({'window_id': sid, 'scenario_id': sid, 'superset_index': int(stored[j]), 'status': 'cached',
                           'meta_file': mrel, 'npz_file': nrel, 'meta_sha256': msha, 'npz_sha256': nsha,
                           'native': 1, 'deletion': n_occ, 'replacement': 14 * L, 'order': n_occ})
        scenes.append({'sid': sid, 'idx': int(stored[j]), 'L': L, 'n_occ': n_occ, 'v0': v0, 'slot_ids': slot_ids,
                       'cand_ids': cand_ids, 'gt': gt, 'hist': hist, 'hmask': hmask})
    cidx = put(os.path.join(formal, 'cache', 'WINDOWS.jsonl'),
               ''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in cache_rows).encode('utf-8'))
    s0sha = put(os.path.join(formal, 'stage0', 'windows.jsonl'),
                ''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in stage0_rows).encode('utf-8'))
    exsha = put(os.path.join(formal, 'EXCLUDED_INPUT_WINDOWS.jsonl'),
                ''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in excl_rows).encode('utf-8'))
    import womdr.common as CM
    folds = csv_bytes(('scenario_id', 'superset_index', 'fold'),
                      [(s['sid'], s['idx'], CM.fold_of(s['sid'])) for s in scenes])
    fsha = put(os.path.join(formal, 'cl279_port', 'FOLDS_WOMD.csv'), folds)
    ctx_cols = ['ctx_' + n for n in FV.CTX_NAMES]
    hist_rows = []
    for s in scenes:
        common = [float(rng.uniform(0, 15)), float(rng.uniform(0, 40)), (s['n_occ'] + s['L']) / 100.0, s['L'] / 100.0,
                  s['v0']]
        ctxv = [float(x) for x in rng.standard_normal(len(ctx_cols))] if s['L'] >= 1 else [''] * len(ctx_cols)
        hist_rows.append((s['sid'], *common, s['n_occ'] + s['L'], s['L'], *ctxv))
    hsha = put(os.path.join(formal, 'cl279_port', 'FEATURES_WOMD_HISTORY.csv'),
               csv_bytes(('scenario_id', *ALL_NAMES[:2], *COUNTS, 'N_w', 'L_w', *ctx_cols), hist_rows))
    ledgers, s0feats = {}, {}
    for si, seed in enumerate(SEEDS):
        lrng = np.random.Generator(np.random.PCG64(rng_seed * 1000 + si))
        bias = (seed_bias or {}).get(seed, 0.05 * (si + 1))
        lroot = os.path.join(formal, 'ledger_%d' % seed)
        index, idents, s0rows = [], [], []
        for s in scenes:
            from cl131.semantics import enumerate_actions
            acts = enumerate_actions(s['slot_ids'], s['cand_ids'])
            A = len(acts)
            base = s['gt'][None, :, :] + bias + 0.3 * lrng.standard_normal((6, 30, 2))
            traj = np.empty((A, 6, 30, 2), dtype=np.float32)
            probs = np.empty((A, 6), dtype=np.float32)
            for a in range(A):
                pert = 0.0 if a == 0 else 0.25 * lrng.standard_normal((6, 1, 2)) * (1 + 0.1 * lrng.standard_normal((6, 30, 1)))
                traj[a] = (base + pert).astype(np.float32)
                p = lrng.dirichlet(np.ones(6)).astype(np.float32)
                probs[a] = p
            tie = opt.get('positive_tie')
            if tie and tie[0] == seed and s is scenes[tie[1]] and A > 1 + s['n_occ'] + 1:
                j0 = 1 + s['n_occ']
                traj[j0] = (s['gt'][None] + 0.001).astype(np.float32)
                traj[j0 + 1] = traj[j0]
                probs[j0 + 1] = probs[j0]
            top1 = np.argmax(probs, axis=1).astype(np.int16)
            at = np.array([x[0] for x in acts], dtype=np.int8)
            os_ = np.array([x[1] for x in acts], dtype=np.int16)
            ii = np.array([x[2] for x in acts], dtype=np.int32)
            n_occ = s['n_occ']
            otraj = (base[None] + 0.2 * lrng.standard_normal((n_occ, 6, 1, 2))).astype(np.float32)
            oprobs = lrng.dirichlet(np.ones(6), size=n_occ).astype(np.float32)
            otop1 = np.argmax(oprobs, axis=1).astype(np.int16) if n_occ else np.zeros(0, dtype=np.int16)
            full = np.zeros((6, 60, 5), dtype=np.float32)
            full[:, :30, :2] = traj[0]
            arrays = {'top1': top1, 'probs': probs, 'a_type': at, 'o_slot': os_, 'i_index': ii, 'traj': traj,
                      'order_traj': otraj.reshape(n_occ, 6, 30, 2) if n_occ else np.zeros((0, 6, 30, 2), np.float32),
                      'order_probs': oprobs, 'order_top1': otop1, 'full_s0': full}
            rel = 'w/%06d.npz' % s['idx']
            h = put(os.path.join(lroot, rel), npz_bytes(arrays))
            index.append({'actions': A + n_occ, 'file': rel, 'scenario_id': s['sid'], 'sha256': h,
                          'superset_index': s['idx']})
            idents.append({'action_ids': [list(x) for x in acts], 'candidate_ids': s['cand_ids'],
                           'order_slots': list(range(1, n_occ + 1)), 'scenario_id': s['sid'],
                           'slot_ids': s['slot_ids'], 'superset_index': s['idx']})
            s0rows.append((s['sid'], *[float(x) for x in s0_summary(traj[0], probs[0])]))
        ix = put(os.path.join(lroot, 'INDEX.json'), json.dumps(index, ensure_ascii=False).encode('utf-8'))
        hd = put(os.path.join(lroot, 'HEADER.json'), json.dumps(
            {'batch_size': 128, 'cache_index_sha256': cidx,
             'checkpoint': {'path': '/synthetic/epoch=100.ckpt', 'sha256': REGISTERED_CKPT[seed]}, 'deterministic': True,
             'device': 'synthetic', 'gpu': -1, 'matmul_precision': 'highest', 'seed': seed, 'store': 'xy30',
             'tools_sha256': hx('tools')}).encode('utf-8'))
        ids_sha = put(os.path.join(lroot, 'ACTION_IDENTITIES.jsonl'),
                      ''.join(canonical(r) + '\n' for r in idents).encode('utf-8'))
        done = put(os.path.join(formal, 'DONE_ledger_%d' % seed), json.dumps(
            {'seed': seed, 'gpu': -1, 'store': 'xy30', 'windows': len(scenes), 'actions': sum(r['actions'] for r in index),
             'resumed_windows': 0, 'elapsed_seconds': 1.0,
             'artifacts': {'HEADER.json': hd, 'INDEX.json': ix, 'ACTION_IDENTITIES.jsonl': ids_sha}}).encode('utf-8'))
        ledgers[str(seed)] = {'dir': lroot, 'index_sha256': ix, 'header_sha256': hd, 'identities_sha256': ids_sha,
                              'done_sha256': done}
        s0feats[str(seed)] = [os.path.join(formal, 'cl279_port', 'FEATURES_WOMD_S0_s%d.csv' % seed),
                              put(os.path.join(formal, 'cl279_port', 'FEATURES_WOMD_S0_s%d.csv' % seed),
                                  csv_bytes(('scenario_id', *S0_NAMES), s0rows))]
    # annotations: most L>=2 scenes annotated; one unresolved ID per annotated scene
    ann_ids, ann_sel, ann_unres = [], [], []
    for s in scenes:
        if s['L'] >= annotate_min_L:
            objs = s['slot_ids'][1:1 + s['n_occ']] + s['cand_ids']
            k = int(rng.integers(1, max(2, len(objs) // 3)))
            sel = sorted(rng.choice(objs, size=k, replace=False).tolist())
            ann_ids.append(s['sid'])
            ann_sel.append(json.dumps(sel, ensure_ascii=False))
            ann_unres.append(1)
    if opt.get('missing_source'):
        drop = truth_ids.index(scenes[len(scenes) // 2]['sid'])
        for lst in (truth_ids, truth_valid, truth_gt, truth_has):
            del lst[drop]
    tsha = put(os.path.join(root, 'truth', 'STANDIN_TRUTH.npz'), npz_bytes({
        'ids': np.array(truth_ids), 'valid': np.array(truth_valid), 'gt': np.array(truth_gt, dtype=np.float64),
        'has_gt': np.array(truth_has), 'ann_ids': np.array(ann_ids), 'ann_selected': np.array(ann_sel),
        'ann_unresolved': np.array(ann_unres, dtype=np.int64)}))
    cl429 = make_cl429(os.path.join(root, 'cl429'), rng)
    c429 = cl429.pop('_counts')
    population = make_population(os.path.join(root, 'population'), formal, n_pre, n_c, native_failures, opt, c429)
    stage_a = make_stage_a(formal, cidx, population['eval_input'][1], opt)
    noise, gates = make_noise_and_gates(os.path.join(root, 'noise'), scenes, ledgers, cidx, cache_rows, rng_seed, opt,
                                        extra=extra)
    receipts = make_receipts(os.path.join(root, 'receipts'), scenes, opt, n_c)
    cfg = {'formal_root': formal, 'cache': {'dir': os.path.join(formal, 'cache'), 'index_sha256': cidx, 'expected_n': n_c},
           'cl429': cl429, 'workers': 1, 'chunk': 64, 'noise': noise, 'stage_a': stage_a,
           'stage0': ['stage0/windows.jsonl', s0sha], 'excluded': ['EXCLUDED_INPUT_WINDOWS.jsonl', exsha],
           'folds': [os.path.join(formal, 'cl279_port', 'FOLDS_WOMD.csv'), fsha],
           'history': [os.path.join(formal, 'cl279_port', 'FEATURES_WOMD_HISTORY.csv'), hsha],
           's0_features': s0feats, 'ledgers': ledgers,
           'standin_truth': [os.path.join(root, 'truth', 'STANDIN_TRUTH.npz'), tsha],
           'receipts': receipts, 'noise_gates': gates, 'population': population,
           'task_root': opt.get('task_root'), 'budget': {'disk_bytes': 2 * 10 ** 9, 'ram_bytes': 4 * 10 ** 9}}
    if extra:
        cfg.update({k: v for k, v in extra.items() if k not in ('drop_partition', 'n2_zero_H')})
    return cfg


def make_stage_a(formal, cidx, input_summary_sha, opt):
    """Stage-A markers (spec input row 25): DONE_conversion, DONE_windows, DONE_inputs_shared (artifact map relative to the
    formal root, forward_cl250_r3.py:214-215), STORAGE_POLICY.json, CONFIG_DIFF_CL250.json."""
    out = {}
    docs = {'DONE_conversion': {'shards': 1, 'converted': True}, 'DONE_windows': {'windows': True},
            'STORAGE_POLICY.json': {'store': 'xy30', 'reserved_seeds': 3, 'margin_bytes': 10 ** 6},
            'CONFIG_DIFF_CL250.json': {'binds': {}, 'synthetic': True},
            'DONE_inputs_shared': {'artifacts': {'INPUT_SUMMARY.json': input_summary_sha, 'cache/WINDOWS.jsonl': cidx}}}
    if opt.get('stage_a_bad_artifact'):
        docs['DONE_inputs_shared']['artifacts']['cache/WINDOWS.jsonl'] = '0' * 64
    for nm, doc in docs.items():
        p = os.path.join(formal, nm)
        out[nm] = [p, put(p, json.dumps(doc, sort_keys=True).encode('utf-8'))]
    return out


CL250_FIELDS = {'native_input': 'native_bitwise_pass', 'repeat_forward': 'repeated_bitwise_pass',
                'write_back': 'writebacks', 'slot_identity': 'slot_identity_pass'}


def make_receipts(root, scenes, opt, n_c):
    """CL250 VERIFICATION_PHASE_B*.json (`seeds.<seed>.gate`, forward_cl250_r3.py:112-116) for rows 001-004.
    Options: control_fail (seed, control), repeat_bitwise_only (seed): producer bitwise count short while the registered
    tolerance criterion holds, receipt_mismatch (seed, 'verification')."""
    n_del = sum(s['n_occ'] for s in scenes)
    gate_rec = {}
    for seed in SEEDS:
        g = {'batch_size_max': 128, 'elapsed_seconds': 1.0, 'max_score_difference': 0.0,
             'max_trajectory_difference_m': 0.0, 'native_bitwise_pass': n_c, 'repeated_bitwise_pass': n_c, 'seed': seed,
             'slot_identity_pass': n_c, 'top1_mismatches': 0, 'windows': n_c, 'writebacks': n_del}
        cf = opt.get('control_fail')
        if cf and cf[0] == seed:
            if cf[1] == 'repeat_forward':                     # the registered criterion is the tolerance (row 002)
                g['max_trajectory_difference_m'] = 2e-5
            else:
                g[CL250_FIELDS[cf[1]]] -= 1
        if opt.get('repeat_bitwise_only') == seed:
            g['repeated_bitwise_pass'] -= 1
            g['max_trajectory_difference_m'] = 5e-6
        gate_rec[seed] = g
    ver = {}
    for name, seeds in (('VERIFICATION_PHASE_B.json', SEEDS[:2]), ('VERIFICATION_PHASE_B_S3.json', SEEDS[2:])):
        doc = {'seeds': {str(s): {'gate': gate_rec[s], 'readback_pass': 1} for s in seeds}, 'truth_access': 0}
        p = os.path.join(root, 'cl250', name)
        h = put(p, json.dumps(doc, sort_keys=True).encode('utf-8'))
        for s in seeds:
            ver[s] = [p, h]
    receipts = {}
    for seed in SEEDS:
        receipts[str(seed)] = {'verification': list(ver[seed])}
        rm = opt.get('receipt_mismatch')
        if rm and rm[0] == seed and rm[1] == 'verification':
            receipts[str(seed)]['verification'] = [ver[seed][0], '0' * 64]
    return receipts


def make_population(root, formal, n_pre, n_c, native_failures, opt, c429):
    """Population receipts in the real formats: CONVERSION_SUMMARY.json and INPUT_SUMMARY.json (evaluation; the latter
    under the formal root as in the CL250 layout), CL211 final_summary.json / final_aggregate.json, CL213 per-seed
    training configurations (fields.max_epochs/train_batch_size/seed .value) and the complete registered expectation.
    Options: population_mismatch, registered_mismatch, registered_incomplete, epochs_changed (seed)."""
    shards = [{'shard': '00001', 'scenarios': 300, 'converted': 300, 'preprocess_skipped': 3, 'samples': 2901,
               'skip_categories': {'IndexError: synthetic empty': 2, 'TypeError: synthetic kalman': 1}},
              {'shard': '00002', 'scenarios': 200, 'converted': 200, 'preprocess_skipped': 1, 'samples': 1950,
               'skip_categories': {'IndexError: synthetic empty': 1}}]
    samples = sum(x['samples'] for x in shards)
    summ = {'shards': 2, 'samples': samples, 'scenarios': 500,
            'skips': {'IndexError: synthetic empty': 3, 'TypeError: synthetic kalman': 1},
            'steps_per_epoch': -(-samples // 128)}
    agg = {'shards': shards, 'reader': {'samples': samples, 'roots': 2}}
    conv = {'shards': 1, 'scenarios': n_pre, 'converted': n_pre, 'failures': 0, 'elapsed_seconds': 1.0}
    inp = {'windows_before': n_pre, 'windows_after': n_c + (1 if opt.get('population_mismatch') else 0),
           'excluded_empty_masks': native_failures, 'population': 'synthetic'}
    out = {}
    for key, path, doc in (('eval_conversion', os.path.join(root, 'CONVERSION_SUMMARY.json'), conv),
                           ('eval_input', os.path.join(formal, 'INPUT_SUMMARY.json'), inp),
                           ('training_summary', os.path.join(root, 'final_summary.json'), summ),
                           ('training_aggregate', os.path.join(root, 'final_aggregate.json'), agg)):
        out[key] = [path, put(path, json.dumps(doc, sort_keys=True).encode('utf-8'))]
    out['training_config'] = {}
    for s in SEEDS:
        ep = 99 if opt.get('epochs_changed') == s else 100
        doc = {'schema': 'synthetic', 'status': 'formal', 'fields': {
            'max_epochs': {'value': ep, 'source': 'synthetic'}, 'train_batch_size': {'value': 128, 'source': 'synthetic'},
            'seed': {'value': s, 'source': 'synthetic'}, 'accumulate_grad_batches': {'value': 1}}}
        p = os.path.join(root, 'config_actual_%d.json' % s)
        out['training_config'][str(s)] = [p, put(p, json.dumps(doc, sort_keys=True).encode('utf-8'))]
    steps = -(-samples // 128)
    reg = {'training': {'shards': 2, 'raw_scenes': 500, 'converted': 500, 'conversion_failures': 0, 'native_exclusions': 4,
                        'retained_scenes': 496, 'training_targets': samples, 'batch': 128, 'steps_per_epoch': steps,
                        'epochs': 100, 'updates_per_seed': steps * 100,
                        'native_exclusions_by_reason': [['IndexError: synthetic empty', 3],
                                                        ['TypeError: synthetic kalman', 1]]},
           'evaluation': {'shards': 1, 'raw_scenes': n_pre, 'converted': n_pre, 'conversion_failures': 0,
                          'windows_before_native': n_pre, 'native_exclusions': native_failures, 'cached': n_c},
           'cl429': dict(c429)}
    if opt.get('registered_mismatch'):
        reg['training']['training_targets'] += 1
    if opt.get('registered_incomplete'):
        del reg['cl429']['high_speed_records']
    out['registered'] = reg
    return out


def make_release(root, cfg, run_root, pkg_root, variant=None):
    """A complete synthetic release in the supplement-02 format (release.verify_release): run root, registered seed order,
    label-free inventory roots, every required item with its CREDENTIAL_<item>.json envelope and evidence files, the
    user-ruling record, a timestamp record naming the push commit and the ruling digest, CL308_ROOT_30.json, the final
    code manifest (deployed tree, loaded external modules, versions, configured inputs). Variants exercise each refusal."""
    import datetime
    import sys
    from womdr import release as REL
    vroot = os.path.join(root, variant or 'granted')
    ev_dir = os.path.join(vroot, 'evidence')
    when = (datetime.datetime.now().astimezone() - datetime.timedelta(hours=1)).isoformat(timespec='seconds')
    if variant == 'future_date':
        when = (datetime.datetime.now().astimezone() + datetime.timedelta(days=2)).isoformat(timespec='seconds')
    bound = {name: [] for name in REL.REQUIRED_RELEASE_ITEMS}
    pop = cfg['population']
    bound['cl250_label_free_controls_rows_001_004'] = [v for s in SEEDS for v in cfg['receipts'][str(s)].values()]
    bound['cl308_gates_all_seeds'] = [v for s in SEEDS for v in cfg['noise_gates'][str(s)].values()] + \
        [e for w in cfg['noise']['waves'] for _, e in sorted(w.items()) if isinstance(e, list)]
    bound['cl308_root_seal'] = [cfg['noise_gates'][str(s)]['positive_seal'] for s in SEEDS]
    bound['stage_a_census_and_exception_manifest'] = [pop['eval_conversion'], pop['eval_input'],
                                                      [os.path.join(cfg['formal_root'], cfg['excluded'][0]), cfg['excluded'][1]]]
    bound['training_completion'] = [pop['training_summary'], pop['training_aggregate']] + \
        [pop['training_config'][str(s)] for s in SEEDS]
    bound['cl429_tables_bound'] = [[os.path.join(cfg['cl429']['dir'], 'TABLES_SHA256SUMS.txt'), cfg['cl429']['list_sha256']]]

    def evid(name, text):
        p = os.path.join(ev_dir, name)
        return [p, put(p, text.encode('utf-8'))]
    if variant == 'unbound_input':                  # a consistent envelope whose evidence is not the configured file
        bound['cl429_tables_bound'] = [evid('CL429_OTHER_LIST.txt', 'another table list\n')]
    r30 = dict(cfg['noise']['_root30'])
    if variant == 'root30_incomplete':
        r30 = dict(r30, sets=r30['sets'][:-1])
    bound['cl308_root_seal'].append(evid('CL308_ROOT_30.json', json.dumps(r30, sort_keys=True)))
    ckpt_text = json.dumps({str(s): REL.REGISTERED_CHECKPOINTS[s] for s in SEEDS}, sort_keys=True)
    if variant == 'checkpoint_evidence':
        ckpt_text = 'checkpoints listed elsewhere'
    bound['checkpoints'].append(evid('CHECKPOINTS.json', ckpt_text))
    bound['scientific_freeze'].append(evid('SCIENTIFIC_FREEZE_PUSH.txt', 'push %s\n' % REL.SCIENTIFIC_FREEZE_COMMIT))
    bound['governing_specifications'].append(evid('GOVERNING.txt', 'reader spec %s\n' % REL.READER_SPEC_SHA256))
    for rel_, _ in REL.PB.evidence_files():                       # supplement 10: exact copies as evidence
        if variant == 'projection_evidence' and rel_ == REL.PB.DOCS['freeze_record'][0]:
            continue
        with open(os.path.join(pkg_root, rel_), 'rb') as f:
            copy_ = os.path.join(ev_dir, os.path.basename(rel_))
            bound['governing_specifications'].append([copy_, put(copy_, f.read())])
    tree = REL.code_tree(pkg_root)
    ext = {}
    for entry in os.environ.get('PYTHONPATH', '').split(os.pathsep):
        if entry and os.path.isdir(entry) and not os.path.realpath(entry).startswith(os.path.realpath(pkg_root)):
            for d, _, files in os.walk(entry):
                for f in files:
                    if f.endswith('.py'):
                        p = os.path.realpath(os.path.join(d, f))
                        ext[p] = sha(open(p, 'rb').read())
    import numpy
    versions = {'python': sys.version.split()[0]}
    import warnings
    for mod in ('numpy', 'scipy', 'sklearn', 'pandas', 'omegaconf', 'yaml', 'h5py', 'joblib', 'threadpoolctl',
                'packaging'):
        try:
            __import__(mod)
        except Exception:
            pass
    with warnings.catch_warnings():
        warnings.simplefilter('ignore')
        for nm_, m_ in list(sys.modules.items()):                # every third-party module loaded at this point
            f_ = getattr(m_, '__file__', None) or ''
            if '.' not in nm_ and isinstance(getattr(m_, '__version__', None), str) and \
                    ('site-packages' in f_ or 'dist-packages' in f_):
                versions[nm_] = m_.__version__
    inputs = REL.cfg_inputs(cfg)
    if variant == 'code_manifest':
        inputs = dict(inputs, **{'/extra/input': '0' * 64})
    files = dict(tree, **ext)
    man_text = json.dumps({'files': files, 'inputs': inputs, 'versions': versions}, sort_keys=True)
    bound['final_code_freeze'].append(evid('FINAL_CODE_MANIFEST.json', man_text))
    for nm in ('standin_pass', 'independent_recomputation', 'scorer_equivalence'):
        bound[nm].append(evid('%s_EVIDENCE.json' % nm.upper(), json.dumps({'checks': 10, 'failed': 0, 'item': nm})))
    bound['release_for_this_read'].append(evid('RELEASE_FOR_THIS_READ.txt', 'run root %s\n' % run_root))
    bound['fresh_run_state'].append(evid('FRESH_RUN_STATE.txt', 'run root %s fresh\n' % run_root))
    ident = {'checkpoints': {'final_checkpoint_sha256': {str(s): REL.REGISTERED_CHECKPOINTS[s] for s in SEEDS}},
             'scientific_freeze': {'push_commit': REL.SCIENTIFIC_FREEZE_COMMIT},
             'governing_specifications': {'reader_spec_sha256': REL.READER_SPEC_SHA256,
                                          'addendum_sha256': (cfg.get('addendum') or [None, None])[1],
                                          'projection_sign': REL.PB.release_identity()},
             'final_code_freeze': {'files': files, 'inputs': inputs, 'versions': versions,
                                   'manifest_sha256': sha(man_text.encode('utf-8'))},
             'release_for_this_read': {'run_root': run_root}, 'fresh_run_state': {'run_root': run_root}}
    for nm in ('standin_pass', 'independent_recomputation', 'scorer_equivalence'):
        ident[nm] = {'result': 'pass', 'checks_failed': 0, 'checks_total': 10, 'evidence_sha256': bound[nm][-1][1]}
    if variant == 'projection_identity':
        ident['governing_specifications']['projection_sign'] = dict(REL.PB.release_identity(),
                                                                    freeze_record_sha256='0' * 64)
    if variant == 'wrong_run_root':
        ident['fresh_run_state'] = {'run_root': run_root + '_other'}
    items = {}
    for name in REL.REQUIRED_RELEASE_ITEMS:
        ent = []
        for p, h in bound[name]:
            if {'path': p, 'sha256': h} not in ent:
                ent.append({'path': p, 'sha256': h})
        env = {'item': name, 'status': 'fail' if (variant == 'envelope_status' and name == 'checkpoints') else 'pass',
               'date': when, 'evidence_sha256': sorted(e['sha256'] for e in ent), 'identities': ident.get(name, {})}
        if name in REL.PER_SEED_ITEMS:
            env['seeds'] = list(SEEDS) if not (variant == 'seed_coverage' and name == 'checkpoints') else list(SEEDS[:2])
        cp = os.path.join(vroot, 'credentials', 'CREDENTIAL_%s.json' % name)
        ent.append({'path': cp, 'sha256': put(cp, json.dumps(env, sort_keys=True).encode('utf-8'))})
        items[name] = ent
    rp = os.path.join(vroot, 'USER_RELEASE_RULING.md')
    rul = {'path': rp, 'sha256': put(rp, 'Synthetic release ruling for the stand-in rehearsal.\n'.encode('utf-8'))}
    commit = hashlib.sha1(b'synthetic push').hexdigest()
    ts_text = 'timestamp record\npush %s\nruling %s\n' % (commit, rul['sha256'])
    if variant == 'timestamp_unbound':
        ts_text = 'timestamp record\npush %s\n' % commit
    tp = os.path.join(vroot, 'TIMESTAMP_RECORD.txt')
    tsr = {'path': tp, 'sha256': put(tp, ts_text.encode('utf-8'))}
    lf = [os.path.join(vroot), cfg['formal_root'], os.path.dirname(os.path.dirname(cfg['noise']['waves'][0]['gates_dir'])),
          cfg['cl429']['dir'],
          os.path.dirname(pop['training_summary'][0]), os.path.dirname(os.path.dirname(
              cfg['receipts'][str(SEEDS[0])]['verification'][0]))]
    rel = {'read': 'WOMD single evaluation read (synthetic rehearsal)', 'run_root': run_root, 'seed_order': list(SEEDS),
           'label_free_roots': lf, 'items': items, 'user_release_ruling': rul, 'timestamp_record': tsr,
           'push_commit': commit}
    if variant == 'item_mismatch':
        rel['items']['checkpoints'][0]['sha256'] = '0' * 64
    elif variant == 'ruling_missing':
        del rel['user_release_ruling']
    elif variant == 'bad_commit':
        rel['push_commit'] = 'not-a-commit'
    elif variant == 'missing_item':
        del rel['items']['scorer_equivalence']
    elif variant == 'outside_inventory':
        rel['label_free_roots'] = [x for x in lf if x != cfg['cl429']['dir']]
    elif variant == 'seed_order':
        rel['seed_order'] = list(SEEDS[::-1])
    elif variant == 'protected_overlap':
        rel['label_free_roots'] = lf + [os.path.dirname(cfg['standin_truth'][0])]
    p = os.path.join(vroot, 'RELEASE_%s.json' % (variant or 'granted'))
    return p, put(p, json.dumps(rel, sort_keys=True, ensure_ascii=False).encode('utf-8'))
