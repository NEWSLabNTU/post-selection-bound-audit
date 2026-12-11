"""CL965 R2 adapter from verified, saved dev inputs to the stage-one entry."""

import csv
import copy
import json
import re
import sys
import traceback
from pathlib import Path

import numpy as np

ABC = Path('/home/thsxw/cl131')
TASK = ABC / 'cl965_apply_entry'
FIT = TASK / 'cl449_v5_frozen'
RF_CODE = ABC / 'policy_pipeline_v1_2_cl224/supp01/code'
FEATURES = ABC / 'policy_pipeline_v1_0/features'
CACHE = ABC / 'formal_s20261007/cache_v2'
SYSTEMS = (20261006, 20261007, 20261008)
LEDS = {system: ABC / f'formal_s{system}/ledger' for system in SYSTEMS}
CODE = Path(__file__).resolve().parent

sys.path[:0] = [str(CODE), str(FIT), str(FIT / 'frozen/cl259'), str(FIT / 'frozen/cl131'), str(RF_CODE)]

from actions import Batch, apply_system
from first_round_refs import FINAL, ReferenceError, apply as apply_references, action_fields, checked
from handoff import digest, load
from prejoin import stage
from read_isolation_retry import restrict


def windows(feat_path, dev):
    with (feat_path / 'eval_windows.csv').open(encoding='utf-8', newline='') as stream:
        rows = list(csv.DictReader(stream))
    recs = tuple(row['recording_id'] for row in rows)
    days = tuple(row['vehicle_day'] for row in rows)
    cities = tuple(row['city_stratum'] for row in rows)
    vehicles, dates = [], []
    for recording in recs:
        match = re.fullmatch(r'(\d{4}\.\d{2}\.\d{2})\.\d{2}\.\d{2}\.\d{2}_(veh-[A-Za-z0-9-]+)', recording)
        if match is None:
            raise ValueError('invalid recording date and vehicle identity')
        date, vehicle = match.groups()
        dates.append(date.replace('.', '-'))
        vehicles.append(vehicle)
    return Batch(tuple(dev.window_id), recs, days, cities, tuple(vehicles), tuple(dates), dev.v0, dev.L)


def reference_features(dev, inputs, tools):
    for name, shape in (('x_o', (dev.n_o, 43)), ('x_oi', (dev.n_oi, 111))):
        filename = name + '.npy'
        path = Path(inputs['features_dir']) / filename
        tools.check_file(path, dev.manifest[filename]['sha256'])
        features = np.load(path, mmap_mode='r', allow_pickle=False)
        if features.shape != shape or not np.isfinite(features).all():
            raise ValueError('invalid bound action-feature table')
        setattr(dev, name, features)


def load_dev(system, input_root, receipt, pc, features, ledger_io, cache_io, common, tools):
    raw = (input_root / f'binding_{system}.json').read_bytes()
    if digest(raw) != receipt['binding_sha256'] or receipt['status'] != 'SUCCESS' or receipt['h5_sha256'] is not None:
        raise ValueError('R1 public binding and staged input differ')
    binding = json.loads(raw)
    model = tools.LabelFree(pc, features, ledger_io, cache_io, common, binding, system)
    batch = windows(FEATURES, model.dev)
    reference_features(model.dev, binding['inputs'], tools)
    data = (input_root / f'handoff_{system}.bin').read_bytes()
    arrays, identity, _ = load(data, receipt['handoff_sha256'])
    if (identity['system'] != system or identity['mode'] != 'standin' or identity['f0_columns'] != model.f0_names
            or identity['checkpoint']['sha256'] != binding['inputs']['checkpoint_sha256']
            or identity['code_manifest_sha256'] != receipt['code_manifest_sha256']):
        raise ValueError('handoff identity, source or feature order')
    rows = ledger_io._ledger_rows(str(LEDS[system]))

    def ledger(i):
        shard, _ = ledger_io.load_shard(str(LEDS[system]), rows[batch.keys[i]])
        return shard['a_type'], shard['traj'][:, :, :30, :2], shard['probs']

    identification = {key: {'sha256': rows[key]['sha256'], 'n_actions': rows[key]['n_actions'],
                            'cache_npz_sha256': rows[key]['cache_npz_sha256']} for key in batch.keys}
    return batch, model, arrays, ledger, identification


