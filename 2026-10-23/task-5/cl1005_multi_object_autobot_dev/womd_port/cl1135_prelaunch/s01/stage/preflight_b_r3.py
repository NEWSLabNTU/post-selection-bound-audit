"""Label-free preflight b of the WOMD multi-object run (dispatch CL1135 with supplement CL1142, P-1 to P-3).  Frozen v4.

One CASE per interpreter, so that the clean case holds no deliberate failure and nothing native is loaded before it:
  positive   P-1 and P-2 and P-3 in the formal order
  neg_load   P-1 must fail: a module the registered load really imports has wrong content
  neg_mask   P-2 must fail: one of the first 30 bits of the native mask flipped, source validity untouched
  neg_guard  P-3 must fail: one open and one listing of the evaluation scene folder (refused before they happen)

The label process's own run() goes its own way with the REAL config: environment, code digests, release, inputs, matrix,
scoring modules, live warmed child, metadata check.  Only wmo_gate.open_once is replaced, at its own place, by probe().
What of the formal path is left out or replaced (also written to the output as REPLACED):
  1 run() gets mode 'standin' (real mode is not approved here); verify_release and the real-mode child config are called
    at their own places by two wrappers, with a preflight release that is no ruling;
  2 open_once: the server-side start line is not written;
  3 RealProvider is never constructed: scan() and _prepare() run as the unchanged functions on a plain object that holds
    the config, the verified metadata and the locators of the training scenes;
  4 in scan(): consume_attempt is a counter, no access record is written;
  5 the dataset scan() gets is a recorder around the registered Stage0Dataset: same preprocess and process, the output is
    also checked on its own (neg_mask: and one bit flipped);
  6 annotations() is not called; the annotation file is guarded as soon as the release names it (the folder from the start);
  7 this file is the main program and imports wmo_label as a module; it has itself imported argparse copy json os pickle
    sys traceback types, numpy and wmo_common before run() starts (wmo_label imports the last two first as well).
usage: preflight_b_r3.py CASE V4_DIR CONFIG_REAL CONFIG_REAL_SHA REGISTERED_RELEASE_SHA SELECTED_JSON SELECTED_SHA OUT_DIR
"""
import argparse
import copy
import json
import os
import pickle
import sys
import traceback
import types

CASE, V4, CFG_REAL, CFG_SHA, REG_SHA, SEL, SEL_SHA, OUT = sys.argv[1:9]
sys.path[0] = V4                                                       # as in `python wmo_label.py`
import numpy as np  # noqa: E402
import wmo_label as LB  # noqa: E402
import wmo_common as U  # noqa: E402

CONVERTED = os.path.realpath('/mnt/evo/thsxw/womd_eval/formal_v1/converted')
FORMAL = '/home/thsxw/cl131/cl1005_multiobj/womd/formal'
REGISTERED = ['/home/thsxw/cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json', REG_SHA]
GUARD = {'paths': [CONVERTED], 'refused': []}
S = types.SimpleNamespace(res={}, release=None, consumed=0, done=False, modules={})
SCORING = ('analysis_core', 'cl240_core', 'cl243_core', 'cl244_core', 'cl245_core', 'cl253_core', 'cl259_core', 'cl1005_core', 'wmo_core')
NATIVE = ('window_candidates_stage0_v2', 'unitraj', 'unitraj.datasets.base_dataset', 'unitraj.datasets.common_utils', 'metadrive', 'scenarionet', 'causal_labels_pb2')
SHARED = ('omegaconf', 'torch', 'numpy', 'scipy', 'pandas', 'google.protobuf', 'adapters')
EXPECTED = {'positive': 5, 'neg_load': 4, 'neg_mask': 5, 'neg_guard': 1}


def hook(event, args):
    if event in ('open', 'os.listdir', 'os.scandir') and args and isinstance(args[0], (str, bytes)):
        p = os.path.realpath(os.fsdecode(args[0]))
        if any(p == q or p.startswith(q + os.sep) for q in GUARD['paths']):
            GUARD['refused'].append(event)
            raise PermissionError('preflight guard')


