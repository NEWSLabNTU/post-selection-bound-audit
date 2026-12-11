import ast
import hashlib
from pathlib import Path

original = Path('work/server_v3.py').read_text(encoding='utf-8')
source_hash = hashlib.sha256(Path('work/server_v3.py').read_bytes()).hexdigest()
addition = '''
# Recovery instrumentation only. All training/inference definitions remain original.
CAPTURE_DIR = Path('/root/autodl-tmp/coverage_multiseed_v3_recovery_v1')
ORIGINAL_V3 = Path('/root/autodl-tmp/run_coverage_multiseed_v3.py')
EXPECTED_SOURCE_SHA = 'SOURCE_HASH'
if hashlib.sha256(ORIGINAL_V3.read_bytes()).hexdigest() != EXPECTED_SOURCE_SHA:
    raise RuntimeError('Original v3 source differs; do not silently change the reference.')
CAPTURE_DIR.mkdir(parents=True, exist_ok=False)
(CAPTURE_DIR / 'scores').mkdir()
reference_folds = {}
reference_seed = None
for line in Path('/root/autodl-tmp/coverage_multiseed_v3.log').read_text().splitlines():
    match = re.match(r'\\s*SEED\\s+(\\d+)\\s*$', line)
    if match:
        reference_seed = int(match[1])
    match = re.match(r'\\s*(BASE|COVERAGE)\\s+fold\\s+(\\d+):\\s+U=([+\\-\\d.eE]+)', line)
    if match:
        arm, fold, value = match.groups()
        key = reference_seed, int(fold), arm
        if key in reference_folds:
            raise RuntimeError('Duplicate archived fold result')
        reference_folds[key] = float(value)
expected_keys = {(s, f, v) for s in SEEDS for f in range(5) for v in VARIANTS}
if set(reference_folds) != expected_keys:
    raise RuntimeError('Archived fold results are incomplete')

def atomic_json(path, value):
    temp = path.with_suffix(path.suffix + '.tmp')
    temp.write_text(json.dumps(value, indent=2, allow_nan=False), encoding='utf-8')
    temp.replace(path)

manifest = dict(status='started; incomplete', original_v3_sha256=EXPECTED_SOURCE_SHA,
                protocol_signature=json.loads((ROOT/'protocol.json').read_text())['signature'],
                seeds=SEEDS, variants=VARIANTS, updates=UPDATES,
                numpy_version=np.__version__, torch_version=torch.__version__,
                device=DEVICE, started_unix=time.time(), completed_folds=[],
                note='Repeated original experiment, not restored historical rows')
atomic_json(CAPTURE_DIR/'manifest.json', manifest)

def capture_fold(model, mu, sd, seed, fold, variant, result_rows):
    name = f'seed{seed}_fold{fold}_{variant}'
    atomic_json(CAPTURE_DIR/(name+'_rows.json'), {'rows': result_rows})
    torch.save(dict(state_dict={k:v.detach().cpu() for k,v in model.state_dict().items()},
                    coverage_mu=torch.from_numpy(mu.copy()),
                    coverage_sd=torch.from_numpy(sd.copy()),
                    seed=seed, fold=fold, variant=variant, updates=UPDATES,
                    original_source_sha256=EXPECTED_SOURCE_SHA), CAPTURE_DIR/(name+'.pt'))
    observed = float(np.mean([r['U'] for r in result_rows]))
    expected = reference_folds[(seed, fold, variant)]
    if abs(observed-expected) > 2e-6:
        manifest['status'] = 'reproduction gate FAILED; results are a new run'
        manifest['failed_gate'] = dict(seed=seed, fold=fold, variant=variant,
                                      observed=observed, expected=expected)
        atomic_json(CAPTURE_DIR/'manifest.json', manifest)
        raise RuntimeError(f'Reproduction gate failed: {name}, {observed} vs {expected}')
    print(f'REPRODUCTION_GATE PASS: {name}', flush=True)
    manifest['completed_folds'].append(dict(seed=seed,fold=fold,variant=variant,
                                           observed_U=observed,reference_U=expected,
                                           n_scenes=len(result_rows),completed_unix=time.time()))
    atomic_json(CAPTURE_DIR/'manifest.json', manifest)

'''.replace('SOURCE_HASH', source_hash)
s = original.replace('import json\n', 'import json\nimport hashlib\nimport re\nimport time\n', 1)
needle = 'COVERAGE_DIM = 36\n'
assert s.count(needle) == 1
s = s.replace(needle, needle + addition, 1)
needle = '            rows.append({\n'
assert s.count(needle) == 1
s = s.replace(needle, '''            np.savez_compressed(
                CAPTURE_DIR/'scores'/f'seed{seed}_fold{fold}_{variant}_{sid}.npz',
                score=score, action_index=ix if swapped else -1,
                proposed_action_index=ix, U=U, J0=j0)
            rows.append({
''', 1)
needle = '                "swapped": swapped,\n'
assert s.count(needle) == 1
s = s.replace(needle, needle + '''                "action_index": ix if swapped else None,
                "proposed_action_index": ix,
                "score_max": float(score[ix]),
''', 1)
assert s.count('    return rows\n') == 1
s = s.replace('    return rows\n', '    capture_fold(model, mu, sd, seed, fold, variant, rows)\n    return rows\n')
assert s.count('            rows.extend(r)\n') == 1
s = s.replace('            rows.extend(r)\n', '            rows.extend(r)\n            atomic_json(CAPTURE_DIR/"rows.json", {"rows": rows})\n')
needle = '    "/root/autodl-tmp/"\n    "coverage_multiseed_v3_summary.json",'
assert s.count(needle) == 1
s = s.replace(needle, '    CAPTURE_DIR / "summary.json",')
s += '\nmanifest["status"] = "complete; all 50 fold reproduction gates passed"\nmanifest["completed_unix"] = time.time()\natomic_json(CAPTURE_DIR/"manifest.json", manifest)\n'

# Validate syntax without importing the runner (import would train).
new_tree, old_tree = ast.parse(s), ast.parse(original)
old_definitions = {n.name:n for n in old_tree.body if isinstance(n,(ast.FunctionDef,ast.ClassDef))}
new_definitions = {n.name:n for n in new_tree.body if isinstance(n,(ast.FunctionDef,ast.ClassDef))}
for name in ('load_scene','unpack','coverage','Net','loss_fn'):
    assert ast.dump(old_definitions[name]) == ast.dump(new_definitions[name]), name
marker = '    # held-out test\n'
old_training = original[original.index('def fit_test'):original.index(marker)]
new_training = s[s.index('def fit_test'):s.index(marker)]
assert old_training == new_training, 'Training block changed'
compile(s, '<capture_runner>', 'exec')
dest = Path('outputs/coverage_analysis/run_coverage_multiseed_v3_capture.py')
dest.write_text(s,encoding='utf-8',newline='\n')
print('Prepared capture runner; original model/loss/features/training block unchanged; NOT EXECUTED')
