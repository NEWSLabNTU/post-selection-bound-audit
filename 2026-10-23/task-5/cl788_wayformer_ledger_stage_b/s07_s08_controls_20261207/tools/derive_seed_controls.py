"""Derive the seed 07 or 08 control files from seed 06's by a fixed replacement table; seed constants and roots only.

Usage: derive_seed_controls.py 07|08
Writes T5/cl788_wayformer_ledger_stage_b/s07_s08_controls_20261207/s<seed>/ (must not exist).
Old values are read from seed 06's own request and files; new values from the bindings, deliveries and supplement.
The four run-bound digest pins are written as @@TOKENS@@ into *.template files; fill_pins.py computes them later.
"""
from pathlib import Path
from hashlib import sha256
import json, re, sys

T5 = Path(__file__).resolve().parents[3]
S06 = T5 / 'cl788_wayformer_ledger_stage_b/s06_controls_20261205'
BASE = T5 / 'cl788_wayformer_ledger_stage_b/s07_s08_controls_20261207'
SUPP01 = T5 / 'cl807_wayformer_noise_production/SUPPLEMENT_01_CL807_S07_S08_GATES_LABEL_FREE_CONTROLS.md'
SUPP01_SHA = '8908f3d6d5f513e3b842aaf2301691359252c1cdb63ef35429f63be809e3ebe7'
DERIVED = ['controls_s06.py', 'build_package.py', 'make_deployment.py', 'finalize_requests.py', 'build_gpu_launch.py',
           'run_controls_parent.py', 'read_control_outputs_142.sh', 'parse_readback.py', 'make_final_readback.py',
           'verify_final_records.py', 'check_raw_controls.py', 'check_port_mechanics.py']
PINNED = {'make_deployment.py', 'finalize_requests.py', 'build_gpu_launch.py'}
NOT_DERIVED = {'preflight_142.sh': 'reads full02_20261130_r6/bundle and seed_20261008 terminal files outside the supplement READ block; step 1 and the pre-launch admission read replace it',
               'resource_snapshot_142.sh': 'records progress of the seed 07/08 ledgers that ran beside seed 06 controls on 12-05; reads outside the supplement READ block'}


def sha(p):
    return sha256(Path(p).read_bytes()).hexdigest()


def load(p):
    return json.loads(Path(p).read_bytes())


def one(pattern, text, what):
    found = re.findall(pattern, text)
    if len(set(found)) != 1:
        raise ValueError('expected one value for ' + what + ': ' + repr(found))
    return found[0]