def ok(name, **kv):
    S.res[name] = kv
    print(U.now(), name, 'PASS' if all(v for v in kv.values() if isinstance(v, bool)) else 'FAIL', json.dumps(kv, ensure_ascii=False), flush=True)


def files():
    return {m: getattr(x, '__file__', None) or '' for m, x in list(sys.modules.items())}


class Recorder:
    """Registered dataset, output checked a second time here, item by item, against validity read from the source file."""

    def __init__(self, ds, want, flip=False):
        self.ds, self.want, self.flip, self.n, self.bad, self.last = ds, want, flip, {}, [], None

    def preprocess(self, scene):
        self.last = scene['id']
        self.n['entered_native_branch'] = self.n.get('entered_native_branch', 0) + 1
        return self.ds.preprocess(scene)

    def process(self, x):
        out = self.ds.process(x)
        w = self.want[self.last]
        o = out[0]
        g, m = np.asarray(o['center_gt_trajs']), np.asarray(o['center_gt_trajs_mask'])
        for k, v in (('one_output', len(out) == 1), ('centre_object_is_the_ego', str(o['center_objects_id']) == w['sdc_id']), ('scenario_named_in_output', 'scenario_id' in o), ('scenario_id_equal', str(o.get('scenario_id')) == self.last),
                     ('target_dimensions', g.ndim == 2 and g.shape[0] >= 30 and g.shape[1] >= 2 and m.ndim == 1 and m.shape[0] >= 30),
                     ('first_30_mask_bits_equal', np.array_equal(m[:30].astype(bool), w['valid'])), ('coordinates_finite', bool(np.isfinite(g[:30, :2]).all())), ('source_validity_all_true', bool(w['valid'].all()))):
            self.n[k] = self.n.get(k, 0) + int(v)
        if self.flip:
            m = np.array(m)
            m[7] = 1 - m[7]
            o['center_gt_trajs_mask'] = m
        return out


def scenes(d, rows, loc, want, ref):
    """The chosen training scenes plus two copies with one ego validity bit cleared (they must skip the native branch)."""
    with open(SEL, encoding='utf-8') as f:
        sel = json.load(f)

    def add(r, path, sha, valid):
        sid = r['scenario_id']
        rows.append({'scenario_id': sid, 'sdc_id': r['sdc_id'], 'cached': True})
        loc[sid] = {'path': path, 'sha256': sha, 'scenario_id': sid, 'sdc_id': r['sdc_id']}
        want[sid] = {'sdc_id': r['sdc_id'], 'valid': valid}
    for r in sel['chosen']:
        with open(r['path'], 'rb') as g:
            st = pickle.load(g)['tracks'][r['sdc_id']]['state']
        add(r, r['path'], r['sha256'], np.asarray(st['valid']).reshape(-1)[21:51].astype(bool))
        xy, h = np.asarray(st['position'], dtype=np.float64)[:, :2], float(np.asarray(st['heading']).reshape(-1)[20])
        q = xy[21:51] - xy[20]                                         # independent: frames 21-50 in the frame-20 ego frame
        ref[r['scenario_id']] = np.stack([q[:, 0] * np.cos(h) + q[:, 1] * np.sin(h), -q[:, 0] * np.sin(h) + q[:, 1] * np.cos(h)], 1)
    for r, fr in zip(sel['spare'], (25, 50)):
        with open(r['path'], 'rb') as g:
            sc = copy.deepcopy(pickle.load(g))
        v = np.array(sc['tracks'][r['sdc_id']]['state']['valid'])
        v.reshape(-1)[fr] = 0
        sc['tracks'][r['sdc_id']]['state']['valid'] = v
        p = os.path.join(d, 'cleared_%d.pkl' % fr)
        U.put(p, pickle.dumps(sc))
        add(r, p, U.sha_file(p), v.reshape(-1)[21:51].astype(bool))