def hcv_sha(batch, actions):
    from first_round_refs import hcv_identity

    rows = list(hcv_identity(batch.keys, actions))
    return digest(json.dumps(rows, ensure_ascii=False, separators=(',', ':')).encode('utf-8'))


def synthetic_exposure(batch, binding):
    days = sorted(set(zip(batch.city, batch.day)))
    return {'pipeline_sha256': binding, 'source': 'synthetic', 'tight_hit_keys': [], 'wide_hit_keys': [],
            'daily_flags': [{'day': day, 'vehicle_seen_dev': None, 'vehicle_seen_training': None,
                             'date_seen_dev': None, 'same_city_date_seen_training': None} for day in days]}


def reference_acceptance(batch, dev, pc, refs, actual):
    want = refs['H_cv_tau0_digest']
    matched = hcv_sha(batch, actual['H_cv_tau0'])
    if matched != want:
        raise ValueError('P11 H_cv_tau0 projected identity mismatch')
    adverse = copy.copy(dev)
    adverse.m_o = np.full_like(dev.m_o, np.nan)
    for j, values in enumerate(dev.m_o):
        finite = np.flatnonzero(np.isfinite(values))
        if len(finite):
            slot = finite[np.argmin(values[finite])]
            adverse.m_o[j, slot] = values[slot]
    adverse.hcv_s, adverse.hcv_row = adverse._hcv()
    ev, sc, which = pc.hcv_scored(adverse, np.arange(dev.n_repl))
    mutated = action_fields(adverse, pc.apply_threshold(adverse, 'swap', sc, which, 0.0, ev))
    if hcv_sha(batch, mutated) == want:
        raise ValueError('P11 reversed slot order was accepted')
    return {'observed': matched, 'expected': want, 'reversed_slot': 'REFUSED'}


def verify_reference_thresholds(dev, pc, records):
    scores = np.array([-1.0, 2.0, np.nan], dtype=np.float64)
    rows = np.array([0, 0, 0], dtype=np.int64)
    indices = np.arange(len(scores))
    high = pc.apply_threshold(dev, 'swap', scores, rows, np.inf, indices).g[:len(scores)]
    low = pc.apply_threshold(dev, 'swap', scores, rows, -np.inf, indices).g[:len(scores)]
    wrong = pc.apply_threshold(dev, 'swap', scores, rows, 0.0, indices).g[:len(scores)]
    if high.any() or not np.array_equal(low, np.isfinite(scores)) or np.array_equal(high, wrong):
        raise ValueError('P10 infinity gate semantics')
    target = 'G_direct_s20261006_weights.bin'
    other = 'G_direct_s20261007_weights.bin'
    try:
        checked((FINAL / other).read_bytes(), records['20261006']['G_direct']['files'][target], target)
    except ReferenceError:
        pass
    else:
        raise ValueError('P9 cross-system weights were accepted')
    return {'positive_inf': high.tolist(), 'negative_inf': low.tolist(), 'default_threshold': 'REFUSED',
            'cross_system_weight': 'REFUSED'}


def parameter_digests(arrays):
    return {name: digest(value.tobytes()) for name, value in arrays.items()}


def verify_policy_gates(arrays, actions):
    for action, tau in (('N6', 'n6.tau'), ('M2', 'm2.ref_n6_tau'), ('S', 's.tau')):
        row = actions[action]
        want = np.isfinite(row['score']) & (row['score'] > arrays[tau][0])
        if not np.array_equal(row['acted'], want):
            raise ValueError(f'P2 {action} gate differs from the bound handoff')
    if not np.array_equal(actions['M1']['acted'], actions['N6']['acted']):
        raise ValueError('P2 M1 gate differs from the inherited N6 gate')


