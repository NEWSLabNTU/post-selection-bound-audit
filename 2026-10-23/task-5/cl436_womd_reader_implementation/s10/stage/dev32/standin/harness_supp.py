"""CL436 supplement 01, items 3-5 and the receipt wiring: checks that exercise production functions as the objects under
test (release verification, receipt binders, scoring kernel) against expectations written here.

- release: the granted branch (synthetic complete release, stand-in provider) and five refusal variants;
- row 269: counts recomputed here from the synthetic receipts and compared with READINGS / RESULTS;
- early array check (spec Noise class): the bound production scoring path with the ledger's own S0 Top-1 trajectory as
  truth and a fresh all-true mask gives exactly zero native loss and no positive gain on any action or noise row;
- real receipts on 241 (label-free): CL250 phase-B verification (rows 001-004), CL308 gate receipts and the population
  receipts parsed by the production binders with the registered counts.
"""
import csv
import hashlib
import json
import os

import numpy as np

from standin import ref_core as RC

SEEDS = (20261006, 20261007, 20261008)
TOL = 1e-9

REAL_CL250 = {20261006: '/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/VERIFICATION_PHASE_B.json',
              20261007: '/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/VERIFICATION_PHASE_B.json',
              20261008: '/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/VERIFICATION_PHASE_B_S3.json'}
REAL_CL308_GATES = '/home/thsxw/cl131/cl308_womd_noise_w1/work/gates'
REAL_CL308_COMMON = '/home/thsxw/cl131/cl308_womd_noise_w1/code/cl308_common.py'   # sha = pin's
REAL_CL308_CONFIG = '/home/thsxw/cl131/cl308_womd_noise_w1/code/cl308_config.json'  # sha = pin's (e713eff6)
REAL_CL308_SANDBOX = '/home/thsxw/cl131/cl308_womd_noise_w1/code/sandbox.sh'        # sha = pin's (83e468ad)
REAL_CACHE_WINDOWS = 'cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f'
REAL_CACHE_DIR = '/mnt/evo/thsxw/womd_eval/formal_v1/cache'
REAL_LEDGER_DIRS = {'20261006': '/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261006',
                    '20261007': '/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261007',
                    '20261008': '/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008'}
# CL308 wave-2 plan (wave2_plan/WAVE2_RUN_PLAN.md 0dfcb4ea, section 3.5 / 7): the 20261008 ledger digests and the three
# proposed wave-2 files (bundled in the package under receipts_real/cl308_wave2_proposed/, digests checked at build)
REAL_LEDGER_08 = {'header_sha256': 'f9878fb40e41ceb8e990df0908bfb97f5c5599b08c2340ed969604a24d98165c',
                  'index_sha256': '377c0ffb857496769b7cd9d25ab4eb2c0deb10ac4451ff3859ffc6a93bdfa616',
                  'identities_sha256': '018e82f10d4fa7db33a94952b3631d8101fe3c38fdbb68cfe3faa46d732091c5'}
PROPOSED_W2 = {'cl308_common.py': '6918ead2ad4d660dbf98a088920711b938700fada36f1febb58abf168ff8eed7',
               'cl308_config.json': 'd6fb735716872cca6d8cc2e23060c9f8141e5a8bf448a6ba28bea390d8a125b0',
               'sandbox.sh': 'c43347ad8372d869ccc31b6d26dc2148480dcd8b0fe6ba69c681a0769aaf993f'}
REAL_EVAL = {'eval_conversion': '/mnt/evo/thsxw/womd_eval/formal_v1/CONVERSION_SUMMARY.json',
             'eval_input': '/mnt/evo/thsxw/womd_eval/formal_v1/INPUT_SUMMARY.json'}
# registered counts (spec row 269; B:12-13; B2:7-9; StageA:9-11) and roster totals (CL250 / CL308 EXPECT)
REGISTERED = {'training': {'shards': 100, 'raw_scenes': 48379, 'conversion_failures': 0, 'native_exclusions': 69,
                           'retained_scenes': 48310, 'training_targets': 486484, 'steps_per_epoch': 3801,
                           'updates_per_seed': 380100},
              'evaluation': {'shards': 20, 'raw_scenes': 5867, 'conversion_failures': 0, 'native_exclusions': 9,
                             'cached': 5858}}
REAL_WINDOWS, REAL_DELETIONS, REAL_PRENATIVE, REAL_EXCLUDED = 5858, 77678, 5867, 9
REAL_TRAIN_CONFIG = {20261006: '/home/thsxw/womd_training/cl213/restart_v2/womd-s20261006-v2/configs/womd-s20261006-v2.json',
                     20261007: '/home/thsxw/womd_training/cl213/restart_v2/womd-s20261007-v2/configs/womd-s20261007-v2.json'}