def main(seed2):
    if seed2 not in ('07', '08'):
        raise SystemExit('seed must be 07 or 08')
    seed = '202610' + seed2
    if sha(SUPP01) != SUPP01_SHA:
        raise ValueError('supplement 01 bytes differ')
    req06 = load(S06 / 'PREPARE_REQUEST.json')
    if seed2 == '07':
        bindings_rel = 'cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json'
        delivery = load(T5 / 'cl788_wayformer_ledger_stage_b/records/S07_DELIVERY_20261206.json')
    else:
        bindings_rel = 'cl807_wayformer_noise_production/PRODUCTION_BINDINGS_CL788_S08_20261206.json'
        delivery = load(T5 / 'cl788_wayformer_ledger_stage_b/records/s08_disposition_142_copies_20261206_02/DELIVERY.json')
    bindings = load(T5 / bindings_rel)
    ck = bindings['checkpoints'][seed]
    mc = delivery['artefacts']['model_check']
    if mc['path'] != f'/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_{seed}/model_check.json':
        raise ValueError('delivery model_check path is not the seed folder')
    if seed not in bindings['launch']:
        raise ValueError('bindings carry no launch row for the seed')
    texts = {n: (S06 / n).read_bytes().decode('utf-8') for n in DERIVED}  # exact bytes, line endings kept
    # run-bound pins: read from seed 06 files and confirmed against the seed 06 artefacts they pin
    pins = {
        '@@PREPARE_REQUEST_SHA256@@': (one(r"wanted='([0-9a-f]{64})'", texts['make_deployment.py'], 'request pin'), S06 / 'PREPARE_REQUEST.json'),
        '@@PREPARED_BINDING_SHA256@@': (one(r"sha\(P/'BINDING.json'\)=='([0-9a-f]{64})'", texts['finalize_requests.py'], 'binding pin'), S06 / 'records/prepared_01/BINDING.json'),
        '@@EXECUTION_REQUEST_SHA256@@': (one(r"\('EXECUTION_REQUEST.json','([0-9a-f]{64})'\)", texts['build_gpu_launch.py'], 'execution pin'), S06 / 'EXECUTION_REQUEST.json'),
        '@@PARENT_SHA256@@': (one(r"\('run_controls_parent.py','([0-9a-f]{64})'\)", texts['build_gpu_launch.py'], 'parent pin'), S06 / 'run_controls_parent.py'),
    }
    for token, (value, artefact) in pins.items():
        if sha(artefact) != value:
            raise ValueError('pin does not equal the seed 06 artefact it binds: ' + token)
    c6, m6, a6 = req06['checkpoint'], req06['original_control'], req06['authorization']
    rules = [
        ('R01 work root', 'controls_s06_20261205_01', f'controls_s{seed2}_20261207_01'),
        ('R02 control module name', 'controls_s06', f'controls_s{seed2}'),
        ('R03 request schema', 'cl788-s06-label-free-controls-v1', f'cl788-s{seed2}-label-free-controls-v1'),
        ('R04 event tags', 'S06_', f'S{seed2}_'),
        ('R05 identity message', 'formal seed06', f'formal seed{seed2}'),
        ('R06 checkpoint', f"checkpoint=dict(path='{c6['path']}',sha256='{c6['sha256']}')", f"checkpoint=dict(path='{ck['path']}',sha256='{ck['sha256']}')"),
        ('R07 original model check', f"original_control=dict(path='{m6['path']}',sha256='{m6['sha256']}')", f"original_control=dict(path='{mc['path']}',sha256='{mc['sha256']}')"),
        ('R08 authorization', f"authorization=dict(dispatch='{a6['dispatch']}',sha256='{a6['sha256']}')", f"authorization=dict(dispatch='{SUPP01.name}',sha256='{SUPP01_SHA}')"),
        ('R09 PC package folder depth', 'ROOT=HERE.parents[1]', 'ROOT=HERE.parents[2]'),
        ('R10 seed value', '20261006', seed),
    ]
    if seed2 == '08':
        rules.insert(8, ('R11 seed bindings file', "ROOT/'cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json'", f"ROOT/'{bindings_rel}'"))
    rules += [('R12 run-bound pin ' + t, v, t) for t, (v, _) in pins.items()]
    dest = BASE / ('s' + seed2)
    dest.mkdir()
    counts = {r[0]: {} for r in rules}
    out = {}
    for name in DERIVED:
        text = texts[name]
        for rid, old, new in rules:
            n = text.count(old)
            if n:
                counts[rid][name] = n
                text = text.replace(old, new)
        if text.count('\n') != texts[name].count('\n'):
            raise ValueError('line count changed: ' + name)
        out[name] = text
    unused = [rid for rid, c in counts.items() if not c]
    if unused:
        raise ValueError('rule matched nothing: ' + repr(unused))
    forbidden = ['20261006', '20261205', 'seed06', 'parents[1]', c6['sha256'][:16], m6['sha256'][:16], a6['sha256'][:16],
                 'formal-s20261006', 'seed_20261006'] + [v[:16] for v, _ in pins.values()]
    residual = []
    for name, text in out.items():
        for tok in forbidden:
            if tok in text:
                residual.append((name, tok))
        if re.search('s06', text, re.IGNORECASE):
            residual.append((name, 's06 (any case)'))
    if residual:
        raise ValueError('seed 06 tokens remain: ' + repr(residual))
    manifest = dict(seed=int(seed), source_folder=str(S06), supplement=dict(path=str(SUPP01), sha256=SUPP01_SHA),
                    new_values=dict(checkpoint=ck, original_control=mc, bindings_file=dict(path=bindings_rel, sha256=sha(T5 / bindings_rel))),
                    rule_counts=counts, not_derived=NOT_DERIVED, files={})
    for name, text in out.items():
        target_name = name.replace('controls_s06', f'controls_s{seed2}') + ('.template' if name in PINNED else '')
        target = dest / target_name
        with target.open('x', encoding='utf-8', newline='') as f:
            f.write(text)
        manifest['files'][target_name] = dict(source=name, source_sha256=sha(S06 / name), derived_sha256=sha(target),
                                              changed_lines=sum(a != b for a, b in zip(texts[name].split('\n'), text.split('\n'))))
    with (dest / 'DERIVE_MANIFEST.json').open('x', encoding='utf-8') as f:
        json.dump(manifest, f, sort_keys=True, indent=1)
        f.write('\n')
    print(json.dumps(dict(seed=seed, dest=str(dest), rule_counts=counts,
                          files={k: (v['derived_sha256'], v['changed_lines']) for k, v in manifest['files'].items()},
                          manifest_sha256=sha(dest / 'DERIVE_MANIFEST.json')), sort_keys=True, indent=1))
    print('RESULT: PASS')


if __name__ == '__main__':
    main(sys.argv[1])