def go(PV, G, p, rows):
    out = []
    for sid, valid, gt in PV.RealProvider.scan(p, G.SCAN_TAG, rows):
        v = np.asarray(valid)
        if v.shape != (30,) or v.dtype != np.bool_:                    # the checks of wmo_gate.open_once
            raise RuntimeError('validity must be exactly 30 bits')
        if v.all() and (gt is None or np.asarray(gt).shape != (30, 2)):
            raise RuntimeError('cached eligible scene without native truth')
        if not v.all() and gt is not None:
            raise RuntimeError('coordinates for an ineligible or uncached scene')
        out.append((sid, v, gt))
    return out


def probe(mode, cfg, root, mapping, cache, _release, start_record, on_stage):
    """Runs instead of wmo_gate.open_once."""
    from womdr import provider as PV
    import wmo_gate as G
    run_dir, real, proto = os.path.join(root, 'run'), cfg['real'], S.release._annotations['proto_dir']
    PV.check_source_metadata(S.release, mapping['prenative'], mapping['stage0'])
    ev = [json.loads(x) for x in open(os.path.join(run_dir, 'EVENTS.jsonl'), encoding='utf-8')]
    warm = [e for e in ev if e['event'] == 'warmup']
    before = files()
    ok('P1_state_before_the_load', stages=[e['stage'] for e in ev if e['event'] == 'stage'] == ['environment', 'inputs', 'child', 'before_access'], scoring_modules_loaded=all(m in before for m in SCORING),
       native_code_absent=not any(m in before for m in NATIVE), release_checked=S.release is not None, source_metadata_checked=True, child_ready=any(e['event'] == 'child_ready' for e in ev), child_alive=not any(e['event'] == 'child_gone' for e in ev),
       warmup_done=len(warm) == 1 and warm[0]['bitwise'] == warm[0]['scene_seeds'] == 150, already_loaded_shared=[m for m in SHARED if m in before], modules_loaded=len(before))
    PV.consume_attempt = lambda *a, **k: setattr(S, 'consumed', S.consumed + 1)

    def standin(loc):
        return types.SimpleNamespace(verified=G.Release('preflight-b', os.path.realpath(root), loc, S.release._annotations), cfg=cfg, run_dir=run_dir, _scanned=False, _scan_done=False, _annotated=False)
    if CASE == 'neg_load':
        reads = []

        class Wrong(types.ModuleType):
            def __getattribute__(self, k):
                if not k.startswith('__'):
                    reads.append(k)
                return super().__getattribute__(k)
        fake = Wrong('window_candidates_stage0_v2')
        fake.UR = '/nonexistent/another_unitraj'
        sys.modules['window_candidates_stage0_v2'] = fake
        try:
            PV.RealProvider._prepare(standin({}))
            said = 'loaded'
        except Exception as e:  # noqa: BLE001
            said = '%s: %s' % (type(e).__name__, e)
        ok('P1_must_fail', the_load_read_the_fake=reads == ['UR'], refused_by_its_own_check=said == 'Stop: provider_setup: Stage0 module binds another UniTraj root', fake_still_in_place=sys.modules['window_candidates_stage0_v2'] is fake,
           nothing_native_followed=not any(m in sys.modules for m in NATIVE[1:]), said=said, attributes_read=reads)
    else:
        rows, loc, want, ref, kept = [], {}, {}, {}, {}
        d = os.path.join(OUT, 'training_copies')
        os.mkdir(d, 0o700)
        p = standin(loc)

        def prepare():                                                 # scan() calls self._prepare() at its own place
            try:
                kept['ds'], kept['lab'] = PV.RealProvider._prepare(p)
            except BaseException as e:  # noqa: BLE001
                c = e.__context__ or e
                kept['why'] = ''.join(traceback.format_exception(type(c), c, c.__traceback__))[-3000:]
                raise
            kept['after'] = files()
            scenes(d, rows, loc, want, ref)                            # only now: unpickling earlier would change the state under test
            kept['rec'] = Recorder(kept['ds'], want, flip=CASE == 'neg_mask')
            if CASE == 'neg_mask':
                first = next(r for r in rows if want[r['scenario_id']]['valid'].all())
                rows[:] = [first]
            return kept['rec'], kept['lab']
        p._prepare = prepare
        try:
            got, why = go(PV, G, p, rows), ''
        except BaseException as e:  # noqa: BLE001
            got, why = [], '%s: %s' % (type(e).__name__, str(e)[:200])
        af = kept.get('after', {})
        ST = sys.modules.get('window_candidates_stage0_v2')
        S.modules = {m: {'loaded_before_the_call': m in before, 'file_after': af.get(m)} for m in SCORING + NATIVE + SHARED}
        strays = sorted(m for m, x in af.items() if x and ((m.split('.')[0] == 'unitraj' and not x.startswith(real['unitraj_root'] + '/')) or (m.split('.')[0] == 'metadrive' and not x.startswith('/home/thsxw/cl133/src/MetaDrive/'))))
        ok('P1_registered_load_in_formal_order', loaded='ds' in kept, dataset_type=type(kept.get('ds')).__module__ + '.' + type(kept.get('ds')).__name__, annotation_type=str(getattr(kept.get('lab'), '__name__', None)),
           dataset_is_stage0=ST is not None and type(kept.get('ds')) is ST.Stage0Dataset, annotation_class=getattr(kept.get('lab'), '__name__', '') == 'CausalLabels',
           stage0_file=af.get('window_candidates_stage0_v2') == os.path.join(real['stage0_code'], 'window_candidates_stage0_v2.py'), proto_file=os.path.dirname(af.get('causal_labels_pb2') or '') == proto, no_module_from_elsewhere=strays == [],
           earlier_modules_unchanged=all(af.get(m) == x for m, x in before.items()), modules_added=len(set(af) - set(before)), provider_file_sha256=U.sha_file(PV.__file__), trace=kept.get('why', ''))
        n = dict(kept['rec'].n) if 'rec' in kept else {}
        if CASE == 'positive':
            el = [x for x in got if x[1].all()]
            diff = max([float(np.abs(g - ref[s]).max()) for s, _, g in el if s in ref] or [-1.0])
            native = n.get('entered_native_branch', 0)
            ok('P2_training_scenes', stopped=why, scan_went_to_the_end=why == '' and len(got) == len(rows) > 0, scenes=len(rows), at_least_one_entered_the_native_branch=native >= 1, native_branch=native, native_equals_eligible=native == len(el),
               every_item_holds_for_every_native_scene=len(n) == 9 and all(v == native for v in n.values()), items=n, two_cleared_copies_skip_it=len(rows) - native == 2 + sum(not want[r['scenario_id']]['valid'].all() for r in rows[:-2]),
               validity_equals_source=bool(got) and all(np.array_equal(v, want[s]['valid']) for s, v, _ in got), max_abs_diff_to_independent_transform_m=diff, diff_below_1e_3_m=0 <= diff < 1e-3)
        else:
            q = standin(loc)
            q._prepare = lambda: (kept['ds'], kept['lab'])
            try:
                again = len(go(PV, G, q, rows))
            except Exception as e:  # noqa: BLE001
                again = '%s: %s' % (type(e).__name__, str(e)[:120])
            ok('P2_must_fail', entered_the_native_branch=n.get('entered_native_branch') == 1, source_validity_untouched=n.get('source_validity_all_true') == 1, native_mask_was_right_before_the_flip=n.get('first_30_mask_bits_equal') == 1,
               stopped_at_the_mask=why == 'Stop: mask_identity: native mask differs from source validity', said=why, same_scene_without_the_flip_passes=again == 1)
    ok('P3_no_access', refused_zero=GUARD['refused'] == [], no_access_record=not [f for f in os.listdir(run_dir) if f.startswith('ACCESS')], no_provider_constructed=PV.Boundary.real_constructed == 0, no_annotation_lookup=PV.Boundary.real_annotation_lookups == 0,
       access_calls_counted=S.consumed, access_calls_as_expected=S.consumed == {'positive': 1, 'neg_load': 0, 'neg_mask': 2}[CASE], formal_folder_absent=not os.path.lexists(FORMAL), server_log_absent=not os.path.exists(cfg['access_log']))
    S.done = True
    raise LB.Injected('preflight b ends at the place of the opening')


