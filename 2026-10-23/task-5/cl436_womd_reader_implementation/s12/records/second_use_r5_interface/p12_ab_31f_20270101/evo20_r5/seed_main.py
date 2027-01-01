"""One seed process: the single read (spec "Order of operations / Each seed process", steps 1-7).

Truth (centered future xy, validity bits) exists only in this process's RAM (`truth` dict, released on exit). The process
writes only allowlisted K/L/J/G/D products through `Writer`.
"""
import csv
import gc
import io
import json
import math
import os
import time

import numpy as np

from . import census as CS
from . import draws as DR
from . import endpoints as EP
from . import environment as ENV
from . import inputs as IN
from . import items18 as I8
from . import preflight as PF
from . import release as REL
from .launch_history import annotation_exists
from . import scoring as SG
from .common import SEED_INDEX, SEEDS, Stop, ids_digest, now, sha256_file
from . import receipts as RC
from .provider import Boundary, check_source_metadata, select_provider
from .writers import Writer, stop_label, stop_record, suppress


def log(msg):
    print('%s cl436 %s' % (now(), msg), flush=True)


def bound_modules(cfg):
    """Import the bound kernels after checking their bytes (W:42; spec line 23)."""
    import importlib.util
    import sys
    want = cfg['bound_code']
    for name, (path, sha) in want.items():
        if sha256_file(path) != sha:
            raise Stop('bound_code', name)
    from cl131 import scoring as SCORING                     # bound cl131 package on PYTHONPATH (3c8b4678...)
    if sha256_file(SCORING.__file__) != want['cl131_scoring.py'][1]:
        raise Stop('bound_code', 'cl131 scoring import path')
    ES = SCORING.load_ego_scorer(cfg['scorer_dir'])
    sys.path.insert(0, cfg['frozen_dir'])
    spec = importlib.util.spec_from_file_location('statistics_core', os.path.join(cfg['frozen_dir'], 'statistics_core.py'))
    SC = importlib.util.module_from_spec(spec)
    sys.modules['statistics_core'] = SC
    spec.loader.exec_module(SC)
    return SCORING, ES, SC


def run_status(root):
    p = os.path.join(root, 'run', 'STATUS.json')
    if not os.path.exists(p):
        return {}
    with open(p, encoding='utf-8') as f:
        return json.load(f).get('seeds', {})


def check_existing(root, seed):
    """First step of every launch (supplement 03 item 7): this seed already has a recorded state or access record ->
    refuse at once; nothing is written or changed."""
    if (str(seed) in run_status(root) or os.path.lexists(os.path.join(root, 'run', 'ACCESS_%d.jsonl' % seed))
            or os.path.lexists(os.path.join(root, 'run', 'STATUS.json.tmp'))):
        raise Stop('attempt_consumed', 'this seed already has a recorded attempt or state')


def check_seed_order(root, seed):
    """Registered seed order (spec 441; finding 1): every earlier seed completed in this run root, this seed has no
    recorded state and no access record."""
    check_existing(root, seed)
    st = run_status(root)
    if seed == SEEDS[0]:                                                   # (a) no record of a later seed
        for s in SEEDS[1:]:
            if str(s) in st or os.path.lexists(os.path.join(root, 'run', 'ACCESS_%d.jsonl' % s)):
                raise Stop('seed_order', 'a later seed already has a state or an access record')
    for s in SEEDS[:SEEDS.index(seed)]:
        if (st.get(str(s)) or {}).get('state') != 'complete':
            raise Stop('seed_order', 'an earlier registered seed has not completed')


def record_release(W, root, seed, verified, mode):
    """run/RELEASE.json written once by the first registered seed; later seeds verify it (finding 11)."""
    rec = dict(verified.record(), mode=mode)
    p = os.path.join(root, 'run', 'RELEASE.json')
    if seed == SEEDS[0]:
        W.json('run/RELEASE.json', dict(rec, recorded_by_seed=seed), 'KL')
        return
    if not os.path.exists(p):
        raise Stop('release_record', 'run release record absent')
    with open(p, encoding='utf-8') as f:
        old = json.load(f)
    keys = ('release_sha256', 'run_root', 'seed_order', 'items', 'user_release_ruling_sha256', 'timestamp_record_sha256',
            'push_commit', 'code_manifest_sha256', 'mode')
    if any(old.get(k) != rec.get(k) for k in keys) or old.get('recorded_by_seed') != SEEDS[0]:
        raise Stop('release_record', 'this seed verified a different release than the run record')


