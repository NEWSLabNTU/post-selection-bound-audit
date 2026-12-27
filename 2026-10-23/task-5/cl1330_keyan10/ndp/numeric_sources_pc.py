"""Map proposed NDPNet columns to existing PC evidence. No server or result I/O."""
import ast
import hashlib
import json
from pathlib import Path

T = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
S5 = HERE / 's5_staged/code'
K31 = 'cl436_womd_reader_implementation/k31_cl1027/'
LED = 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/'
sources = {}


def load(path, expected):
    path = T / path
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError(path.name)
    sources[path.relative_to(T).as_posix()] = expected
    return raw.decode('utf-8')


def need(condition):
    if not condition:
        raise ValueError('source mismatch')


def inventory():
    package = json.loads(load(S5/'FILES.json', 'b6dfe63e19d39df5188bdaae8eda574161beca047d452a36bcf27663c323e604'))
    link = json.loads(load(K31+'cl1330_ndp_t1_pc/reader_link.json', '6f8d48cd424fca5d7c2c008c3a92801a7ce4030cc2d983fa27fed227fb001b72'))
    need(link['authority'] is False and link['review_only'] and link['scientific_acceptance'] is None)
    fixed = json.loads(load(HERE.parent/'records/fixed_output_scope.json', link['fixed_output']))
    matches = json.loads(load(LED+'cl1330_ndp_origin/T1_SOURCE_MATCH.json', '265e7ea7f9b6b16b7f2f27366dadbfc281419300707457eb0ee1ef5a2da0537e'))
    env = load('cl1278_cross_environment_review/ENV_CL1278_r2.tsv', '867c95cadd2bc6a0aa2bcd18828f80c8f69425bba8e5daa9161cfe2eb87b00d2').splitlines()
    cal = load(LED+'n0_entry/records/cl1148_collect_01', 'fe3095a87c84708de70ff88c52092cf266e15825c79c22b3f25a3a39384174a2').splitlines()
    forward = load(LED+'cl1148_ctrain/code/forward_train.py', '87a9f35515f90d329f48018acefa498823dbee174941bfb44decfb4079989810')
    need('Batch.from_data_list([graph])' in forward.splitlines()[61])
    load(LED+'cl1148_ctrain/code_07/full_job.sh', '6ca64401d9fb117364a20cff4a09dc8696800901f77fa4bc8f743aacf2ca45cc')
    load(LED+'cl1148_ctrain/DELIVERY_CL1148_CTRAIN_FINAL_20261214.md', 'aa03e25d9a3b8f090ea8ad05862e4cac6bf74053d33194aa7abdabc561f379cf')
    load('cl1278_cross_environment_review/OWNER_ENV_SIGNOFF.txt', '4577a89493f14b42d9b48e5ad5a5448516fef22a195cf4181b8b0f0972a41f95')
    load('cl1278_cross_environment_review/OWNER_CL1278_REVIEW.txt', '5fa96751b8e1fe8e11470b76f252dc986aad0304927d351e35d06057f8fd4648')
    env98 = load('cl1298_ndp_v_scope/ENV_CL1298_NDP.tsv', '9bcbbdef2921576cc9276b5295a35b6f1da3e38cd84e634b420151be37438b06').splitlines()
    costs = load('cl1298_ndp_v_scope/COST_CL1298_NDP.tsv', 'c1bb42527bec4b2873760e179987d65a534c0da936e76741ba3e4f6bca13f5a8').splitlines()
    load('cl1298_ndp_v_scope/METRICS_CL1298_NDP.tsv', '8ebc4dcd3049b8452642b2fb5059de1bd677487baae9254aa66cb2d24f514829')
    load('cl1298_ndp_v_scope/DECISION_CL1298_NDP.md', '2bf0634de1a56b0e9b34207205038cd1fc5752441f86bdf2479c35b72bab5012')
    load('cl1192_ruling_dense118_entry_r7_storage_and_ctrain_accept/RULING_CL1192_DENSE118_ENTRY_R7_STORAGE_CTRAIN.md', '02c88273777d667d4428165765f54a78ec352f51b6566e971a4f5f1f922b936c')
    load('cl1194_gate_cl1192_ctrain_landed_on_241/GATE_CL1194_CTRAIN_LANDED_ON_241.md', '1450e79ce2fdc189d709e1dbbf244dcafc3b5511703cd6e3d2f440dc6c2a0f99')
    load(LED+'contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md', 'e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd')
    load('cl428_womd_addendum04_freeze/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md', '73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff')

    def member(name):
        key, = [k for k in package if k.endswith('/'+name)]
        return load(S5/key, package[key])

    def header(name, key):
        node, = [v for v in ast.parse(member(name)).body if isinstance(v, ast.Assign)
                 and any(getattr(w, 'id', None) == key for w in v.targets)]
        return ast.literal_eval(node.value)

    need(package['code.json'] == link['reader_manifest'])
    member('main.py')
    member('adapter_r3.py')
    member('cl298_core.py')
    member('reader_r2.py')
    ledgers = json.loads(member('ledger_refs.json'))
    train_ref = json.loads(member('train_refs.json'))
    load(K31+'cl1194_ctrain/INPUTS_TRAIN_CL1194_r3.md', train_ref['signed'])
    tables = train_ref['files']
    primary = header('paper1309.py', 'COLUMNS')
    side = header('paper23.py', 'HEAD') + header('paper24.py', 'EXTRA') + header('paper29.py', 'SIGNED')
    need(len(dict(primary)) == 8 and len(set(side)) == len(side) == 33)
    need(dict(primary)['W3'] == 'W3' and dict(primary)['B_minus_W3'] == 'C_eval_minus_C_train')
    need(side[:3] == ('model', 'dataset', 'member') and side[-1] == 'D_A_status')

    def origin(name):
        if name in side[:3] or name == side[-1]:
            return 'identifier or status'
        if name in ('W3', 'B_minus_W3'):
            return 'fixed + reader + calibration if available'
        return 'fixed + reader'

    seeds = {}
    for i, h in enumerate(fixed['history']):
        s = h['seed']
        need(s == str(20261006+i))
        hist, match = link['history'][s], matches['by_seed'][s]
        need(h['ledger'] == match['historical_241'] == ledgers[s])
        need(h['receipt_9375_lines'] == match['lines9375'])
        need(h['original_sha256'] == match['producer243']['sha256'] == hist['original_sha256'])
        need(h['generation_receipt_sha256'] == match['producer243']['receipt_sha256'])
        need(h['adapter_sha256'] == hist['adapter_sha256'])
        need(h['ledger']['checkpoint'] == hist['checkpoint'] == match['producer243']['checkpoint_sha256'])
        need(h['producer_build'] == h['effective_precision'] == hist['precision'] == hist['build'] == 'unknown')
        for flag in ('producer_record_verified', 'paired_environment_resolved'):
            need(h[flag] is False and hist[flag] is False)
        entry = env[27+i].split('\t')
        need(entry[:2] == ['NDPNet/WOMD', s[-2:]] and entry[3] == '243')
        headings, values = env98[0].split('\t'), env98[i+1].split('\t')
        need(len(headings) == len(values) == len(set(headings)))
        producer = dict(zip(headings, values))
        need(producer['seed'] == s and producer['producer'] == entry[3])
        need(producer['adapter_sha'] == h['adapter_sha256'] and producer['source_sha'] == h['original_sha256'])
        need(producer['Torch_original'] == producer['precision_original'] == 'unproven')
        # Replay metadata must never be interpreted as the original runtime.
        producer.pop('replay_only')
        producer.pop('replay_evidence')
        need('ndpnet '+s+' FAIL' in cal[109+i] and 'ndpnet '+s+' PASS' in cal[113+i])
        need('training-00994 '+s+' PASS' in cal[190+i])
        files = match['calibration_files']
        need(len(files) == 3 and all(s in k and tables[k] == f['sha256'] for k,f in files.items()))
        seeds[s] = dict(fixed=hist, producer=producer, env98_line=i+2,
                        readback_9375=match['lines9375'], layout=entry[6],
                        env_line=28+i, env_refs=entry[8], calibration=files,
                        initial_fail=110+i, changed_reference_pass=114+i, separate_shard_pass=191+i)
    need(len(seeds) == 3)
    need(len({a['producer']['gpu'] for a in seeds.values()}) == 1)
    need(len({a['producer']['adapter_sha'] for a in seeds.values()}) == 2)
    name, actions, hours, strict_low, strict_high = costs[4].split('\t')[:5]
    need(name == 'MAIN_3' and int(actions) == sum(int(a['producer']['n']) for a in seeds.values()))
    line = cal[245].split()
    need(line[:2] == ['FORWARD','ndpnet'])
    count, minutes = int(line[line.index('records')+1]), float(line[line.index('forward_min')+1])
    need(count == sum(s['counts_evidence_only']['selected'] for s in matches['by_seed'].values()))
    return dict(authorization=False, signoff=None, runtime_verified=False, model='NDPNet',
                scope='PC dependency map only. No result or eligibility inferred.',
                fixed='243 historical outputs only. Match on seed, ledger and window. Build and effective precision unknown.',
                reader='241 proposed CPU. Require actual versions, precision, batch layout and reader evidence before signoff.',
                calibration='118 training graph per example. Verify META, weights, strata, cuts and values in the authorized domain. Runtime build and effective settings unconfirmed here.',
                contrasts=dict(W4='N6 minus C-eval on the same fixed S0',
                               W2='S on replacements from the same ledger minus N6',
                               W1='S minus C-eval on the same evaluation support',
                               W3='C-train minus S0. The training predictor ran on 118.',
                               B_minus_W3='C-eval minus C-train. Same evaluation ledger, distinct calibration sources.'),
                profile_12b='Evaluate the registered evaluation profile in T1. Separately bind the training aggregate or record pending. A calibration table cannot supply this profile.',
                correction='CL1192 accepts binding after the independent shard check. Retain the initial failure, changed reference and all four CL1148 disclosures. CL1194 verifies delivery only.',
                cost=dict(fixed_evaluation_new_forward_count=0,
                          training_on_118_measured_minutes=minutes, training_rows=count,
                          scope='No new forward approved. The historical 243 environment cannot be reconstructed from the replay. Moving calibration only would not prove identical runtime.',
                          input_on_118_minutes=float(line[line.index('input_min_once')+1]),
                          training_on_243_measured_hours=None,
                          proxy_basis='If a matched runtime were established and separately approved, refit only calibration on 243 with the same checkpoints, graphs and checks. Reference cost is the measured 118 training run. Transfer and 243 execution remain unmeasured.',
                          old_main_actions=int(actions), historical_wall_hours=float(hours),
                          excluded_strict_main_scenario_hours=[float(strict_low),float(strict_high)]),
                references=['paper1309.py 9-10,56-82', 'main.py 225-235,263-265', 'reader_r2.py 199-211',
                            'cl298_core.py 142-175,442', 'paper23.py 9-10', 'paper24.py 7', 'paper29.py 18-20',
                            'forward_train.py 61-64,98', 'full_job.sh 20-25', 'cl1148_collect_01 246',
                            'DELIVERY_CL1148_CTRAIN_FINAL_20261214.md 34-52', 'OWNER_ENV_SIGNOFF.txt 4-6',
                            'OWNER_CL1278_REVIEW.txt 11', 'RULING_CL1192 50-59', 'GATE_CL1194 9-17',
                            'INPUTS_TRAIN_CL1194_r3 9,17,22-24', 'reader_r2.py 272-284', 'main.py 385-395',
                            'DECISION_CL1298 10-12,22', 'COST_CL1298 2-5', 'R3 42,58,64,101,115',
                            'A04 324-327,478,555-566', 'adapter_r3.py 48-57'],
                per_seed=seeds, primary={n: origin(n) for n,_ in primary},
                supplement={n: origin(n) for n in side},
                joint='Use the actual passing roster only. Carry each member source. Do not impute missing training fields.',
                sources=sources)


if __name__ == '__main__':
    print(json.dumps(inventory(), ensure_ascii=True, allow_nan=False, indent=2))
