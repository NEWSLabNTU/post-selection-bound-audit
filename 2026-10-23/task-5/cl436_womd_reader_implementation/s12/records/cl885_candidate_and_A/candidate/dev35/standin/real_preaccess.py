"""CL436 supplement 04: the real CL308 wave-1 binding of one or more seeds, from the inputs up to -- not including --
access. No provider is constructed and nothing on the evaluation-truth side is named or opened.

Order as the entry (seed_main.py): ledger index identity (inputs, seed_main.py:124), the noise hook's sealed-package
verification (preflight, seed_main.py:134-136 -> noise.NoiseHook.prepare -> noise.Seal: seal, wave selection, identity map,
manifest and every listed file re-hashed), then the receipts stage (seed_main.py:138-161: rows 001-004 controls, the wave
pins, every CL308 receipt, the seal receipt equal to the bound seal, population receipts). The release / manifest stage
needs a release, which does not exist before the read; the 30-set root is therefore not available to the Seal (root30
None) and is checked by verify_release when the release is built.

Label-free inputs only: cache WINDOWS.jsonl and the history-only metas, the CL250 verification receipts, CL308 receipts,
pin, GUARD record, identity map, seed manifest and partitions (model outputs), the evaluation / training population
summaries. CL429 counts are the registered ones (no table is opened). The evidence records outcomes and digests, no
counts read from the data.

usage: python -B -m standin.real_preaccess <out_dir> <seed[,seed...]> [--binder-only]"""
import datetime
import json
import os
import sys
import time
import traceback

