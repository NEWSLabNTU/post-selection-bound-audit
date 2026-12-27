"""Label-free preflight of the parts of the real branch that the rehearsal cannot reach (frozen code v4, unchanged).

The registered provider writes its access record first and loads UniTraj and the annotation proto afterwards
(womdr/provider.py RealProvider.scan -> _prepare).  A failure there would consume the one opening before a label is
read.  This script runs in the environment of the label process and
  1  refuses, through an audit hook, every open() below the converted scenarios and of the annotation file;
  2  binds the registered release through wmo_gate.verify_release (paths and digests only) and runs the registered
     metadata check on all pre-native scenarios;
  3  runs the registered _prepare() itself (code and yaml only: Stage0Dataset.load_data is a no-op);
  4  sends four fabricated scenes through the whole real branch of wmo_gate.open_once (digest, identity, validity, native
     result checks), plus a tampered one that must stop and whose root must refuse a second opening;
  5  with those modules loaded, runs the stand-in label process in this same process up to the main results, which must
     equal the rehearsal's (interference of the loaded modules with the scoring).
usage: preflight_real.py V4_DIR CONFIG_REAL CONFIG_STANDIN FULL_MAIN.json OUT_DIR        (OUT_DIR must not exist)
"""
import json
import os
import pickle
import sys

V4, CFG_REAL, CFG_STANDIN, FULL_MAIN, OUT = sys.argv[1:6]
sys.path.insert(0, V4)
import numpy as np  # noqa: E402
import wmo_common as U  # noqa: E402
import wmo_gate as G  # noqa: E402
import wmo_label as LB  # noqa: E402

CONVERTED = os.path.realpath('/mnt/evo/thsxw/womd_eval/formal_v1/converted')
REGISTERED = ['/home/thsxw/cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json', sys.argv[6]]
GUARD = {'paths': [CONVERTED], 'refused': 0}


def hook(event, args):
    if event == 'open' and args and isinstance(args[0], (str, bytes)):
        p = os.path.realpath(os.fsdecode(args[0]))
        if any(p == q or p.startswith(q + os.sep) for q in GUARD['paths']):
            GUARD['refused'] += 1
            raise PermissionError('preflight guard')


def strip(o):
    if isinstance(o, dict):
        return {k: strip(v) for k, v in o.items() if k not in ('timing', 'config_sha256')}
    return [strip(v) for v in o] if isinstance(o, list) else o


def release(d, root, cfg_sha, registered):
    note = os.path.join(d, 'NOT_A_RULING.txt')
    U.put(note, b'preflight with no label: this is not a ruling and releases nothing\n')
    p = os.path.join(d, 'PREFLIGHT_RELEASE.json')
    U.put_json(p, {'purpose': G.PURPOSE, 'mode': 'real', 'run_root': root, 'config_sha256': cfg_sha, 'registered_release': registered,
                   'owner_ruling': [note, U.sha_file(note)], 'shared_log_start_line_sha256': 'preflight'})
    return G.verify_release(p, U.sha_file(p), cfg_sha, root, 'preflight')