def finish(extra):
    good = all(v for c in S.res.values() for v in c.values() if isinstance(v, bool)) and len(S.res) == EXPECTED[CASE]
    U.put_json(os.path.join(OUT, 'PREFLIGHT_B.json'), dict(extra, case=CASE, as_it_must_be=good, checks=S.res, modules=S.modules, finished=U.now(), script_sha256=U.sha_file(os.path.abspath(__file__)),
                                                           REPLACED=__doc__.split('REPLACED):')[1].split('usage:')[0].strip().split('\n')))
    print('PREFLIGHT B', CASE, 'PASS' if good else 'FAIL', flush=True)
    return 0 if good else 1


def main():
    os.umask(0o077)
    os.makedirs(OUT)                                                   # exists -> stop
    sys.addaudithook(hook)
    if CASE == 'neg_guard':
        said = []
        for what in (lambda: open(os.path.join(CONVERTED, 'guard_probe'), 'rb'), lambda: os.listdir(CONVERTED), lambda: os.scandir(CONVERTED)):
            try:
                what()
                said.append('went through')
            except PermissionError as e:
                said.append(str(e))
        ok('P3_must_fail', one_open_and_two_ways_of_listing_refused=GUARD['refused'] == ['open', 'os.listdir', 'os.scandir'] and said == ['preflight guard'] * 3, said=said)
        return finish({})
    if U.sha_file(SEL) != SEL_SHA:
        raise SystemExit('selection digest')
    cfg = U.load_config(CFG_REAL, CFG_SHA)
    root = os.path.join(OUT, 'root')
    os.makedirs(os.path.join(root, 'run'), mode=0o700)
    import wmo_gate as G                                               # json, os, numpy, wmo_common: all loaded already
    check_code, child_configs = U.check_code, U.child_configs

    def check_code_then_release(c):
        check_code(c)
        note = os.path.join(OUT, 'NOT_A_RULING.txt')
        U.put(note, b'preflight b, no label: this is not a ruling and releases nothing\n')
        p = os.path.join(OUT, 'PREFLIGHT_RELEASE.json')
        U.put_json(p, {'purpose': G.PURPOSE, 'mode': 'real', 'run_root': root, 'config_sha256': CFG_SHA, 'registered_release': REGISTERED,
                       'owner_ruling': [note, U.sha_file(note)], 'shared_log_start_line_sha256': 'preflight'})
        S.release = G.verify_release(p, U.sha_file(p), CFG_SHA, root, 'preflight')
        GUARD['paths'].append(os.path.realpath(S.release._annotations['path']))
    U.check_code = check_code_then_release
    U.child_configs = lambda c, work, _mode, test=None: child_configs(c, work, 'real', test)
    G.open_once = probe
    end, R = '', LB.Run(argparse.Namespace(config=CFG_REAL, config_sha=CFG_SHA, root=root, mode='standin', release=None, release_sha=None, shared_line=None), cfg)
    try:
        LB.run(R)
    except LB.Injected as e:
        end = str(e)
    except BaseException as e:  # noqa: BLE001
        end = '%s at %s: %s' % (type(e).__name__, R.stage, str(e)[:300])
    ok('run_reached_the_opening', probe_finished=S.done, ended_there=end == 'preflight b ends at the place of the opening', end=end, stage=R.stage)
    return finish({'config_real_sha256': CFG_SHA, 'registered_release': REGISTERED, 'selection_sha256': SEL_SHA})


if __name__ == '__main__':
    sys.exit(main())
