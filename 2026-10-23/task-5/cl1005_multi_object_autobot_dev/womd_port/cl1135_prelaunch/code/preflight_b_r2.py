"""Label-free preflight b of the WOMD multi-object run (dispatch CL1135, P-1 to P-3).  Frozen code v4, unchanged.

The label process's own run() is executed in its own order with the REAL config: environment, code digests, release,
inputs, scoring modules, registered products, matrix, forward child, warm-up.  Only the one call that would open labels
(wmo_gate.open_once) is replaced, so the code below runs at exactly that point and in exactly that module state:
  P-1  the registered scan body calls the registered _prepare() (UniTraj, annotation proto) for the first time;
       must fail: the same load in a forked copy of this process with a fake module of a needed name;
  P-2  the same scan body (unchanged function object) goes over converted TRAINING scenes through the native
       preprocess/process and its output checks; must fail: one validity bit changed;
  P-3  no access record (consume_attempt is replaced by a counter), no provider object is constructed, an audit hook
       refuses every open or listing below the converted evaluation scenes and of the annotation file.
Run mode differs from the formal call in one place only: run() gets mode 'standin' (real mode is not approved here); the
release gate and the child config of real mode are then called at their own places by the two wrappers below.
Only counts, booleans and one maximum difference on training scenes are written.
usage: preflight_b.py V4_DIR CONFIG_REAL CONFIG_REAL_SHA REGISTERED_RELEASE_SHA OUT_DIR        (OUT_DIR must not exist)
"""
import argparse
import copy
import json
import os
import pickle
import sys
import traceback
import types

V4, CFG_REAL, CFG_SHA, REG_SHA, OUT = sys.argv[1:6]
sys.path[0] = V4                                                       # as in `python wmo_label.py`
import numpy as np  # noqa: E402
import wmo_label as LB  # noqa: E402
import wmo_common as U  # noqa: E402

CONVERTED = os.path.realpath('/mnt/evo/thsxw/womd_eval/formal_v1/converted')
FORMAL = '/home/thsxw/cl131/cl1005_multiobj/womd/formal'
REGISTERED = ['/home/thsxw/cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json', REG_SHA]
TRAIN, SHARDS, PER_SHARD = '/mnt/evo/thsxw/womd_train/converted_v2', ('00008', '00020'), 100
GUARD = {'paths': [CONVERTED], 'refused': 0}
S = types.SimpleNamespace(res={}, release=None, consumed=0, prepare_calls=0, done=False)


def hook(event, args):
    if event in ('open', 'os.listdir', 'os.scandir') and args and isinstance(args[0], (str, bytes)):
        p = os.path.realpath(os.fsdecode(args[0]))
        if any(p == q or p.startswith(q + os.sep) for q in GUARD['paths']):
            GUARD['refused'] += 1
            raise PermissionError('preflight guard')


def ok(name, **kv):
    S.res[name] = kv
    print(U.now(), name, 'PASS' if all(v for v in kv.values() if isinstance(v, bool)) else 'FAIL', json.dumps(kv), flush=True)


def forked(fn):
    """fn() in a copy of this process: same modules, same paths, nothing comes back but a small record."""
    r, w = os.pipe()
    pid = os.fork()
    if pid == 0:
        try:
            out = fn()
        except BaseException as e:  # noqa: BLE001
            out = {'raised': type(e).__name__, 'detail': str(e)[:160]}
        os.write(w, json.dumps(out).encode())
        os._exit(0)
    os.close(w)
    with os.fdopen(r, 'rb') as f:
        data = f.read()
    os.waitpid(pid, 0)
    return json.loads(data or b'{"raised": "no answer"}')


def toplevel(folder):
    out = {}
    for x in sorted(os.listdir(folder)):
        p = os.path.join(folder, x)
        if x.endswith('.py'):
            out[x[:-3]] = p
        elif os.path.isfile(os.path.join(p, '__init__.py')):
            out[x] = os.path.join(p, '__init__.py')
    return out


