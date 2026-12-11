# Seed-08 preparation (2026-12-11): off-host check of the built seed-08 configs with the PC copy of entry_config.py
# (same digest as the 142 copy the scripts check).  Mirrors the launch script's Python block, without the
# ledger load (it reads the application at its 142 path) and without the read-check run_start (not yet run).
# Positive control: the seed-07 configs pass with seed 20261007.  Negative controls (each must fail): a formal
# config with seed 20261007; a read-check config with another gpu_bus_id; a formal config without the application.
# r2 of check_s08_configs.py (9678f7d9, kept): T5 root from argv so it runs under WSL POSIX path semantics; nothing else changed.
# usage: python3 -I -B check_s08_configs_r2.py T5_ROOT
import copy, hashlib, json, pathlib, sys

T5 = pathlib.Path(sys.argv[1])
ENTRY = T5 / 'cl471_wayformer_training' / 'entry'
assert hashlib.sha256((ENTRY / 'entry_config.py').read_bytes()).hexdigest() == '2a4229aaecd4ea45e589da8f7dfd71723144dd6d1a1c659b8aa6b68c54d61835'
sys.path.insert(0, str(ENTRY))
import entry_config as ec

HERE = pathlib.Path(__file__).resolve().parent
SET = HERE.parent / 'set'
D7 = HERE.parents[1] / 'dot_cl992_t1_20261208'
KEYS = ('data_order_seed', 'seed', 'gpu_bus_id', 'required_process_env', 'frozen_h_manifest', 'frozen_root_record', 'train_roots', 'h5_path_map', 'cache_path')


def check(formal_doc, read_doc, seed, rid):
    values = ec.resolve(copy.deepcopy(formal_doc), 'train')
    ec.check_flow(values, 'train', 'train')
    assert values['seed'] == values['data_order_seed'] == seed, 'seed'
    assert values['run_identity'] == rid, 'run_identity'
    c = ec.resolve(copy.deepcopy(read_doc), 'segment')
    ec.check_flow(c, 'segment', 'segment')
    for k in KEYS:
        assert values[k] == c[k], k
    assert values['formal_run_application']['path'].endswith('application_%s.json' % rid), 'application path'
    return values, c


def load(p):
    return json.loads(pathlib.Path(p).read_bytes())


f8, r8 = load(SET / 'womd-s20261008-v1-application-corrected.json'), load(SET / 'womd-s20261008-v1-readcheck.json')
f7, r7 = load(D7 / 'DRAFT_womd-s20261007-v1_with_womd_application.json'), load(D7 / 'womd-s20261007-v1-readcheck.DRAFT.json')
app8 = (SET / 'application_womd-s20261008-v1.json').read_bytes()

v8, c8 = check(f8, r8, 20261008, 'womd-s20261008-v1')
print('S08_PASS', v8['gpu_bus_id'], v8['required_process_env'], c8['run_identity'], c8['segment'])
assert v8['formal_run_application']['sha256'] == hashlib.sha256(app8).hexdigest()
print('S08_APPLICATION_DIGEST_BOUND', v8['formal_run_application']['sha256'])
a8 = json.loads(app8)['runs'][0]
assert a8['seed'] == 20261008 and a8['run_identity'] == 'womd-s20261008-v1' and a8['output_dir'] == v8['output_dir']
assert a8['controlled_stop'] == v8['controlled_stop']
print('S08_APPLICATION_MATCHES_CONFIG')
check(f7, r7, 20261007, 'womd-s20261007-v1')
print('POSITIVE_CONTROL_S07_PASS')

bad = []
x = copy.deepcopy(f8); x['fields']['seed']['value'] = 20261007; x['fields']['data_order_seed']['value'] = 20261007
bad.append(('formal seed 20261007', x, r8))
y = copy.deepcopy(r8); y['fields']['gpu_bus_id']['value'] = '00000000:01:00.0'
bad.append(('read-check gpu_bus_id 0', f8, y))
z = copy.deepcopy(f8); z['fields']['formal_run_application']['value'] = ec.PENDING
bad.append(('formal application pending', z, r8))
for name, fd, rd in bad:
    try:
        check(fd, rd, 20261008, 'womd-s20261008-v1')
    except Exception as e:
        print('NEGATIVE_CONTROL_FAILS_AS_REQUIRED', name, type(e).__name__, str(e)[:160])
    else:
        raise SystemExit('NEGATIVE CONTROL PASSED: ' + name)
print('RESULT PASS')