def run_seed(seed, cfg, mode, root, release=(None, None), hooks=(), pkg_root=None, history=None, *,
             mechanism_draws=None, rebuild_s0=None):
    mechanism_only = mechanism_draws is not None
    use_rebuilt_s0 = mechanism_only and seed == SEEDS[-1]
    W = Writer(root)
    t0 = time.time()
    stage = 'restart'
    claimed = False                                                        # (b) True from the first state write on
    prov = truth = annotations = validity = seed_ctx = None
    try:
        check_existing(root, seed)
        REL.check_mode(root, mode)
        if mechanism_only and (mode != 'real' or len(hooks) != 1 or hooks[0].name != 'arms'):
            raise Stop('mechanism_scope', 'real mode and a single arms hook required')
        if use_rebuilt_s0 and rebuild_s0 is None:
            raise Stop('mechanism_s0', 'third seed requires the original in-memory S0 writer')
        stage = 'seed_order'
        check_seed_order(root, seed)
        if mode == 'real' and history is None:
            raise Stop('launch_history', 'real seed requires an external history')
        stage = 'environment'
        ENV.establish(cfg, root)
        stage = 'release'
        verified = None
        if mode == 'real' and not (release[0] and release[1]):
            raise Stop('release_refused', 'no release supplied')
        if release[0] or mode == 'real':
            verified = REL.verify_release(release[0], release[1], cfg, root, mode,
                                          autobot_mechanism=mechanism_only)
        if mode == 'real' and not mechanism_only:
            stage = 'existence'
            annotation_exists((verified._annotations or {}).get('path'), verified.existence_check,
                              verified.summary['release_sha256'], history)
        if history is not None:
            history.append('state_write_start', stage='preflight')
        claimed = True                                                     # an uncertain write counts as recorded
        W.seed_state(seed, 'preflight')
        stage = 'inputs'
        SCORING, ES, SC = bound_modules(cfg)
        cache = IN.Cache(cfg['cache'])
        stage0 = IN.read_jsonl(IN.confined(cfg['formal_root'], cfg['stage0'][0]))
        IN.check_sha(IN.confined(cfg['formal_root'], cfg['stage0'][0]), cfg['stage0'][1], 'stage0')
        excl = IN.read_jsonl(IN.confined(cfg['formal_root'], cfg['excluded'][0]))
        IN.check_sha(IN.confined(cfg['formal_root'], cfg['excluded'][0]), cfg['excluded'][1], 'exclusions')
        folds = IN.load_table_csv(cfg['folds'], 'folds')
        mapping = CS.prepare_mapping(stage0, cache, excl, folds)
        metas = {}
        for i, w in enumerate(cache.ids):
            metas[w], _ = cache.load(i, arrays=False)
        native_rebuild = rebuild_s0(cache) if use_rebuilt_s0 else None
        ledger = IN.Ledger(dict(cfg['ledgers'][str(seed)], cache_index_sha256=cfg['cache']['index_sha256']),
                           cache, seed, native_rebuild=native_rebuild)

        stage = 'preflight'                                                   # complete superset, before access
        PF.check_stage_a(cfg)
        PF.check_cache_superset(cache, metas)
        PF.check_ledger_superset(cfg['ledgers'][str(seed)], ledger, cache, metas, seed,
                                 REL.REGISTERED_CHECKPOINTS[seed])
        if use_rebuilt_s0:
            raw_s0 = native_rebuild.verified_csv()
            with io.StringIO(raw_s0.decode('utf-8'), newline='') as stream:
                s0_rows = list(csv.DictReader(stream))
            del raw_s0
        else:
            s0_rows = IN.load_table_csv(cfg['s0_features'][str(seed)], 's0 features')
        PF.check_features(cfg, seed, cache, metas, IN.load_table_csv(cfg['history'], 'history features'), s0_rows)
        cl429 = PF.check_cl429(cfg['cl429'], seed, IN.Cl429Tables(cfg['cl429']))
        for h in hooks:
            h.root30 = verified.root30 if verified is not None else None
        prepare_s0 = {'s0_rows': s0_rows} if use_rebuilt_s0 else {}
        extra = {h.name: h.prepare(seed, cfg, cache, metas, **prepare_s0) for h in hooks}  # label-free hook inputs

        stage = 'receipts'                                                    # rows 001-004, gates, row 269; before access
        n_del = sum(int(metas[w]['n_occ']) for w in cache.ids)
        controls = RC.bind_controls((cfg.get('receipts') or {}).get(str(seed)), seed, len(cache.ids), n_del)
        if any(v['status'] != 'pass' for v in controls.values()):
            raise Stop('label_free_control_failed', 'original label-free control not passed')
        RC.same_pin_all_seeds(cfg)
        gates = RC.bind_noise_gates((cfg.get('noise_gates') or {}).get(str(seed)), seed,
                                    RC.roster_totals(cache.ids, metas), cfg)
        if any(v['status'] != 'pass' for v in gates.values()):
            raise Stop('noise_gate_failed', 'required noise-gate receipt not passed')
        ns = ((cfg.get('noise') or {}).get('seal_sha256') or {}).get(str(seed))
        if not ns or ns != gates['positive_seal']['sha256']:
            raise Stop('receipt_binding', 'noise seal absent or differs from the positive seal receipt')
        pre = mapping['prenative']
        population = RC.bind_population(cfg.get('population'), len(pre), len(cache.ids), len(excl),
                                        sum(1 for r in pre if r['native_failure']), seed, mode, cl429)
        reasons = {}
        for r in excl:
            k = '%s / %s' % (r.get('exception_type'), r.get('function'))
            reasons[k] = reasons.get(k, 0) + 1
        population['evaluation']['native_exclusions_by_reason'] = sorted([k, v] for k, v in reasons.items())

        stage = 'manifest'
        if verified is not None:
            REL.match_manifest(verified, cfg, pkg_root)
            if mode == 'real':
                check_source_metadata(verified, mapping['prenative'], mapping['stage0'])
            record_release(W, root, seed, verified, mode)

        stage = 'provider'
        prov = select_provider(mode, cfg, os.path.join(root, 'run'), verified)
        W.seed_state(seed, 'access')                                  # state recorded before the first lookup
        stage = 'scan'
        prenative = [dict(r, cached=r['scenario_id'] in cache.pos) for r in mapping['prenative']]
        validity, truth = {}, {}
        scan_args = {'purpose': 'AutoBot second-use mechanism'} if mechanism_only else {}
        for sid, valid, gt in prov.scan(seed, prenative, **scan_args):
            v = np.asarray(valid)
            if v.shape != (30,) or v.dtype != np.bool_:
                raise Stop('source_shape', 'validity must be exactly 30 binary bits')
            ok = bool(v.all())
            validity[sid] = ok
            if sid in cache.pos and ok:
                if gt is None or np.asarray(gt).shape != (30, 2):
                    raise Stop('source_identity', 'cached eligible scene without native truth')
                truth[sid] = np.array(gt, dtype=np.float64, copy=True)
            elif gt is not None:
                raise Stop('native_path', 'coordinates returned for an ineligible or uncached scene')

        stage = 'eligibility'
        final, compact, census = CS.eligibility(mapping, cache, validity)
        truth = {w: truth[w] for w in final}
        n = len(final)
        if mechanism_only:
            stage = 'arms'
            seed_ctx = {'seed': seed, 'final': final, 'truth': truth, 'D': mechanism_draws,
                        'scenes': {w: {'L': int(metas[w]['L_w'])} for w in final},
                        'mapping': mapping, 'cache': cache, 'cfg': cfg, 'extra': extra,
                        'mode': mode, 'mechanism_only': True}
            hooks[0].run(seed_ctx)
            W.seed_state(seed, 'complete')
            return {'seed': seed, 'state': 'complete'}
        stage = 'annotations'                                         # after eligibility and the native cap
        annotations = prov.annotations(final)
        mrows = CS.mapping_rows(mapping, cache, compact, metas)
        fold_digest = CS.digest_rows([{'id': w, 'fold': mapping['fold'][w]} for w in cache.ids])
        map_digest = CS.digest_rows(mrows)
        W.jsonl('seed/%d/CENSUS.jsonl' % seed,
                [{'scenario_id': r['scenario_id'], 'superset_index': r['superset_index'], 'cached': r['cached'],
                  'native_failure': r['native_failure'], 'eligible': validity[r['scenario_id']]}
                 for r in mapping['prenative']], 'KL')
        W.jsonl('seed/%d/MAPPING.jsonl' % seed, mrows, 'KL')
        W.json('seed/%d/FINAL_IDS.json' % seed, {'ids': final, 'n': n, 'ordered_ids_sha256': ids_digest(final),
                                                   'fold_sha256': fold_digest, 'mapping_sha256': map_digest,
                                                   'census': census, 'order_receipt': mapping['receipt']}, 'KL')

        stage = 'matrix'
        census_digest = CS.digest_rows([{'id': r['scenario_id'], 'eligible': validity[r['scenario_id']],
                                         'native_failure': r['native_failure']} for r in mapping['prenative']])
        M = shared_matrix(W, root, final, fold_digest, map_digest, seed, census_digest, census)
        D = DR.Draws(M)

        stage = 'score_original'
        stage0_by = mapping['stage0']
        scenes = {}
        rows18 = []
        flags = []
        cuts = I8.history_tertile_cuts([stage0_by[w] for w in final])
        hist_units = sum(1 for w in final if list(stage0_by[w]['context']) + list(stage0_by[w]['outside']))
        actions_rows, windows_rows, store, wq, winners = [], [], {}, [], []
        endpoint_rows = []
        ann_unresolved = 0
        for w in final:
            k = compact[w]
            meta = metas[w]
            L, n_occ = int(meta['L_w']), int(meta['n_occ'])
            arrays, n_actions = ledger.load(w)
            if n_actions != 1 + n_occ + 14 * L + n_occ or len(arrays['a_type']) != 1 + n_occ + 14 * L:
                raise Stop('ledger_identity', 'action count')
            s0row = stage0_by[w]
            if [o['track_id'] for o in s0row['context']][:n_occ] != list(meta['slot_ids'][1:1 + n_occ]) or \
                    [o['track_id'] for o in s0row['outside']] != list(meta['cand_ids']):
                raise Stop('object_identity', 'stage-0 objects differ from slot/candidate maps')
            gt = truth[w]
            mask = np.ones(30, dtype=bool)
            sc = SG.score_ledger_window(SCORING, ES, arrays, w, meta['slot_ids'], meta['cand_ids'], gt, mask,
                                        per_mode=True, endpoint_rows=endpoint_rows)
            order_J = SG.order_control_ades(ES, arrays['order_traj'], arrays['order_probs'], gt, mask)
            _, cache_arrays = cache.load(cache.pos[w])
            cv = SG.cv_ade(ES, cache_arrays['s0_obj_trajs'], cache_arrays['s0_obj_trajs_mask'], gt, mask)
            q152 = SG.window_cl152(sc, n_occ, L)
            b = I8.boundary_swap(s0row, n_occ, L, sc['kind'], sc['o'], sc['ii'], sc['D'])
            sel = None
            if w in annotations:
                sel = annotations[w]['selected']
                ann_unresolved += int(annotations[w]['unresolved'])
            row, fl = I8.window_row_items18(k, L, n_occ, sc['J'], order_J, cv, q152, b, SC, s0row, sel, cuts)
            rows18.append(row)
            flags.append(dict(fl, annotated=w in annotations))
            scenes[w] = {'k': k, 'L': L, 'n_occ': n_occ, 'J': sc['J'], 'D': sc['D'], 'kind': sc['kind'], 'o': sc['o'],
                         'ii': sc['ii'], 'top1': sc['top1'], 'per_mode': sc['per_mode'], 'q152': q152,
                         'wrow': SG.windows_projection(sc, L, n_occ), 'cv': cv, 'meta': meta}
            actions_rows.extend(SG.actions_projection(sc, meta['slot_ids'], meta['cand_ids']))
            windows_rows.append(dict(scenario_id=w, **scenes[w]['wrow']))
            store[w] = SG.store_projection(sc)
            wq.append((w, L, n_occ, q152['H_top1'], q152['S0_top1'], q152['S0_pw'], q152['S0_min']))
            winners.append(original_winner(w, seed, sc, meta))

        stage = 'items_1_8'
        stats = I8.cl197_bootstrap(rows18, M[:2000])
        gate = I8.usability_gate(stats)
        grades = {side: {'signed': I8.signed_grade(stats.get('label_%s_matched' % side)),
                         'absolute': I8.absolute_grade(stats.get('label_%s_absolute_matched' % side))}
                  for side in ('in', 'out')}
        Ls = [s['L'] for s in scenes.values()]
        counts = {'windows': n, 'L0': sum(1 for x in Ls if x == 0), 'L_ge_2': sum(1 for x in Ls if x >= 2),
                  'L_ge_32': sum(1 for x in Ls if x >= 32), 'annotated': sum(1 for f in flags if f['annotated']),
                  'annotation_unresolved_ids': ann_unresolved,
                  'full_fit_undefined': sum(1 for f in flags if f['full_fit_undefined']),
                  'holdout_unavailable': int(sum(r.get('holdout_unavailable', 0) for r in rows18)),
                  'holdout_undefined': int(sum(r.get('holdout_undefined', 0) for r in rows18)),
                  'swap_abstention': sum(1 for f in flags if f['best'] is None),
                  'deletion_abstention': sum(1 for f in flags if f['deletion_abstain']),
                  'annotated_fit_windows': sum(1 for f in flags if f['annotated'] and f['fit']),
                  'annotated_fit_swap_abstention': sum(1 for f in flags if f['annotated'] and f['fit'] and f['best'] is None),
                  'annotated_fit_deletion_abstention': sum(1 for f in flags if f['annotated'] and f['fit'] and f['deletion_abstain']),
                  'cv_unavailable': sum(1 for r in rows18 if r['CV'] is None),
                  'boundary_defined': sum(1 for r in rows18 if r['boundary'] is not None)}
        E_mean = math.fsum(s['q152']['S0_top1'] for s in scenes.values()) / n
        aggregates = {'seed': seed, 'n': n, 'census': census, 'gate': suppress(gate, gate.get('n')), 'E_mean_mm': E_mean,
                      'counts': counts,
                      'items_1_8': {k: suppress(v, v.get('n')) if isinstance(v, dict) and isinstance(v.get('n'), int) else v
                                    for k, v in stats.items()},
                      'grades_item8': grades,
                      'history_tertile_cuts': cuts if hist_units > 4 else {'suppressed_small_cell': True,
                                                                            'units': hist_units},
                      'receipts': {'controls': controls, 'noise_gates': gates}, 'population': population,
                      'release': None if verified is None else {'release_sha256': verified.summary['release_sha256']}}
        endpoint_products = {key: EP.scene_summary((r[i] for r in endpoint_rows), n)
                             for i, key in enumerate(EP.NATIVE)}
        del endpoint_rows
        seed_ctx = {'seed': seed, 'final': final, 'compact': compact, 'scenes': scenes, 'truth': truth, 'M': M, 'D': D,
                    'mapping': mapping, 'metas': metas, 'cache': cache, 'ES': ES, 'SC': SC, 'SCORING': SCORING,
                    'cfg': cfg, 'W': W, 'gate': gate, 'aggregates': aggregates, 'extra': extra, 'stage0': stage0_by,
                    'rows18': rows18, 'mode': mode, 'endpoint_products': endpoint_products}
        for h in hooks:
            stage = h.name
            h.run(seed_ctx)

        stage = 'write'
        W.csv('seed/%d/original/actions.csv' % seed,
              ['window_id', 'a_type', 'o_slot', 'o_id', 'i_id', 'i_index', 'J_top1_mm', 'D_mm'], actions_rows, 'KJ')
        W.csv('seed/%d/original/windows.csv' % seed,
              ['window_id', 'L_w', 'n_occ', 'H_w_mm', 'J_S0_mm', 'max_G_del_mm', 'best_swap'],
              [(r['scenario_id'], r['L_w'], r['n_occ'], r['H_w_mm'], r['J_S0_mm'], r['max_G_del_mm'], r['best_swap'])
               for r in windows_rows], 'KJL')
        t1 = SG.t1_targets([s['q152']['H_top1'] for s in scenes.values()],
                           [s['q152']['Hdel_top1'] for s in scenes.values()])
        W.csv('seed/%d/original/T1_B1.csv' % seed, ['item', 'metric', 'stratum', 'stat', 'value'],
              [('T1', name, 'all', 'scenario-equal mean', v) for name, v in sorted(t1.items())], 'G')
        offs = np.concatenate([[0], np.cumsum([len(store[w]['top1_ade']) for w in final])]).astype(np.int64)
        W.npz('seed/%d/store_%d.npz' % (seed, seed), {
            'window_ids_json': np.frombuffer(json.dumps(final, ensure_ascii=False).encode('utf-8'), dtype=np.uint8),
            'offsets': offs, 'top1_ade': np.concatenate([store[w]['top1_ade'] for w in final]),
            'pw_ade': np.concatenate([store[w]['pw_ade'] for w in final]),
            'min_ade': np.concatenate([store[w]['min_ade'] for w in final]),
            'top1_mode': np.concatenate([store[w]['top1_mode'] for w in final])}, 'KJ')
        W.csv('seed/%d/window_quantities.csv' % seed, ['window_id', 'L_w', 'n_occ', 'H_top1', 'S0_top1', 'S0_pw', 'S0_min'],
              wq, 'KJ')
        lsha, msha = ids_digest(final), DR.matrix_digest(M)
        W.csv('seed/%d/RATIO_COMPONENTS.csv' % seed,
              ['statistic', 'draw', 'num_sum', 'num_count', 'num_mean', 'den_sum', 'den_count', 'den_mean', 'defined',
               'reason', 'final_list_sha256', 'matrix_sha256'],
              [r + (lsha, msha) for r in seed_ctx.get('ratio_components', [])], 'DK')
        W.jsonl('seed/%d/WINNERS.jsonl' % seed, winners, 'KL')
        W.json('seed/%d/SEED_AGGREGATES.json' % seed, aggregates, 'GLK')
        W.endpoint_json('seed/%d/ENDPOINT_AGGREGATES.json' % seed, endpoint_products, n, passer=bool(gate['pass']))
        status = {'seed': seed, 'state': 'complete', 'n': n, 'ordered_ids_sha256': ids_digest(final),
                  'gate_pass': gate['pass'], 'boundary': Boundary.snapshot(), 'seconds': round(time.time() - t0, 1)}
        W.json('seed/%d/INPUT_STATUS.json' % seed, status, 'KL')
        mp = W.manifest('seed/%d/SHA256SUMS.txt' % seed)
        W.seed_state(seed, 'complete', products_sha256=sha256_file(mp))   # binds every seed product (finding 12)
        return status
    except BaseException as e:                                        # finding 10: every failure, bounded labels only
        if mechanism_only:
            from .common import mechanism_exception
            mechanism_exception(e)
        if isinstance(e, Stop) and e.category == 'attempt_consumed':
            # a refused repeat launch leaves the earlier attempt's records untouched (state, access, stop record)
            return {'seed': seed, 'state': 'stopped', 'stop': {'stage': stage, 'category': e.category},
                    'boundary': Boundary.snapshot(), 'unexpected': False}
        if not claimed:                                                    # (b) no state and no stop file
            no_access = all(not os.path.lexists(os.path.join(root, 'run', 'ACCESS_%d.jsonl' % s))
                            for s in SEEDS)
            return {'seed': seed, 'state': 'stopped', 'stop': stop_label(stage, e), 'boundary': Boundary.snapshot(),
                    'unexpected': not isinstance(e, Stop), 'clean_refusal': no_access and isinstance(e, Stop)}
        try:
            rec = stop_record(W, stage, e)
        except OSError:
            rec = dict(stop_label(stage, e), stop_recorded=False)
        try:
            W.seed_state(seed, 'stopped')
        except BaseException:
            rec['state_recorded'] = False
        return {'seed': seed, 'state': 'stopped', 'stop': rec, 'boundary': Boundary.snapshot(),
                'unexpected': not isinstance(e, Stop)}
    finally:
        if prov is not None:
            prov.__dict__.clear()                                     # release provider views and buffers
        prov = truth = annotations = validity = seed_ctx = None
        gc.collect()