def training_scenes(d, rows, loc):
    """Scenes of the two training shards used by the reader line's supplement-03 rehearsal (read-only), plus two copies
    with one SDC validity bit cleared, written below this preflight's own folder."""
    want, ref = {}, {}

    def add(sid, sdc, path, sha, valid):
        rows.append({'scenario_id': sid, 'sdc_id': sdc, 'cached': True})
        loc[sid] = {'path': path, 'sha256': sha, 'scenario_id': sid, 'sdc_id': sdc}
        want[sid] = valid
    spare = []
    for sh in SHARDS:
        k = 0
        with open(os.path.join(TRAIN, sh, 'raw_identity.jsonl'), encoding='utf-8') as f:
            for line in f:
                r = json.loads(line)
                p = r.get('converted_file') or ''                      # the recorded path; the folder is a link since 12-02
                if not p.startswith(TRAIN + '/') or not os.path.realpath(p).startswith(os.path.realpath(TRAIN) + '/') or int(r.get('sdc_type', 0)) != 1 or not r.get('sdc_current_valid'):
                    continue
                if k == PER_SHARD:
                    spare.append((r, p))
                    break
                with open(p, 'rb') as g:
                    sc = pickle.load(g)
                st = sc['tracks'][str(r['sdc_id'])]['state']
                v = np.asarray(st['valid']).reshape(-1)[21:51].astype(bool)
                add(r['scenario_id'], str(r['sdc_id']), p, U.sha_file(p), v)
                # independent reference: frames 21-50 in the frame-20 ego frame
                xy, h = np.asarray(st['position'], dtype=np.float64)[:, :2], float(np.asarray(st['heading']).reshape(-1)[20])
                q = xy[21:51] - xy[20]
                ref[r['scenario_id']] = np.stack([q[:, 0] * np.cos(h) + q[:, 1] * np.sin(h), -q[:, 0] * np.sin(h) + q[:, 1] * np.cos(h)], 1)
                k += 1
    natural = sum(not v.all() for v in want.values())
    for (r, p), fr in zip(spare, (25, 50)):
        with open(p, 'rb') as g:
            sc = pickle.load(g)
        add(r['scenario_id'], str(r['sdc_id']), *cleared(sc, str(r['sdc_id']), fr, os.path.join(d, 'cleared_%d.pkl' % fr)))
    return want, ref, natural


def cleared(scene, sdc, frame, path):
    """A copy of one training scene with one SDC validity bit set to 0; returns path, digest, validity 21-50."""
    sc = copy.deepcopy(scene)
    v = np.array(sc['tracks'][sdc]['state']['valid'])
    v.reshape(-1)[frame] = 0
    sc['tracks'][sdc]['state']['valid'] = v
    U.put(path, pickle.dumps(sc))
    return path, U.sha_file(path), v.reshape(-1)[21:51].astype(bool)