REAL_CACHE_DIR = '/mnt/evo/thsxw/womd_eval/formal_v1/cache'
REAL_LEDGER_DIR = '/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_%d'


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def main():
    out = sys.argv[1]
    seeds = [int(x) for x in sys.argv[2].split(',')]
    binder_only = '--binder-only' in sys.argv[3:]
    os.makedirs(out, exist_ok=True)
    from womdr import inputs as IN
    from womdr import noise as NZ
    from womdr import receipts as RCP
    from womdr.common import Stop
    from standin import harness_supp as HS
    ev = {'started': now(), 'seeds_requested': seeds, 'binder_only': binder_only, 'provider_constructed': False,
          'truth_side_opened': False, 'per_seed': {}}
    ep = os.path.join(out, 'REAL_PREACCESS_EVIDENCE.json')

    def dump():
        with open(ep + '.tmp', 'w', encoding='utf-8') as f:
            json.dump(ev, f, indent=1, sort_keys=True)
        os.replace(ep + '.tmp', ep)

    t0 = time.time()
    cache = IN.Cache({'dir': REAL_CACHE_DIR, 'index_sha256': HS.REAL_CACHE_WINDOWS, 'expected_n': HS.REAL_WINDOWS})
    metas = {}
    for i, w in enumerate(cache.ids):
        metas[w], _ = cache.load(i, arrays=False)
    tot = RCP.roster_totals(cache.ids, metas)
    expect = {'windows': HS.REAL_WINDOWS, 'sum_k': HS.REAL_DELETIONS, 'sum_L': 167450, 'sum_kL': 2344300,
              'replaceable': 4972, 'n2_actions': 2427836}           # CL308 EXPECT (cl308_common.py:136-141)
    ev['cache'] = {'windows_sha256': HS.REAL_CACHE_WINDOWS, 'metas_verified': True,
                   'roster_totals_equal_cl308_expect': tot == expect, 'seconds': round(time.time() - t0, 1)}
    gates = HS.REAL_CL308_GATES

    def gent(f):
        p = os.path.join(gates, f)
        return [p, HS.sha(p)] if os.path.isfile(p) else None
    wave1 = {'name': 'wave1', 'gates_dir': gates, 'data_dir': os.path.join(os.path.dirname(gates), 'data'),
             'code_pin': gent('CODE_PIN.json'), 'identity_map': gent('IDENTITY_MAP.jsonl'),
             'common_py': [HS.REAL_CL308_COMMON, HS.sha(HS.REAL_CL308_COMMON)],
             'config_json': [HS.REAL_CL308_CONFIG, HS.sha(HS.REAL_CL308_CONFIG)],
             'sandbox_sh': [HS.REAL_CL308_SANDBOX, HS.sha(HS.REAL_CL308_SANDBOX)],
             'guard_change': gent('GUARD_CHANGE_RECORD.json')}
    ev['wave1'] = {k: (v[1] if isinstance(v, list) else v) for k, v in wave1.items()}
    ledgers = {str(s): dict(HS.REAL_LEDGERS[str(s)], dir=REAL_LEDGER_DIR % s) for s in seeds}
    cfg = {'noise': {'cache_windows_sha256': HS.REAL_CACHE_WINDOWS, 'waves': [wave1], 'seal_sha256': {}},
           'ledgers': ledgers, 'noise_gates': {}}
    for s in seeds:
        files = {'ROSTER': 'GATE_ROSTER.json', 'P': 'GATE_P.json', 'T': 'GATE_T.json', 'U': 'GATE_U.json',
                 'K': 'GATE_K.json', 'pseudo_reference_array': 'GATE_PSEUDOTRUTH.json', 'R': 'GATE_R_%d.json' % s,
                 'V': 'GATE_V_%d.json' % s, 'positive_seal': 'SEED_SEAL_%d.json' % s, 'code_pin': 'CODE_PIN.json',
                 'guard_change': 'GUARD_CHANGE_RECORD.json'}
        cfg['noise_gates'][str(s)] = {k: gent(f) for k, f in files.items() if gent(f)}
        if 'positive_seal' in cfg['noise_gates'][str(s)]:
            cfg['noise']['seal_sha256'][str(s)] = cfg['noise_gates'][str(s)]['positive_seal'][1]
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    cl211 = os.path.join(here, 'receipts_real', 'cl211')
    pop = {k: [p, HS.sha(p)] for k, p in HS.REAL_EVAL.items()}
    for k, f in (('training_summary', 'final_summary.json'), ('training_aggregate', 'final_aggregate.json')):
        pop[k] = [os.path.join(cl211, f), HS.sha(os.path.join(cl211, f))]
    pop['registered'] = RCP.REGISTERED_POPULATION
    pop['training_config'] = {str(s): [p, HS.sha(p)] for s, p in HS.REAL_TRAIN_CONFIG.items() if os.path.isfile(p)}
    c429 = dict(RCP.REGISTERED_POPULATION['cl429'])
    dump()
    for s in seeds:
        rec = {'steps_passed': [], 'started': now()}
        ev['per_seed'][str(s)] = rec
        stage = 'inputs'
        try:
            led = ledgers[str(s)]
            IN.check_sha(os.path.join(led['dir'], 'INDEX.json'), led['index_sha256'], 'ledger index')
            rec['steps_passed'].append('inputs:ledger_index')
            if not binder_only:
                stage = 'preflight'                        # noise hook: the sealed package, every listed file re-hashed
                t1 = time.time()
                seal = NZ.NoiseHook().prepare(s, cfg, cache, metas)['seal']
                rec['seal'] = {'partitions_verified': len(seal.parts), 'gates_dir': seal.gates, 'data_dir': seal.data,
                               'seconds': round(time.time() - t1, 1)}
                rec['steps_passed'].append('preflight:noise_seal_full')
                dump()
            stage = 'receipts'
            n_del = sum(int(metas[w]['n_occ']) for w in cache.ids)
            vp = HS.REAL_CL250[s]
            controls = RCP.bind_controls({'verification': [vp, HS.sha(vp)]}, s, len(cache.ids), n_del)
            if any(v['status'] != 'pass' for v in controls.values()):
                raise Stop('label_free_control_failed', 'original label-free control not passed')
            rec['steps_passed'].append('receipts:controls_001_004')
            RCP.same_pin_all_seeds(cfg)
            rec['steps_passed'].append('receipts:wave_pins')
            g = RCP.bind_noise_gates(cfg['noise_gates'].get(str(s)), s, tot, cfg)
            if any(v['status'] != 'pass' for v in g.values()):
                raise Stop('noise_gate_failed', 'required noise-gate receipt not passed')
            rec['gates'] = {k: v['sha256'] for k, v in g.items()}
            rec['steps_passed'].append('receipts:cl308_gates')
            ns = cfg['noise']['seal_sha256'].get(str(s))
            if not ns or ns != g['positive_seal']['sha256']:
                raise Stop('receipt_binding', 'noise seal absent or differs from the positive seal receipt')
            rec['steps_passed'].append('receipts:seal_equals_positive_seal_receipt')
            res = RCP.bind_population(pop, HS.REAL_PRENATIVE, len(cache.ids), HS.REAL_EXCLUDED, HS.REAL_EXCLUDED, s,
                                      'real', c429)
            if not all(res['checks'].values()):
                raise Stop('population_receipt', 'population checks')
            rec['steps_passed'].append('receipts:population')
            rec['result'] = 'passed up to access (no provider constructed)'
        except Stop as e:
            rec['result'] = 'stopped'
            rec['stop'] = {'stage': stage, 'category': e.category, 'detail': e.detail}
        except Exception:
            rec['result'] = 'error'
            rec['stop'] = {'stage': stage, 'traceback_tail': traceback.format_exc()[-2000:]}
        rec['finished'] = now()
        dump()
    ev['finished'] = now()
    ev['seconds'] = round(time.time() - t0, 1)
    dump()
    print(json.dumps({s: (r.get('result'), r.get('stop')) for s, r in ev['per_seed'].items()}, sort_keys=True))


if __name__ == '__main__':
    main()