def run_autobot_mechanism(*, measured_next, ports, products, ids, eng, cfg, root, release,
                          pkg_root, histories, protected_writer, rebuild_s0):
    """Owner entry for one separately authorized AutoBot mechanism sequence.

    Products and the draw prefix are the bound first-read inputs. The owner
    supplies the real release, its new run root, external histories and the
    label-level writer. The registered provider still consumes one attempt
    per seed. Only the arms hook runs after each completed native truth scan.
    """
    ordered_histories = tuple(histories[seed] for seed in SEEDS)
    if any(history is None for history in ordered_histories):
        raise Stop('launch_history', 'real mechanism requires all three external histories')
    draws = DR.Draws(ids)
    hook = ports.owner.AutoBotMechanismHook(measured_next, ids, products, ports, eng)
    statuses = []
    for seed, history in zip(SEEDS, ordered_histories):
        status = run_seed(seed, cfg, 'real', root, release=release, hooks=(hook,),
                          pkg_root=pkg_root, history=history, mechanism_draws=draws, rebuild_s0=rebuild_s0)
        statuses.append(status)
        if status['state'] != 'complete':
            return tuple(statuses), None
    return tuple(statuses), hook.finish(protected_writer)


def original_winner(sid, seed, sc, meta):
    """One explicit original winner or abstention per final scene (A:217; X A6a): maximum positive legal swap gain,
    ties by smallest outgoing slot then incoming Track.id UTF-8 bytes (CL168 rule); none positive or L = 0 -> abstain."""
    kind, o, ii, D = sc['kind'], sc['o'], sc['ii'], sc['D']
    sw = np.flatnonzero(kind == 2)
    rec = {'scenario_id': sid, 'seed': seed, 'ledger': 'original'}
    if not len(sw) or float(D[sw].max()) <= 0:
        rec.update(kind='abstain')
        return rec
    best = float(D[sw].max())
    tied = [j for j in sw if D[j] == best]
    j = min(tied, key=lambda j: (int(o[j]), meta['cand_ids'][int(ii[j])].encode('utf-8')))
    rec.update(kind='swap', a_type=2, o_slot=int(o[j]), o_id=meta['slot_ids'][int(o[j])], i_index=int(ii[j]),
               i_id=meta['cand_ids'][int(ii[j])], positive_ties=len(tied))
    return rec