def probe(mode, cfg, root, mapping, cache, _release, start_record, on_stage):
    """Runs instead of wmo_gate.open_once."""
    from womdr import provider as PV
    import wmo_gate as G
    run_dir = os.path.join(root, 'run')
    ev = [json.loads(x) for x in open(os.path.join(run_dir, 'EVENTS.jsonl'), encoding='utf-8')]
    need = ('analysis_core', 'cl240_core', 'cl243_core', 'cl244_core', 'cl245_core', 'cl253_core', 'cl259_core', 'cl1005_core', 'wmo_core')
    native = ('window_candidates_stage0_v2', 'unitraj', 'unitraj.datasets', 'metadrive', 'scenarionet', 'omegaconf', 'torch', 'causal_labels_pb2')
    warm = [e for e in ev if e['event'] == 'warmup']
    ok('P1_state_before_the_load', stages=[e['stage'] for e in ev if e['event'] == 'stage'] == ['environment', 'inputs', 'child', 'before_access'],
       scoring_modules_loaded=all(m in sys.modules for m in need), native_code_absent=not any(m in sys.modules for m in native[:5]), native_libraries_loaded_before=[m for m in native[5:] if m in sys.modules], release_checked=S.release is not None,
       child_ready=any(e['event'] == 'child_ready' for e in ev), warmup_done=len(warm) == 1, warmup_scene_seeds=warm[0]['scene_seeds'] if warm else 0,
       warmup_bitwise=warm[0]['bitwise'] if warm else 0, start_record_fields=sorted(start_record) == sorted(('event', 'purpose', 'mode', 'run_root', 'config_sha256', 'release_sha256',
                                                                              'shared_log_start_line_sha256', 'scan_tag', 'seeds', 'pid', 'time')))
    PV.check_source_metadata(S.release, mapping['prenative'], mapping['stage0'])
    # same names on both sides? (listing of the four folders the native load puts on the path)
    real, proto = cfg['real'], S.release._annotations['proto_dir']
    folders = [real['stage0_code'], real['unitraj_root'], '/home/thsxw/cl133/src/MetaDrive', proto]
    offered = {}
    for f in folders:
        for k, p in toplevel(f).items():
            offered.setdefault(k, p)
    before = {m: getattr(x, '__file__', None) for m, x in sys.modules.items()}
    # the other direction: names the native folders offer that are ALREADY loaded from somewhere else
    ok('P1_names', offered_by_native_folders=len(offered), loaded_before=len({m.split('.')[0] for m in before}), already_loaded_same_name=sorted(set(offered) & {m.split('.')[0] for m in before}))
    PV.consume_attempt = lambda *a, **k: setattr(S, 'consumed', S.consumed + 1)        # P-3: no access record

    def provider(loc, prepare=None):
        """The attributes RealProvider.scan and _prepare read; not a RealProvider object."""
        p = types.SimpleNamespace(verified=G.Release('preflight-b', os.path.realpath(root), loc, S.release._annotations), cfg=cfg, run_dir=run_dir,
                                  _scanned=False, _scan_done=False, _annotated=False)
        p._prepare = prepare or (lambda: PV.RealProvider._prepare(p))
        return p

    def load(fake=None):
        if fake:
            sys.modules[fake] = types.ModuleType(fake)
        ds, lab = PV.RealProvider._prepare(provider({}))
        return {'loaded': type(ds).__name__ == 'Stage0Dataset' and lab.__name__ == 'CausalLabels'}
    c0, c1, c2 = forked(load), forked(lambda: load('omegaconf')), forked(lambda: load('causal_labels_pb2'))
    ok('P1_must_fail', control_without_fake_loads=c0 == {'loaded': True}, fake_omegaconf_stops=c1.get('raised') == 'Stop', fake_proto_stops=c2.get('raised') == 'Stop',
       details=[c0, c1, c2])
    # ------------------------------------------------------------------------- P-1 and P-2: one pass, formal order
    d = os.path.join(OUT, 'training_copies')
    os.mkdir(d, 0o700)
    rows, loc, kept = [], {}, {}

    def prepare():
        S.prepare_calls += 1
        try:
            kept['ds'], kept['lab'] = PV.RealProvider._prepare(kept['p'])
        except BaseException as e:  # noqa: BLE001
            c = e.__context__ or e
            kept['why'] = ''.join(traceback.format_exception(type(c), c, c.__traceback__))[-3000:]
            raise
        # only now: the scan iterates `rows` after this returns, and unpickling before the load would change the state under test
        kept['want'], kept['ref'], kept['natural'] = training_scenes(d, rows, loc)
        return kept['ds'], kept['lab']
    kept['p'] = provider(loc, prepare)

    def go(p, rows):
        out = []
        for sid, valid, gt in PV.RealProvider.scan(p, G.SCAN_TAG, rows):
            v = np.asarray(valid)
            if v.shape != (30,) or v.dtype != np.bool_:                # the four checks of wmo_gate.open_once
                raise RuntimeError('validity must be exactly 30 bits')
            if v.all() and (gt is None or np.asarray(gt).shape != (30, 2)):
                raise RuntimeError('cached eligible scene without native truth')
            if not v.all() and gt is not None:
                raise RuntimeError('coordinates for an ineligible or uncached scene')
            out.append((sid, v, gt))
        return out
    try:
        got = go(kept['p'], rows)
        why = ''
    except BaseException as e:  # noqa: BLE001
        got, why = [], '%s: %s' % (type(e).__name__, str(e)[:200])
    if 'ds' in kept:
        ST = sys.modules['window_candidates_stage0_v2']
        files = {m: getattr(x, '__file__', None) or '' for m, x in sys.modules.items()}
        strays = sorted(m for m, p in files.items() if p and ((m.startswith('unitraj.') and not p.startswith(real['unitraj_root'] + '/')) or
                                                              (m.startswith('metadrive') and not p.startswith('/home/thsxw/cl133/src/MetaDrive/'))))
        ok('P1_registered_load_in_formal_order', dataset_is_stage0=type(kept['ds']) is ST.Stage0Dataset, annotation_class=kept['lab'].__name__ == 'CausalLabels',
           stage0_file=ST.__file__ == os.path.join(real['stage0_code'], 'window_candidates_stage0_v2.py'), proto_file=os.path.dirname(sys.modules['causal_labels_pb2'].__file__) == proto,
           called_once=S.prepare_calls == 1, modules_from_elsewhere=strays, no_stray=strays == [],
           earlier_modules_unchanged=all(files.get(m) == (p or '') for m, p in before.items()), modules_added=len(set(files) - set(before)))
    else:
        ok('P1_registered_load_in_formal_order', loaded=False, why=why, trace=kept.get('why', ''))
    want, ref, natural = kept.get('want', {}), kept.get('ref', {}), kept.get('natural', -1)
    el = [x for x in got if x[1].all()]
    diff = max([float(np.abs(g - ref[s]).max()) for s, _, g in el if s in ref] or [-1.0])
    ok('P2_training_scenes', stopped=why, selected=len(rows), some_selected=len(rows) > 0, scenes=len(got), all_scenes_passed=len(got) == len(rows) == 2 * PER_SHARD + 2, order=[x[0] for x in got] == [r['scenario_id'] for r in rows],
       validity_equals_source=bool(got) and all(np.array_equal(v, want[s]) for s, v, _ in got), eligible=len(el), naturally_ineligible=natural,
       two_cleared_copies_are_ineligible=sum(not x[1].all() for x in got) == natural + 2, max_abs_diff_to_independent_transform_m=diff, diff_below_1e_3_m=0 <= diff < 1e-3)
    # ------------------------------------------------------------------------- P-2 must fail: one validity bit
    again = lambda: (kept['ds'], kept['lab'])  # noqa: E731

    class Flipped:
        preprocess = staticmethod(lambda sc: kept['ds'].preprocess(sc))

        @staticmethod
        def process(x):
            o = kept['ds'].process(x)
            m = np.array(o[0]['center_gt_trajs_mask'])
            m[7] = 1 - m[7]
            o[0]['center_gt_trajs_mask'] = m
            return o
    if el:
        one = [r for r in rows if r['scenario_id'] == el[0][0]]
        sid, sdc = one[0]['scenario_id'], one[0]['sdc_id']
        with open(loc[sid]['path'], 'rb') as g:
            q, sha2, _ = cleared(pickle.load(g), sdc, 33, os.path.join(d, 'must_fail_33.pkl'))

        def case(l, prep):
            try:
                out = go(provider(l, prep), one)
                return 'passed: validity %s' % ('as registered' if np.array_equal(out[0][1], want[sid]) else 'differs from the registered one')
            except Exception as e:  # noqa: BLE001
                return '%s: %s' % (type(e).__name__, str(e)[:120])
        a = case({sid: dict(loc[sid], path=q)}, again)
        b = case({sid: dict(loc[sid], path=q, sha256=sha2)}, again)
        c = case(loc, lambda: (Flipped, kept['lab']))
        z = case(loc, again)
        ok('P2_must_fail', bit_changed_in_the_file_stops='source_authentication' in a, bit_changed_and_digest_updated_is_seen=b.endswith('differs from the registered one'),
           bit_changed_in_the_native_mask_stops='mask_identity' in c, same_scene_unchanged_passes=z.endswith('as registered'), details=[a, b, c, z])
    else:
        ok('P2_must_fail', ran=False)
    ok('P3_no_access', refused_opens_zero=GUARD['refused'] == 0, no_access_record=not [f for f in os.listdir(run_dir) if f.startswith('ACCESS')], no_provider_constructed=PV.Boundary.real_constructed == 0,
       no_annotation_lookup=PV.Boundary.real_annotation_lookups == 0, access_call_was_a_counter=S.consumed == (5 if el else 1), formal_folder_absent=not os.path.lexists(FORMAL), server_log_absent=not os.path.exists(cfg['access_log']),
       lookups_on_training_scenes=PV.Boundary.real_lookups)
    S.done = True
    raise LB.Injected('preflight b ends at the place of the opening')