REAL_LEDGERS = {   # CL308 LEDGER_SHA (cl308_common.py:120-127); seed 20261008 is not in wave 1
    '20261006': {'header_sha256': '54f2277a5b8521217dc2f8d066ecbfa7f2c8d6f6ec33746932b5260d4e841fe1',
                 'index_sha256': 'a540ac6f084f4ca96a01b39f148b343a2d430fea234e9d567174e7492bb9dba9',
                 'identities_sha256': '018e82f10d4fa7db33a94952b3631d8101fe3c38fdbb68cfe3faa46d732091c5'},
    '20261007': {'header_sha256': 'd1a0bd25ac81db95f7bac65dc919f5a87805a1f3e3580cb7baffa8eafca1f307',
                 'index_sha256': 'e312c05e1b2de6e4a1e1592887542d2357003989f69e6018c898ab6938b682eb',
                 'identities_sha256': '018e82f10d4fa7db33a94952b3631d8101fe3c38fdbb68cfe3faa46d732091c5'},
    '20261008': {'header_sha256': None, 'index_sha256': None, 'identities_sha256': None}}


def rd_json(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def sha(p):
    with open(p, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def close(a, b, tol=TOL):
    if a is None or b is None:
        return a is None and b is None
    return abs(float(a) - float(b)) <= tol                    # absolute (supplement 02 finding 18)


# ------------------------------------------------------------------------------------------------ release
def release_checks(root, cfg, code):
    """Finding 2: the granted release verifies; each altered release is refused before any lookup with its own reason."""
    from standin.cohort import make_release
    from womdr.common import ReleaseRefused
    from womdr.provider import Boundary
    from womdr.release import match_manifest, verify_release
    chk, ev = {}, {}
    d = os.path.join(root, 'release_variants')
    run_root = os.path.realpath(os.path.join(d, 'run_root'))
    os.makedirs(run_root, exist_ok=True)
    p, h = make_release(d, cfg, run_root, code)
    rel = verify_release(p, h, cfg, run_root, 'standin')
    s_ = rel.record()
    chk['release_granted_verifies'] = s_['release_sha256'] == h and len(s_['items']) == 15 and \
        s_['push_commit'] == hashlib.sha1(b'synthetic push').hexdigest() and s_['run_root'] == run_root
    try:
        match_manifest(rel, dict(cfg, stages=['arms', 'item12', 'noise', 'projection_sign']), code)
        chk['release_code_manifest_matches_loaded_code'] = True
    except ReleaseRefused as e:
        chk['release_code_manifest_matches_loaded_code'] = False
        ev['manifest'] = e.detail
    for variant, want in (('item_mismatch', 'item file absent or digest mismatch'),
                          ('ruling_missing', 'user release ruling absent'),
                          ('bad_commit', 'timestamp push commit absent or malformed'),
                          ('missing_item', 'required item absent'),
                          ('unbound_input', 'release does not bind the configured input'),
                          ('timestamp_unbound', 'timestamp record does not name the push commit and the ruling'),
                          ('envelope_status', 'credential content, status, date or evidence'),
                          ('future_date', 'credential content, status, date or evidence'),
                          ('seed_coverage', 'credential does not cover all three seeds'),
                          ('checkpoint_evidence', 'checkpoint evidence does not name the registered digests'),
                          ('root30_incomplete', 'CL308 root does not list the 30 sets'),
                          ('wrong_run_root', 'credential names another run root'),
                          ('outside_inventory', 'item path outside the label-free inventory'),
                          ('seed_order', 'release seed order differs from the registered order'),
                          ('projection_identity', 'projection-sign binding identities'),
                          ('projection_evidence', 'projection-sign freeze record or amendment not bound'),
                          ('protected_overlap', 'label-free inventory overlaps a protected location')):
        vp, vh = make_release(d, cfg, run_root, code, variant)
        try:
            verify_release(vp, vh, cfg, run_root, 'standin')
            ev[variant] = 'NOT REFUSED'
            chk['release_%s_refused' % variant] = False
        except ReleaseRefused as e:
            ev[variant] = e.detail
            chk['release_%s_refused' % variant] = e.detail.startswith(want)
    vp, vh = make_release(d, cfg, run_root, code, 'code_manifest')
    try:
        match_manifest(verify_release(vp, vh, cfg, run_root, 'standin'),
                       dict(cfg, stages=['arms', 'item12', 'noise', 'projection_sign']), code)
        chk['release_code_manifest_input_mismatch_refused'] = False
    except ReleaseRefused as e:
        chk['release_code_manifest_input_mismatch_refused'] = e.detail.startswith('configured inputs differ')
    try:
        match_manifest(rel, dict(cfg, stages=['arms', 'item12']), code)
        chk['release_missing_stage_refused'] = False
    except ReleaseRefused as e:
        chk['release_missing_stage_refused'] = e.detail.startswith('mandatory stages')
    try:
        match_manifest(rel, dict(cfg, stages=['arms', 'item12', 'noise']), code)
        chk['release_missing_projection_stage_refused'] = False
    except ReleaseRefused as e:
        chk['release_missing_projection_stage_refused'] = e.detail.startswith('mandatory stages')
    for nm, fn in (('detached_digest_mismatch', lambda: verify_release(p, '0' * 64, cfg, run_root, 'standin')),
                   ('other_run_root', lambda: verify_release(p, h, cfg, os.path.join(d, 'elsewhere'), 'standin'))):
        try:
            fn()
            chk['release_%s_refused' % nm] = False
        except ReleaseRefused as e:
            chk['release_%s_refused' % nm] = True
    snap = Boundary.snapshot()
    chk['release_checks_no_real_construction'] = snap['real_constructed'] == 0 and snap['real_lookups'] == 0
    return chk, ev


def release_granted_cohort(root, name, run, release):
    """The granted branch through the production entry in stand-in mode: every seed verifies the release itself, the
    first seed writes run/RELEASE.json and the later seeds verify it, each seed scans its synthetic source once and no
    real provider is constructed."""
    chk = {}
    p, h = release
    rr = rd_json(os.path.join(run, 'run', 'RELEASE.json'))
    for s in SEEDS:
        st = rd_json(os.path.join(run, 'seed', str(s), 'INPUT_STATUS.json'))
        agg = rd_json(os.path.join(run, 'seed', str(s), 'SEED_AGGREGATES.json'))
        b = st['boundary']
        chk['release_granted_seed_%d' % s] = st['state'] == 'complete' and rr['release_sha256'] == h and \
            agg['release']['release_sha256'] == h and b['real_constructed'] == 0 and b['real_lookups'] == 0 and \
            b['synthetic_scans'] == {str(s): 1}
    chk['release_granted_joint_complete'] = os.path.exists(os.path.join(run, 'joint', 'DONE'))
    return chk


# ------------------------------------------------------------------------------------------------ row 269
def population_check(cfg, run):
    pop = cfg['population']
    conv, inp = rd_json(pop['eval_conversion'][0]), rd_json(pop['eval_input'][0])
    summ, agg = rd_json(pop['training_summary'][0]), rd_json(pop['training_aggregate'][0])
    sh = agg['shards']
    reasons = {}
    for x in sh:
        for k, v in x['skip_categories'].items():
            reasons[k] = reasons.get(k, 0) + v
    tr = {'shards': len(sh), 'raw_scenes': sum(x['scenarios'] for x in sh), 'converted': sum(x['converted'] for x in sh),
          'native_exclusions': sum(x['preprocess_skipped'] for x in sh), 'training_targets': sum(x['samples'] for x in sh),
          'batch': rd_json(pop['training_config'][str(SEEDS[0])][0])['fields']['train_batch_size']['value'],
          'epochs': rd_json(pop['training_config'][str(SEEDS[0])][0])['fields']['max_epochs']['value'],
          'steps_per_epoch': summ['steps_per_epoch']}
    tr['conversion_failures'] = tr['raw_scenes'] - tr['converted']
    tr['retained_scenes'] = tr['converted'] - tr['native_exclusions']
    tr['updates_per_seed'] = tr['steps_per_epoch'] * tr['epochs']
    ev = {'shards': conv['shards'], 'raw_scenes': conv['scenarios'], 'converted': conv['converted'],
          'conversion_failures': conv['failures'], 'windows_before_native': inp['windows_before'],
          'native_exclusions': inp['excluded_empty_masks'], 'cached': inp['windows_after']}
    rd = rd_json(os.path.join(run, 'joint', 'READINGS.json'))['population']
    res = [r for r in csv.DictReader(open(os.path.join(run, 'joint', 'RESULTS.csv'), encoding='utf-8')) if r['row'] == '269']
    rows = {r['quantity']: r['point'] for r in res}
    ok = all(rd['training'][k] == v for k, v in tr.items()) and all(rd['evaluation'][k] == v for k, v in ev.items())
    ok = ok and sorted(map(tuple, rd['training']['native_exclusions_by_reason'])) == sorted(reasons.items())
    ok = ok and all(int(float(rows['training|%s' % k])) == v for k, v in tr.items()) and \
        all(int(float(rows['evaluation|%s' % k])) == v for k, v in ev.items())
    el, _ = RC.Cohort(cfg).eligibility()                     # own eligibility census of the synthetic cohort
    ok = ok and rd['read_census'] == {k: el[k] for k in ('C', 'F', 'cap', 'n')} and \
        all(int(float(rows['evaluation|final_census_%s' % k])) == el[k] for k in ('C', 'F', 'cap', 'n'))
    reg = pop['registered']
    ok_reg = all(rd['training'][k] == v for k, v in reg['training'].items() if k != 'native_exclusions_by_reason') and \
        all(rd['evaluation'][k] == v for k, v in reg['evaluation'].items()) and \
        all(rd['cl429_training_ego_records'][str(s)] == reg['cl429']['records'] and
            rd['cl429_fast_records'][str(s)] == reg['cl429']['fast_records'] == 31736 and
            rd['cl429_high_speed_records'][str(s)] == reg['cl429']['high_speed_records'] == 19468 for s in SEEDS)
    t = rd_json(os.path.join(cfg['cl429']['dir'], 'C_TRAIN_%d_META.json' % SEEDS[0]))
    tb = rd_json(os.path.join(cfg['cl429']['dir'], 'TABLE_12B_%d.json' % SEEDS[0]))
    ok_reg = ok_reg and sum(t['layer_counts']) == 31736 and len(set(t['layer_counts'])) > 1 and \
        tb['cells_count']['P3=mid'] + tb['cells_count']['P3=high'] == 31736
    return {'population_row269_from_receipts': bool(ok), 'population_registered_compared': rd['registered_compared'] is True,
            'population_complete_registered_expectation_incl_cl429': bool(ok_reg)}


# ------------------------------------------------------------------------------------------------ early array check
def early_array_check(cfg):
    """Spec Noise class: S0 Top-1 as truth, fresh all-true mask -> exactly zero native loss, no positive gain on any
    action (original ledgers, N2 ledgers with their own S0') or noise row (N1/N1b against the original S0)."""
    from womdr.seed_main import bound_modules
    from womdr import scoring as SG
    SCORING, ES, _ = bound_modules(cfg)
    co = RC.Cohort(cfg)
    mask = np.ones(30, dtype=bool)
    cnt = {'ledger_windows': 0, 'ledger_actions': 0, 'noise_rows': 0, 'n2_windows': 0, 'n2_actions': 0}
    zero_native, no_pos = True, True
    for s in SEEDS:
        for r in co.cache_rows:
            w = r['scenario_id']
            m = co.meta[w]
            z = co.ledger(s, w)
            k0 = int(np.argmax(np.asarray(z['probs'][0], dtype=np.float64)))
            gt = np.asarray(z['traj'][0][k0][:30, :2], dtype=np.float64)
            sc = SG.score_ledger_window(SCORING, ES, z, w, m['slot_ids'], m['cand_ids'], gt, mask, per_mode=False)
            zero_native &= float(sc['J'][0]) == 0.0
            no_pos &= bool(np.all(np.asarray(sc['D'], dtype=np.float64) <= 0.0))
            cnt['ledger_windows'] += 1
            cnt['ledger_actions'] += len(sc['J'])
            for method in ('N1', 'N1b'):
                for ai in range(4):
                    zn = co.noise(s, method, ai, w)
                    if zn is None:
                        continue
                    J = np.asarray(SG.draw_row_ades(ES, zn['traj'], zn['probs'], gt, mask), dtype=np.float64)
                    no_pos &= bool(np.all(0.0 - J <= 0.0))
                    cnt['noise_rows'] += len(J)
            for ei in range(2):
                z2 = co.noise(s, 'N2', ei, w)
                k2 = int(np.argmax(np.asarray(z2['probs'][0], dtype=np.float64)))
                gt2 = np.asarray(z2['traj'][0][k2][:30, :2], dtype=np.float64)
                s2 = SG.score_ledger_window(SCORING, ES, z2, w, m['slot_ids'], m['cand_ids'], gt2, mask, per_mode=False)
                zero_native &= float(s2['J'][0]) == 0.0
                no_pos &= bool(np.all(np.asarray(s2['D'], dtype=np.float64) <= 0.0))
                cnt['n2_windows'] += 1
                cnt['n2_actions'] += len(s2['J'])
    return {'early_array_zero_native_loss': bool(zero_native), 'early_array_no_positive_gain': bool(no_pos)}, cnt


# ------------------------------------------------------------------------------------------------ real receipts on 241
def real_format_checks():
    """Supplement 05 on the REAL pinned wave-1 sandbox.sh (83e468ad) and cl308_config.json (e713eff6): a plausible
    wave-2 edit that only adds 20261008 (variables after CK7/CF7, the phase_b_s3 ledger bound onto the in-sandbox
    location the producer reads, checkpoint and training-configuration binds; one seed block) is accepted, and the same
    edit plus one unrelated bind, a changed earlier line or a changed 20261007 value is refused. The 20261008 checkpoint
    path is hypothetical (the real one arrives with the wave-2 cl308_common.py); the ledger directory is the real one."""
    from womdr import receipts as RCP
    from womdr.common import Stop
    with open(REAL_CL308_SANDBOX, encoding='utf-8') as f:
        sb = f.read()
    with open(REAL_CL308_CONFIG, encoding='utf-8') as f:
        cf = f.read()
    tr = '/home/thsxw/womd_training/cl213/restart_v2'
    ck8 = tr + '/womd-s20261008-v2/runtime/womd-s20261008-v2/checkpoints/epoch=100-hypothetical.ckpt'
    cf8 = tr + '/womd-s20261008-v2/configs/womd-s20261008-v2.json'
    led8 = '/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008'

    def after(text, pred, new_line):
        lines = text.split('\n')
        k = [i for i, l in enumerate(lines) if pred(l)]
        assert len(k) == 1, new_line
        lines.insert(k[0] + 1, new_line)
        return '\n'.join(lines)
    w2 = after(sb, lambda l: l.startswith('CK7='),
               'CK8=$TRAIN/womd-s20261008-v2/runtime/womd-s20261008-v2/checkpoints/epoch=100-hypothetical.ckpt')
    w2 = after(w2, lambda l: l.startswith('CF7='), 'CF8=$TRAIN/womd-s20261008-v2/configs/womd-s20261008-v2.json')
    w2 = after(w2, lambda l: '"$LEDGER/ledger_20261007" "$LEDGER/ledger_20261007"' in l,
               '   --ro-bind %s "$LEDGER/ledger_20261008"' % led8)
    w2 = after(w2, lambda l: '--ro-bind "$CF7" "$CF7"' in l, '   --ro-bind "$CK8" "$CK8" --ro-bind "$CF8" "$CF8"')

    def sand(text):
        try:
            return RCP.compare_sandbox(sb, text, '20261008', ('20261006', '20261007'), ck8, cf8, led8)
        except Stop as e:
            return e.detail
    bad = 'sandbox.sh adds a line other than a binding of the new seed ledger, checkpoint or training configuration'
    chk = {'s05_real_sandbox_accepts_seed3_only_edit': sand(w2) == 4,
           's05_real_sandbox_refuses_unrelated_bind': sand(after(
               w2, lambda l: l.startswith('   --ro-bind "$CK8"'), '   --ro-bind /etc/hostname /etc/hostname')) == bad,
           's05_real_sandbox_refuses_changed_earlier_line': sand(w2.replace(
               'the two formal ledger directories', 'the three formal ledger directories', 1)) ==
           'sandbox.sh changes, removes or reorders an earlier line',
           's05_real_sandbox_refuses_ledger_from_other_seed': sand(w2.replace(
               '--ro-bind %s "$LEDGER/ledger_20261008"' % led8,
               '--ro-bind "$LEDGER/ledger_20261007" "$LEDGER/ledger_20261008"', 1)) == bad}

    def conf(mut):
        d = json.loads(cf)
        d['binds']['20261008'] = dict(d['binds']['20261007'], path=cf8, sha256='9' * 64)
        mut(d)
        try:
            RCP.compare_config(cf, json.dumps(d, indent=1, sort_keys=True) + '\n', '20261008', '20261007',
                               (cf8, '9' * 64))
            return 'pass'
        except Stop as e:
            return e.detail
    chk['s05_real_config_accepts_seed3_block'] = conf(lambda d: None) == 'pass'
    chk['s05_real_config_refuses_changed_20261007_value'] = conf(
        lambda d: d['binds']['20261007'].__setitem__('sha256', '7' * 64)) == \
        'cl308_config.json is not the earlier file with one seed block added'
    return chk


def real_wave2_proposed_check(root):
    """Supplement 06 positive case on 241: a second wave built from CL308's three proposed real files in the plan's
    section 3.5 layout must be accepted. Under <root>/s06_proposed_layout:
    - gates_wave1/ = byte copies of the real wave-1 gate files (pin 4da65dcd, GUARD record, identity map, receipts,
      20261006 seal and manifest); gates_wave1/code_wave1/ = copies of the three pinned wave-1 files;
    - code/ = the proposed cl308_common.py, cl308_config.json, sandbox.sh; gates/ = a wave-2 pin derived from the wave-1
      pin as cl308_gpu.py:417-432 writes it (the three proposed digests, stage.sh at the RESUME7 version, config = the
      proposed cl308_config.json; ROSTER / K / PSEUDOTRUTH receipt digests are placeholders, those receipts do not exist
      yet), the wave-2 identity map = the wave-1 rows with 20261008's formal shards from its real ledger INDEX.json, and a
      deviation record naming both common digests;
    - the 20261008 ledger configured at its real directory (phase_b_s3).
    Expected: both waves load, the new seed is 20261008, five sandbox lines inserted; 20261006 binds every receipt
    through wave 1 at gates_wave1; its Seal selects wave 1 (partition re-hash skipped here -- real_preaccess runs it in
    full); a wave-2 pin whose config is not the proposed file, and a third stage.sh version, are refused."""
    import copy
    import shutil
    from womdr import inputs as IN
    from womdr import noise as NZ
    from womdr import receipts as RCP
    from womdr.common import Stop
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    prop = os.path.join(here, 'receipts_real', 'cl308_wave2_proposed')
    base = os.path.join(root, 's06_proposed_layout')
    g1, g2 = os.path.join(base, 'gates_wave1'), os.path.join(base, 'gates')
    c1, c2 = os.path.join(g1, 'code_wave1'), os.path.join(base, 'code')
    for d in (c1, g2, c2):
        os.makedirs(d)
    chk = {}

    def copy_in(src, dst):
        shutil.copyfile(src, dst)
        return sha(dst) == sha(src)
    names = ['CODE_PIN.json', 'GUARD_CHANGE_RECORD.json', 'IDENTITY_MAP.jsonl', 'GATE_ROSTER.json', 'GATE_P.json',
             'GATE_T.json', 'GATE_U.json', 'GATE_K.json', 'GATE_PSEUDOTRUTH.json', 'GATE_R_20261006.json',
             'GATE_V_20261006.json', 'SEED_SEAL_20261006.json', 'SEED_MANIFEST_20261006.jsonl']
    chk['s06_layout_wave1_copies_exact'] = all(copy_in(os.path.join(REAL_CL308_GATES, n), os.path.join(g1, n))
                                               for n in names)
    w1code = {f: os.path.join(os.path.dirname(REAL_CL308_COMMON), f) for f in RCP.SEED_FILES}
    chk['s06_layout_wave1_code_copies_exact'] = all(copy_in(p, os.path.join(c1, f)) for f, p in w1code.items())
    for f in RCP.SEED_FILES:
        shutil.copyfile(os.path.join(prop, f), os.path.join(c2, f))
    chk['s06_proposed_files_are_the_reviewed_ones'] = all(sha(os.path.join(c2, f)) == d for f, d in PROPOSED_W2.items())
    pin1 = rd_json(os.path.join(g1, 'CODE_PIN.json'))

    def jwrite(path, obj):
        with open(path, 'x', encoding='utf-8') as f:
            json.dump(obj, f, indent=1, sort_keys=True)
        return [path, sha(path)]
    ph = {n: hashlib.sha256(('placeholder wave-2 %s receipt (does not exist yet)' % n).encode()).hexdigest()
          for n in ('ROSTER', 'K', 'PSEUDOTRUTH')}
    pin2 = copy.deepcopy(pin1)
    pin2.update(pinned='constructed for the CL436 supplement 06 acceptance check',
                producer_files=dict(pin1['producer_files'], **PROPOSED_W2),
                all_code_sha256=dict(pin1['all_code_sha256'], **PROPOSED_W2, **{'stage.sh': RCP.STAGE_SH_VERSIONS[1]}),
                config=rd_json(os.path.join(c2, 'cl308_config.json')),
                gate_receipts=dict(pin1['gate_receipts'], **ph))
    pin2_ent = jwrite(os.path.join(g2, 'CODE_PIN.json'), pin2)
    led8 = dict(REAL_LEDGER_08, dir=REAL_LEDGER_DIRS['20261008'])
    idx_path = os.path.join(led8['dir'], 'INDEX.json')
    chk['s06_ledger08_index_is_the_registered_one'] = sha(idx_path) == led8['index_sha256']
    idx8 = {r['scenario_id']: r for r in rd_json(idx_path)}
    with open(os.path.join(g1, 'IDENTITY_MAP.jsonl'), encoding='utf-8') as f:
        rows = [json.loads(x) for x in f if x.strip()]
    for r in rows:
        r['formal_shards']['20261008'] = {'file': idx8[r['scenario_id']]['file'],
                                          'sha256': idx8[r['scenario_id']]['sha256']}
    ip = os.path.join(g2, 'IDENTITY_MAP.jsonl')
    with open(ip, 'x', encoding='utf-8') as f:
        f.write(''.join(json.dumps(r, sort_keys=True, separators=(',', ':'), ensure_ascii=False) + '\n' for r in rows))
    dp = os.path.join(g2, 'DEVIATION_WAVE2.md')
    with open(dp, 'x', encoding='utf-8') as f:
        f.write('Plan A widened (supplement 05): wave 1 cl308_common.py %s, wave 2 cl308_common.py %s; constructed for '
                'the CL436 acceptance check.\n' % (sha(w1code['cl308_common.py']), PROPOSED_W2['cl308_common.py']))

    def ent(p):
        return [p, sha(p)]
    wave1 = {'name': 'wave1', 'gates_dir': g1, 'data_dir': os.path.join(os.path.dirname(REAL_CL308_GATES), 'data'),
             'code_pin': ent(os.path.join(g1, 'CODE_PIN.json')), 'identity_map': ent(os.path.join(g1, 'IDENTITY_MAP.jsonl')),
             'common_py': ent(os.path.join(c1, 'cl308_common.py')), 'config_json': ent(os.path.join(c1, 'cl308_config.json')),
             'sandbox_sh': ent(os.path.join(c1, 'sandbox.sh')), 'guard_change': ent(os.path.join(g1, 'GUARD_CHANGE_RECORD.json'))}
    wave2 = {'name': 'wave2', 'gates_dir': g2, 'data_dir': wave1['data_dir'], 'code_pin': pin2_ent,
             'identity_map': ent(ip), 'common_py': ent(os.path.join(c2, 'cl308_common.py')),
             'config_json': ent(os.path.join(c2, 'cl308_config.json')), 'sandbox_sh': ent(os.path.join(c2, 'sandbox.sh')),
             'deviation': ent(dp)}
    spec06 = {k: ent(os.path.join(g1, f)) for k, f in (
        ('ROSTER', 'GATE_ROSTER.json'), ('P', 'GATE_P.json'), ('T', 'GATE_T.json'), ('U', 'GATE_U.json'),
        ('K', 'GATE_K.json'), ('pseudo_reference_array', 'GATE_PSEUDOTRUTH.json'), ('R', 'GATE_R_20261006.json'),
        ('V', 'GATE_V_20261006.json'), ('positive_seal', 'SEED_SEAL_20261006.json'), ('code_pin', 'CODE_PIN.json'),
        ('guard_change', 'GUARD_CHANGE_RECORD.json'))}
    ledgers = {s: dict(REAL_LEDGERS[s], dir=REAL_LEDGER_DIRS[s]) for s in ('20261006', '20261007')}
    ledgers['20261008'] = led8
    cfg = {'noise': {'cache_windows_sha256': REAL_CACHE_WINDOWS, 'waves': [wave1, wave2],
                     'seal_sha256': {'20261006': spec06['positive_seal'][1]}},
           'ledgers': ledgers, 'noise_gates': {'20261006': spec06}}

    def outcome(c, fn):
        try:
            return fn(c)
        except Stop as e:
            return (e.category, e.detail)
    waves = outcome(cfg, RCP.load_waves)
    chk['s06_proposed_wave2_accepted'] = isinstance(waves, list) and len(waves) == 2 and \
        waves[1].get('new_seed') == '20261008' and waves[1].get('sandbox_inserted_lines') == 5
    tot = {'windows': REAL_WINDOWS, 'sum_k': REAL_DELETIONS, 'sum_L': 167450, 'sum_kL': 2344300,
           'replaceable': 4972, 'n2_actions': 2427836}           # CL308 EXPECT (cl308_common.py:136-141)

    def bind06(c):
        RCP.same_pin_all_seeds(c)
        g = RCP.bind_noise_gates(c['noise_gates']['20261006'], 20261006, tot, c)
        return 'pass' if all(v['status'] == 'pass' for v in g.values()) else 'gate_not_passed'
    chk['s06_proposed_layout_20261006_binds_through_wave1'] = outcome(cfg, bind06) == 'pass'
    cache = IN.Cache({'dir': REAL_CACHE_DIR, 'index_sha256': REAL_CACHE_WINDOWS, 'expected_n': REAL_WINDOWS})
    metas = {w: cache.load(i, arrays=False)[0] for i, w in enumerate(cache.ids)}
    orig = NZ.Seal._verify_partition
    NZ.Seal._verify_partition = lambda self, method, ai, seal: {'skipped': True}
    try:
        sl = outcome(cfg, lambda c: NZ.Seal(c['noise'], 20261006, c, cache, metas, None))
    finally:
        NZ.Seal._verify_partition = orig
    chk['s06_proposed_layout_seal_selects_wave1'] = not isinstance(sl, tuple) and \
        os.path.realpath(sl.gates) == os.path.realpath(g1) and sl.data == wave1['data_dir']
    bad_cfg = copy.deepcopy(pin2)
    bad_cfg['config'] = pin1['config']
    c_bad = copy.deepcopy(cfg)
    c_bad['noise']['waves'][1]['code_pin'] = jwrite(os.path.join(g2, 'CODE_PIN_config_of_wave1.json'), bad_cfg)
    chk['s06_proposed_refuses_pin_config_of_wave1'] = outcome(c_bad, RCP.load_waves) == \
        ('receipt_binding', 'wave 2 pin config differs from its cl308_config.json')
    bad_st = copy.deepcopy(pin2)
    bad_st['all_code_sha256']['stage.sh'] = hashlib.sha256(b'a third stage.sh').hexdigest()
    c_bad = copy.deepcopy(cfg)
    c_bad['noise']['waves'][1]['code_pin'] = jwrite(os.path.join(g2, 'CODE_PIN_stage_third.json'), bad_st)
    chk['s06_proposed_refuses_third_stage_sh'] = outcome(c_bad, RCP.load_waves) == \
        ('receipt_binding', 'stage.sh is not one of the two known versions')
    return chk


def real_receipts_check():
    from womdr import receipts as RCP
    from womdr.common import Stop
    chk, ev = {}, {'cl250': {}, 'cl308': {}, 'population': None}
    for s, p in REAL_CL250.items():
        if not os.path.isfile(p):
            ev['cl250'][s] = 'absent'
            chk['real_cl250_controls_%d' % s] = False
            continue
        ctl = RCP.bind_controls({'verification': [p, sha(p)]}, s, REAL_WINDOWS, REAL_DELETIONS)
        ev['cl250'][s] = {k: v['status'] for k, v in ctl.items()}
        chk['real_cl250_controls_%d' % s] = all(v['status'] == 'pass' for v in ctl.values())
    # supplement 04: wave 1 configured as for the real read; the six reused shared receipts are accepted under the GUARD
    # record (receipts.code_matches_pin); R / V / seal under the pin. 20261006 must pass the binding completely; a seed
    # whose receipts CL308 has not yet produced stops at the first absent one (20261007: its seal; 20261008: wave 2).
    work = os.path.dirname(REAL_CL308_GATES)

    def gent(f):
        p = os.path.join(REAL_CL308_GATES, f)
        return [p, sha(p)] if os.path.isfile(p) else None
    wave1 = {'name': 'wave1', 'gates_dir': REAL_CL308_GATES, 'data_dir': os.path.join(work, 'data'),
             'code_pin': gent('CODE_PIN.json'), 'identity_map': gent('IDENTITY_MAP.jsonl'),
             'common_py': [REAL_CL308_COMMON, sha(REAL_CL308_COMMON)],
             'config_json': [REAL_CL308_CONFIG, sha(REAL_CL308_CONFIG)],
             'sandbox_sh': [REAL_CL308_SANDBOX, sha(REAL_CL308_SANDBOX)], 'guard_change': gent('GUARD_CHANGE_RECORD.json')}
    rcfg = {'noise': {'cache_windows_sha256': REAL_CACHE_WINDOWS, 'waves': [wave1]}, 'ledgers': REAL_LEDGERS}
    tot = {'windows': REAL_WINDOWS, 'sum_k': REAL_DELETIONS, 'sum_L': 167450, 'sum_kL': 2344300,
           'replaceable': 4972, 'n2_actions': 2427836}           # CL308 EXPECT (cl308_common.py:136-141)
    try:
        waves = RCP.load_waves(rcfg)
        ev['cl308_waves'] = {'pin': waves[0]['pin_sha'], 'common': waves[0]['common_sha'],
                             'identity_map': waves[0]['imap_sha'], 'guard_change': waves[0]['guard_sha'],
                             'guard_reused': sorted(waves[0]['guard']['reused_receipts'])}
        chk['real_cl308_wave1_loaded'] = True
    except Stop as e:
        ev['cl308_waves'] = {'refused': e.category, 'detail': e.detail}
        chk['real_cl308_wave1_loaded'] = False
    for s in SEEDS:
        files = {'ROSTER': 'GATE_ROSTER.json', 'P': 'GATE_P.json', 'T': 'GATE_T.json', 'U': 'GATE_U.json',
                 'K': 'GATE_K.json', 'pseudo_reference_array': 'GATE_PSEUDOTRUTH.json', 'R': 'GATE_R_%d.json' % s,
                 'V': 'GATE_V_%d.json' % s, 'positive_seal': 'SEED_SEAL_%d.json' % s, 'code_pin': 'CODE_PIN.json',
                 'guard_change': 'GUARD_CHANGE_RECORD.json'}
        spec = {k: gent(f) for k, f in files.items() if gent(f)}
        present = sorted(spec)
        missing = [k for k in RCP.NOISE_GATES if k not in spec]
        try:
            g = RCP.bind_noise_gates(spec, s, tot, rcfg)
            ev['cl308'][s] = {'present': present, 'statuses': {k: v['status'] for k, v in g.items()}}
            why = None
            all_pass = all(v['status'] == 'pass' for v in g.values())
        except Stop as e:
            ev['cl308'][s] = {'present': present, 'refused': e.category, 'detail': e.detail, 'missing': missing}
            why, all_pass = (e.category, e.detail), False
        if s == 20261006 or not missing:
            chk['real_cl308_gates_%d' % s] = why is None and all_pass
        else:
            ev['cl308'][s]['stops_at'] = 'noise gate %s absent' % missing[0]
            chk['real_cl308_gates_%d_stops_at_first_absent' % s] = why == ('receipt_binding',
                                                                         'noise gate %s absent' % missing[0])
        for k in present:
            v, _ = RCP._bound_json(spec[k], k)
            if k not in ('code_pin', 'guard_change'):
                chk['real_cl308_%s_%d_passed_flag' % (k, s)] = v.get('passed') is True
    try:
        RCP.same_pin_all_seeds(dict(rcfg, noise_gates={str(s): {'code_pin': gent('CODE_PIN.json')} for s in SEEDS}))
        chk['real_cl308_seeds_share_wave1_pin'] = True
    except Stop:
        chk['real_cl308_seeds_share_wave1_pin'] = False
    chk.update(real_format_checks())
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    cl211 = os.path.join(here, 'receipts_real', 'cl211')
    pop = {k: [p, sha(p)] for k, p in REAL_EVAL.items()}
    pop['training_summary'] = [os.path.join(cl211, 'final_summary.json'), sha(os.path.join(cl211, 'final_summary.json'))]
    pop['training_aggregate'] = [os.path.join(cl211, 'final_aggregate.json'),
                                 sha(os.path.join(cl211, 'final_aggregate.json'))]
    pop['registered'] = RCP.REGISTERED_POPULATION
    pop['training_config'] = {str(s): [p, sha(p)] for s, p in REAL_TRAIN_CONFIG.items() if os.path.isfile(p)}
    # CL429 counts are not read from the real tables here (no training-table value is opened by this check); the
    # registered counts are passed through so that the evaluation and training receipts are what is reconciled
    c429 = dict(RCP.REGISTERED_POPULATION['cl429'])
    for s in sorted(REAL_TRAIN_CONFIG):
        try:
            res = RCP.bind_population(pop, REAL_PRENATIVE, REAL_WINDOWS, REAL_EXCLUDED, REAL_EXCLUDED, s, 'real', c429)
            ev['population_%d' % s] = {'checks': res['checks'], 'training_config': res['training_config']}
            chk['real_population_receipts_reconcile_with_registered_counts_%d' % s] = all(res['checks'].values())
        except Stop as e:
            ev['population_%d' % s] = {'refused': e.category, 'detail': e.detail}
            chk['real_population_receipts_reconcile_with_registered_counts_%d' % s] = False
    return chk, ev