def shared_matrix(W, root, final, fold_digest, map_digest, seed, census_digest, census):
    path = os.path.join(root, 'shared', 'SCENE_INDICES.i64')
    if not os.path.exists(path):
        M = DR.build_matrix(len(final))
        pre = DR.prefix_receipt(M, final)
        if not pre['pass']:
            raise Stop('prefix_receipt', 'prefix mismatch')
        W.raw_int64('shared/SCENE_INDICES.i64', M, 'K')
        W.json('shared/PREFIX_RECEIPT.json', pre, 'K')
        W.json('shared/INDEX_RECEIPT.json', dict(DR.index_receipt(M, final, fold_digest, map_digest),
                                                 created_by_seed=seed, eligibility_map_sha256=census_digest,
                                                 C=census['C'], F=census['F']), 'K')
        return M
    with open(os.path.join(root, 'shared', 'INDEX_RECEIPT.json'), encoding='utf-8') as f:
        rec = json.load(f)
    if rec['ordered_ids_sha256'] != ids_digest(final) or rec['fold_sha256'] != fold_digest or rec['n'] != len(final) or \
            rec.get('mapping_sha256') != map_digest or rec.get('eligibility_map_sha256') != census_digest or \
            (rec.get('C'), rec.get('F')) != (census['C'], census['F']):
        raise Stop('final_list_disagreement', 'final list, n or folds differ from the first seed')
    M = np.fromfile(path, dtype='<i8').reshape(rec['shape'])
    if DR.matrix_digest(M) != rec['matrix_sha256_int64_le_c']:
        raise Stop('matrix_digest', 'shared matrix bytes differ')
    return M