def main():
    os.umask(0o077)
    os.makedirs(OUT)                                                   # exists -> stop
    sys.addaudithook(hook)
    for what in (lambda: open(os.path.join(CONVERTED, 'guard_probe'), 'rb'), lambda: os.listdir(CONVERTED)):
        try:
            what()
        except PermissionError:
            pass
    ok('P3_guard_refuses', one_open_and_one_listing_refused=GUARD['refused'] == 2)
    GUARD['refused'] = 0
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
    a = argparse.Namespace(config=CFG_REAL, config_sha=CFG_SHA, root=root, mode='standin', release=None, release_sha=None, shared_line=None)
    end = ''
    R = LB.Run(a, cfg)
    try:
        LB.run(R)
    except LB.Injected as e:
        end = str(e)
    except BaseException as e:  # noqa: BLE001
        end = '%s at %s: %s' % (type(e).__name__, R.stage, str(e)[:300])
    ok('run_reached_the_opening', probe_finished=S.done, ended_there=end == 'preflight b ends at the place of the opening', end=end, stage=R.stage)
    good = all(v for c in S.res.values() for v in c.values() if isinstance(v, bool)) and len(S.res) == 9
    U.put_json(os.path.join(OUT, 'PREFLIGHT_B.json'), {'pass': good, 'checks': S.res, 'finished': U.now(), 'config_real_sha256': CFG_SHA, 'registered_release': REGISTERED,
                                                       'training_source': [TRAIN, list(SHARDS), PER_SHARD], 'script_sha256': U.sha_file(os.path.abspath(__file__))})
    print('PREFLIGHT B', 'PASS' if good else 'FAIL', flush=True)
    return 0 if good else 1


if __name__ == '__main__':
    sys.exit(main())