def main():
    os.umask(0o077)
    os.makedirs(OUT)                                                   # exists -> stop
    sys.addaudithook(hook)
    res = {}

    def ok(name, **kv):
        res[name] = kv
        print(U.now(), name, 'PASS' if all(v for k, v in kv.items() if isinstance(v, bool)) else 'FAIL', json.dumps(kv), flush=True)
    try:
        open(os.path.join(CONVERTED, 'guard_probe'))
        g = False
    except PermissionError:
        g = True
    ok('1_guard', converted_refused=g)
    GUARD['refused'] = 0
    from womdr import environment as ENV, provider as PV
    with open(CFG_REAL, encoding='utf-8') as f:
        cfg = json.load(f)
    root = os.path.join(OUT, 'root_meta')
    os.makedirs(os.path.join(root, 'run'))
    ok('1_environment', **{k: bool(v) for k, v in ENV.establish(cfg, root).items()})
    U.check_code(cfg)
    I = U.Inputs(cfg, lambda m: print(U.now(), m, flush=True))
    # ---------------------------------------------------------------- 2. registered locators and join map
    rel = release(os.path.join(OUT), root, U.sha_file(CFG_REAL), REGISTERED)
    GUARD['paths'].append(os.path.realpath(rel._annotations['path']))
    PV.check_source_metadata(rel, I.mapping['prenative'], I.mapping['stage0'])
    inside = [os.path.realpath(v['path']).startswith(CONVERTED + os.sep) for v in rel._locators.values()]
    exist = [os.path.isfile(v['path']) for v in rel._locators.values()]
    ok('2_registered_metadata', all_below_the_guarded_folder=all(inside), all_files_present=all(exist), locators=len(inside), annotation_file_present=os.path.isfile(rel._annotations['path']))
    # ---------------------------------------------------------------- 3. the registered _prepare()
    p = object.__new__(PV.RealProvider)
    p.verified, p.cfg, p.run_dir = rel, cfg, os.path.join(root, 'run')
    ds, lab = PV.RealProvider._prepare(p)
    ok('3_prepare', dataset_is_stage0=type(ds).__name__ == 'Stage0Dataset', proto_loaded=lab.__name__ == 'CausalLabels', no_access_record=os.listdir(root + '/run') == [],
       provider_not_constructed=PV.Boundary.real_constructed == 0, module=sys.modules['window_candidates_stage0_v2'].__file__)
    # ---------------------------------------------------------------- 4. fabricated scenes through the real branch
    rng = np.random.default_rng(1)
    gt = {}

    class FakeDataset:
        def preprocess(self, scene):
            return scene

        def process(self, scene):
            s = scene['metadata']['sdc_id']
            m = np.asarray(scene['tracks'][s]['state']['valid'])[21:81]
            return [{'center_objects_id': s, 'scenario_id': scene['id'], 'center_gt_trajs': gt[scene['id']], 'center_gt_trajs_mask': m}]

    def fake(name, tamper):
        d = os.path.join(OUT, name)
        os.makedirs(d + '/root/run')
        rows, loc, st0 = [], {}, {}
        for i, w in enumerate(('f0', 'f1', 'f2', 'f3')):
            valid = np.ones(91, bool)
            if w == 'f2':
                valid[30] = False                                      # not eligible
            gt[w] = rng.normal(size=(60, 4))
            b = pickle.dumps({'id': w, 'metadata': {'sdc_id': '7'}, 'tracks': {'7': {'state': {'valid': valid}}}})
            q = os.path.join(d, w + '.pkl')
            U.put(q, b)
            loc[w] = {'path': q, 'sha256': U.sha_file(q) if not (tamper and w == 'f1') else '0' * 64, 'scenario_id': w, 'sdc_id': '7'}
            rows.append({'scenario_id': w, 'superset_index': i, 'sdc_id': '7', 'native_failure': False})
            st0[w] = {'sdc_id': '7'}
        U.put_json(d + '/REG.json', {'locators': loc, 'annotations': {'path': d + '/none', 'sha256': '0' * 64, 'proto_dir': d, 'track_id_counts': {w: {'7': 1} for w in loc}}})
        r = release(d, d + '/root', 'fake', [d + '/REG.json', U.sha_file(d + '/REG.json')])
        mapping = {'prenative': rows, 'stage0': st0}
        cache = type('C', (), {'pos': {'f0': 0, 'f1': 1, 'f2': 2}})()   # f3 is not cached
        c2 = dict(cfg, access_log=d + '/LOG.jsonl')
        stages = []
        go = lambda: G.open_once('real', c2, d + '/root', mapping, cache, r, {'event': 'reserved_before_open', 'preflight': True}, stages.append)  # noqa: E731
        return d, go, stages
    keep = PV.RealProvider._prepare
    PV.RealProvider._prepare = lambda self: (FakeDataset(), None)
    try:
        d, go, stages = fake('fake_ok', False)
        v, t, b = go()
        logged = [json.loads(x)['event'] for x in open(d + '/LOG.jsonl', encoding='utf-8')]
        ok('4_real_branch_on_fabricated_scenes', validity=v == {'f0': True, 'f1': True, 'f2': False, 'f3': True}, truth=sorted(t) == ['f0', 'f1'] and all(np.array_equal(t[w], gt[w][:30, :2]) for w in t),
           stages=stages == ['start_line_written', 'labels_opening', 'labels_closed'], start_line=logged == ['reserved_before_open'],
           one_access_record=os.listdir(d + '/root/run') == ['ACCESS_%d.jsonl' % G.SCAN_TAG], lookups=PV.Boundary.real_lookups == 4)
        d, go, stages = fake('fake_tampered_must_stop', True)
        try:
            go(); e1 = ''
        except Exception as e:  # noqa: BLE001
            e1 = str(e)
        try:
            go(); e2 = ''
        except U.Refused as e:
            e2 = str(e)
        ok('4_tampered_scene_stops', stopped='digest' in e1, second_opening_refused='already consumed' in e2, never_closed=stages == ['start_line_written', 'labels_opening'], detail=e1)
    finally:
        PV.RealProvider._prepare = keep
    # ---------------------------------------------------------------- 5. scoring with the loaded modules present
    PV.Boundary.synthetic_scans.clear()
    with open(CFG_STANDIN, encoding='utf-8') as f:
        sc = json.load(f)
    sc.update(access_log=os.path.join(OUT, 'LOG_STANDIN.jsonl'), test={'fail_at': 'descriptive_select'})
    q = os.path.join(OUT, 'config_standin_main_only.json')
    U.put_json(q, sc)
    r5 = os.path.join(OUT, 'root_standin')
    rc = LB.main(['--config', q, '--config-sha', U.sha_file(q), '--mode', 'standin', '--root', r5])
    same = os.path.exists(r5 + '/RESULTS_MAIN.json') and strip(json.load(open(r5 + '/RESULTS_MAIN.json'))) == strip(json.load(open(FULL_MAIN)))
    ok('5_scoring_with_native_modules_loaded', stopped_where_told=rc == 4, main_results_equal_rehearsal=bool(same))
    ok('6_no_label_file_opened', refused_opens_zero=GUARD['refused'] == 0)
    good = all(v for c in res.values() for v in c.values() if isinstance(v, bool))
    U.put_json(os.path.join(OUT, 'PREFLIGHT.json'), {'pass': good, 'checks': res, 'finished': U.now(), 'registered_release': REGISTERED, 'config_real_sha256': U.sha_file(CFG_REAL)})
    print('PREFLIGHT', 'PASS' if good else 'FAIL', flush=True)
    return 0 if good else 1


if __name__ == '__main__':
    sys.exit(main())