def run(input_root, private_root):
    import apply_synthetic
    import cl259_core as core
    import displacement
    import prelabel
    import torch
    from cl131 import cache_build, common, ledger
    from cl162 import core as pc, features_v1
    from cl449 import inputs as tools

    proc = Path('/proc/self/fd')
    fds = {name.name: str(name.readlink()) for name in proc.iterdir() if name.is_symlink()}
    if any(key in fds and fds[key] != '/dev/null' for key in ('0', '1', '2')):
        raise ValueError('stage one requires private standard streams')
    roots = [input_root, CODE, FIT, RF_CODE, FEATURES, CACHE, *LEDS.values(), FINAL, Path(sys.prefix),
             Path('/usr/lib'), Path('/lib'), Path('/dev/urandom'), Path('/etc/ld.so.cache')]
    abi = restrict(roots, private_root, private_root / 'runtime')
    pc.setup_torch(pc.Config(device='cpu', threads=4))
    opened = set()

    def read_audit(event, args):
        if event == 'open' and isinstance(args[0], (str, bytes)):
            opened.add(str(args[0]))

    sys.addaudithook(read_audit)
    target = input_root.parent / 'synthetic_protected_target'
    try:
        target.read_bytes()
    except PermissionError:
        pass
    else:
        raise ValueError('synthetic protected input was reachable')

    result = {}
    receipts = json.loads((input_root / 'receipts.json').read_bytes())
    refs = json.loads((input_root / 'references.json').read_bytes())
    code_digests = json.loads((input_root / 'code_digests.json').read_bytes())
    protected = (input_root / 'protected_receipt.json').read_bytes()
    expected_open = {}
    verified_parameters = {}
    common_batch = None
    common_actions = None
    for system in SYSTEMS:
        sid = str(system)
        receipt = receipts[sid]
        batch, model, arrays, accessor, action_id = load_dev(system, input_root, receipt, pc, features_v1,
                                                            ledger, cache_build, common, tools)
        if common_batch is not None and (batch.keys, batch.recording, batch.day, batch.city, batch.vehicle, batch.date) != (
            common_batch.keys, common_batch.recording, common_batch.day, common_batch.city, common_batch.vehicle, common_batch.date,
        ):
            raise ValueError('system grouping or common window identities differ')
        common_batch = batch
        identities = {key: (row['n_actions'], row['cache_npz_sha256']) for key, row in action_id.items()}
        if common_actions is not None and identities != common_actions:
            raise ValueError('cross-system action identities differ')
        common_actions = identities
        expected_params = parameter_digests(arrays)
        policies, displacements = apply_system(batch, arrays, model.F0, model.Y0, accessor, core, pc)
        observed_params = parameter_digests(arrays)
        if observed_params != expected_params:
            raise ValueError('P2 decoded parameters changed during apply')
        verify_policy_gates(arrays, policies)
        verified_parameters[sid] = {'observed': observed_params, 'expected': expected_params}
        reference = apply_references(model.dev, system, refs[sid], pc)
        expected_open[sid] = reference_acceptance(batch, model.dev, pc, refs[sid], reference)
        policies['references'] = reference
        result[system] = {'actions': policies, 'action_identity': action_id, 'displacement': displacements,
                          'bindings': {'ledger': {k: receipt['input_sha256'][k] for k in ('ledger_header', 'ledger_index')},
                                       'references': refs[sid], 'fit_handoff': receipt['handoff_sha256'],
                                       'inputs': receipt['input_sha256']}}
    eligibility = {'source': 'dev-label-free-input', 'keys': common_batch.keys,
                   'coverage_digest': receipts[str(SYSTEMS[0])]['input_sha256']['cache_windows']}
    exposure = synthetic_exposure(common_batch, code_digests['apply_dev_retry.py'])
    ref_acceptance = verify_reference_thresholds(model.dev, pc, refs)
    passed = stage(common_batch, eligibility, exposure, result, private_root, code_digests, prelabel, displacement.Windows)
    if passed:
        passed = apply_synthetic.run(protected, code_digests, input_root, private_root / 'one_recording_per_day',
                                     receipts, refs, pc, features_v1, core, prelabel, displacement.Windows)
    evidence = {'landlock_abi': abi, 'synthetic_target_denied': True, 'H_cv_tau0': expected_open,
                'parameter_sha256': verified_parameters,
                'actual_python_open_attempts': sorted(opened), 'producer_surrogate_sha256': digest(protected),
                'reference_acceptance': ref_acceptance,
                'label_join_count': 0}
    with (private_root / 'verification.json').open('x', encoding='utf-8') as handle:
        json.dump(evidence, handle, ensure_ascii=False, separators=(',', ':'), sort_keys=True)
    return 0 if passed else 2


if __name__ == '__main__':
    private = Path(sys.argv[2])
    try:
        code = run(Path(sys.argv[1]), private)
    except Exception:
        with (private / 'rehearsal_error.txt').open('x', encoding='utf-8') as handle:
            traceback.print_exc(file=handle)
        code = 3
    raise SystemExit(code)
