"""Supplement 03 item 2: rehearse the real provider's path on WOMD *training* shards (241 only).

Production code is not changed for the rehearsal: the unchanged `release.verify_release`, `provider.check_source_metadata`,
`provider.select_provider` / `RealProvider` and its `scan` / `annotations` run with a rehearsal configuration, a
rehearsal release and a rehearsal root that is separate from every formal run root. Every source path is on the
training side (`/mnt/evo/thsxw/womd_train/converted_v2/<shard>/`, same converter format as the evaluation shards,
including `raw_identity.jsonl` with Track.id counts). WOMD training shards carry no CausalLabels file, so the
annotation step reads a synthetic TFRecord written here with the real generated proto on training scenario IDs; it
exercises framing, parsing, the labeler union, malformed strings and the trusted join, not any real annotation.

Evidence holds counts, booleans and shapes only. No evaluation path is listed, opened or configured.
"""
import contextlib
import datetime
import hashlib
import io
import json
import math
import os
import struct
import sys

import numpy as np

TRAIN = '/mnt/evo/thsxw/womd_train/converted_v2'
SHARDS = ('00008', '00020')
STAGE0_CODE = '/home/thsxw/cl131/cl196_womd_stage0'
UNITRAJ = '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch'
PROTO = '/home/thsxw/cl131/cl196_womd_stage0/compiled_proto'
SEED = 20261006


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha_file(p):
    with open(p, 'rb') as f:
        return sha_bytes(f.read())


def hx(label):
    return sha_bytes(('cl436-rehearsal|' + label).encode('utf-8'))


def put(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'xb') as f:
        f.write(data)
    return sha_bytes(data)


def pick_scenes(n_per_shard, n_invalid_per_shard=3):
    """The first n usable scenes of each shard, plus up to n_invalid scenes whose SDC has an invalid frame in 21-50
    (training futures may be read), so that the ineligible branch is exercised as well."""
    import pickle
    rows, spare = [], []
    for sh in SHARDS:
        p = os.path.join(TRAIN, sh, 'raw_identity.jsonl')
        if not p.startswith('/mnt/evo/thsxw/womd_train/'):
            raise RuntimeError('rehearsal must stay on the training side')
        k = kb = 0
        with open(p, encoding='utf-8') as f:
            for line in f:
                r = json.loads(line)
                cf = r.get('converted_file')
                if not cf or not os.path.isfile(cf) or not cf.startswith('/mnt/evo/thsxw/womd_train/') or \
                        int(r.get('sdc_type', 0)) != 1 or not r.get('sdc_current_valid'):
                    continue
                if k < n_per_shard:
                    rows.append(r)
                    k += 1
                    continue
                if kb >= n_invalid_per_shard:
                    break
                if len(spare) < 2:
                    spare.append(r)
                    continue
                with open(cf, 'rb') as g:
                    sc = pickle.load(g)
                v = np.asarray(sc['tracks'][str(r['sdc_id'])]['state']['valid']).reshape(-1)[21:51]
                if not v.all():
                    rows.append(r)
                    kb += 1
    return rows, spare


def tfrecord(payloads):
    out = b''
    for p in payloads:
        out += struct.pack('<Q', len(p)) + b'\0' * 4 + p + b'\0' * 4      # CRCs are not read by the provider parser
    return out


def build_release(root, name, cfg, run_root, locators, annotations):
    """A release in the production format (release.py header) for the rehearsal root only."""
    from womdr import release as REL
    rdir = os.path.join(root, 'release', name)
    when = (datetime.datetime.now().astimezone() - datetime.timedelta(hours=1)).isoformat(timespec='seconds')
    seeds = list(REL.SEEDS)
    sets = [{'seed': str(s), 'method': m, 'a': a, 'index_sha256': hx('i%d%s%d' % (s, m, a)),
             'header_sha256': hx('h%d%s%d' % (s, m, a))} for s in seeds for m, a in REL.CL308_PARTITIONS]
    evidence = {
        'cl308_root_seal': ('CL308_ROOT_30.json', json.dumps({'sets': sets, 'seed_seals': cfg['noise']['seal_sha256']})),
        'checkpoints': ('CHECKPOINTS.json', json.dumps({str(s): REL.REGISTERED_CHECKPOINTS[s] for s in seeds})),
        'scientific_freeze': ('FREEZE.txt', 'push %s\n' % REL.SCIENTIFIC_FREEZE_COMMIT)}
    ident = {'checkpoints': {'final_checkpoint_sha256': {str(s): REL.REGISTERED_CHECKPOINTS[s] for s in seeds}},
             'scientific_freeze': {'push_commit': REL.SCIENTIFIC_FREEZE_COMMIT},
             'governing_specifications': {'reader_spec_sha256': REL.READER_SPEC_SHA256, 'addendum_sha256': cfg['addendum'][1],
                                          'projection_sign': REL.PB.release_identity()},
             'final_code_freeze': {'files': {}, 'inputs': {}, 'versions': {}, 'manifest_sha256': hx('manifest')},
             'release_for_this_read': {'run_root': run_root}, 'fresh_run_state': {'run_root': run_root}}
    items = {}
    seal_files = cfg.get('_seal_files') or []
    for nm in REL.REQUIRED_RELEASE_ITEMS:
        fn, text = evidence.get(nm, ('%s_EVIDENCE.txt' % nm.upper(), 'rehearsal evidence for %s\n' % nm))
        p = os.path.join(rdir, 'evidence', fn)
        ent = [{'path': p, 'sha256': put(p, text.encode('utf-8'))}]
        if nm == 'cl308_root_seal':                     # the configured seed seals are bound by this item
            ent += [{'path': sp, 'sha256': sh} for sp, sh in seal_files]
        if nm == 'governing_specifications':
            pkg = os.path.dirname(os.path.dirname(os.path.abspath(REL.__file__)))
            for rel_, _ in REL.PB.evidence_files():
                with open(os.path.join(pkg, rel_), 'rb') as f:
                    copy_ = os.path.join(rdir, 'evidence', os.path.basename(rel_))
                    ent.append({'path': copy_, 'sha256': put(copy_, f.read())})
        if nm in ('standin_pass', 'independent_recomputation', 'scorer_equivalence'):
            ident[nm] = {'result': 'pass', 'checks_failed': 0, 'checks_total': 1, 'evidence_sha256': ent[0]['sha256']}
        env = {'item': nm, 'status': 'pass', 'date': when, 'evidence_sha256': sorted(e['sha256'] for e in ent),
               'identities': ident.get(nm, {})}
        if nm in REL.PER_SEED_ITEMS:
            env['seeds'] = seeds
        cp = os.path.join(rdir, 'credentials', 'CREDENTIAL_%s.json' % nm)
        ent.append({'path': cp, 'sha256': put(cp, json.dumps(env, sort_keys=True).encode('utf-8'))})
        items[nm] = ent
    rp = os.path.join(rdir, 'RULING.md')
    rul = {'path': rp, 'sha256': put(rp, b'Rehearsal ruling (training shards only).\n')}
    commit = hashlib.sha1(b'rehearsal push').hexdigest()
    tp = os.path.join(rdir, 'TIMESTAMP.txt')
    ts = {'path': tp, 'sha256': put(tp, ('push %s\nruling %s\n' % (commit, rul['sha256'])).encode('utf-8'))}
    rel = {'run_root': run_root, 'seed_order': seeds, 'label_free_roots': [rdir, os.path.join(root, 'inputs')],
           'items': items,
           'user_release_ruling': rul, 'timestamp_record': ts, 'push_commit': commit, 'locators': locators,
           'annotations': annotations}
    p = os.path.join(rdir, 'RELEASE.json')
    return p, put(p, json.dumps(rel, sort_keys=True).encode('utf-8'))


def centred_future(scene, sdc):
    """Independent reference for the native target: frames 21-50 of the SDC in the frame-20 ego frame."""
    st = scene['tracks'][sdc]['state']
    pos = np.asarray(st['position'], dtype=np.float64)[:, :2]
    hd = float(np.asarray(st['heading']).reshape(-1)[20])
    c, s = math.cos(hd), math.sin(hd)
    rel = pos[21:51] - pos[20]
    return np.stack([rel[:, 0] * c + rel[:, 1] * s, -rel[:, 0] * s + rel[:, 1] * c], axis=1)


def rehearse(root, code, n_per_shard=30):
    import pickle
    from womdr import provider as PV
    from womdr import release as REL
    from womdr.common import Stop
    root = os.path.realpath(root)
    os.makedirs(root)
    chk, ev = {}, {'data': {'source': TRAIN, 'shards': list(SHARDS)}}
    picked, spare = pick_scenes(n_per_shard)
    natural_invalid = 0
    for r in picked:
        with open(r['converted_file'], 'rb') as g:
            natural_invalid += not np.asarray(pickle.load(g)['tracks'][str(r['sdc_id'])]['state']['valid']).reshape(-1)[
                21:51].all()
    derived = 0
    if not natural_invalid:
        # no training scene in these shards has an invalid SDC frame in 21-50: derive copies of two further training
        # scenes with one SDC validity bit cleared (frames 25 and 50), stored in the rehearsal root
        for r, fr in zip(spare, (25, 50)):
            with open(r['converted_file'], 'rb') as g:
                sc = pickle.load(g)
            sc['tracks'][str(r['sdc_id'])]['state']['valid'] = np.array(sc['tracks'][str(r['sdc_id'])]['state']['valid'],
                                                                         copy=True)
            sc['tracks'][str(r['sdc_id'])]['state']['valid'][fr] = False
            dp = os.path.join(root, 'derived', 'sd_derived_%s.pkl' % r['scenario_id'])
            put(dp, pickle.dumps(sc, protocol=pickle.HIGHEST_PROTOCOL))
            picked.append(dict(r, converted_file=dp))
            derived += 1
    ev['data'].update(scenes=len(picked), natural_invalid_future=int(natural_invalid), derived_invalid_copies=derived)
    sys.path.insert(0, PROTO)
    from causal_labels_pb2 import CausalLabels
    prenative, stage0_by, locators, counts = [], {}, {}, {}
    for i, r in enumerate(picked):
        sid, sdc = r['scenario_id'], str(r['sdc_id'])
        prenative.append({'scenario_id': sid, 'superset_index': i, 'sdc_id': sdc, 'cached': i % 7 != 3,
                          'native_failure': i % 7 == 3})        # ineligible rows stay cached: bits must stop native
        stage0_by[sid] = {'sdc_id': sdc}
        locators[sid] = {'path': r['converted_file'], 'sha256': sha_file(r['converted_file']), 'scenario_id': sid,
                         'sdc_id': sdc}
        counts[sid] = {str(k): int(v) for k, v in r['track_id_counts'].items()}
    # synthetic CausalLabels records on training scenario IDs (real generated proto)
    expect, payloads = {}, []
    for i, r in enumerate(picked):
        if i % 3:
            continue
        sid = r['scenario_id']
        ids = sorted(k for k, v in counts[sid].items() if v == 1 and k != str(r['sdc_id']))[:2]
        rec = CausalLabels()
        rec.scenario_id = sid
        a = rec.labeler_results.add()
        a.causal_agent_ids.extend(ids + ['999999999', 'x-1'])
        b = rec.labeler_results.add()
        b.causal_agent_ids.extend(ids[:1] + ['x-1', ' 0%s ' % ids[0] if ids else '7'])
        payloads.append(rec.SerializeToString())
        parse = {str(int(x.strip())) for x in ids + ['999999999'] + ([ids[0]] if ids else ['7'])}
        sel = {x for x in parse if counts[sid].get(x, 0) == 1}
        expect[sid] = {'selected': sel, 'unresolved': len(parse) - len(sel) + 1}
    other = CausalLabels()
    other.scenario_id = 'not-in-the-rehearsal-roster'
    other.labeler_results.add().causal_agent_ids.extend(['1'])
    payloads.append(other.SerializeToString())
    lab_path = os.path.join(root, 'labels', 'synthetic_causal_labels.tfrecord')
    lab_sha = put(lab_path, tfrecord(payloads))
    annotations = {'path': lab_path, 'sha256': lab_sha, 'proto_dir': PROTO, 'track_id_counts': counts}
    addendum = os.path.join(code, 'governing', 'WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md')
    seal_files = []
    for s in REL.SEEDS:
        sp = os.path.join(root, 'inputs', 'SEED_SEAL_%d.json' % s)
        seal_files.append((sp, put(sp, json.dumps({'seed': str(s), 'rehearsal': True}).encode('utf-8'))))
    cfg = {'real': {'stage0_code': STAGE0_CODE, 'unitraj_root': UNITRAJ}, 'addendum': [addendum, sha_file(addendum)],
           'noise': {'seal_sha256': {str(s): h for s, (_, h) in zip(REL.SEEDS, seal_files)}}, 'protected_roots': [],
           '_seal_files': seal_files}

    def attempt_root(name):
        d = os.path.join(root, 'runs', name)
        os.makedirs(os.path.join(d, 'run'))
        return os.path.realpath(d)

    def access_exists(d):
        return os.path.exists(os.path.join(d, 'run', 'ACCESS_%d.jsonl' % SEED))

    # ---------------------------------------------------------------- A: the full positive path
    d = attempt_root('positive')
    rp, rs = build_release(root, 'positive', cfg, d, locators, annotations)
    verified = REL.verify_release(rp, rs, cfg, d, 'real')
    PV.check_source_metadata(verified, prenative, stage0_by)
    out_buf = io.StringIO()
    with contextlib.redirect_stdout(out_buf):
        prov = PV.select_provider('real', cfg, os.path.join(d, 'run'), verified)
        chk['A_no_access_record_before_scan'] = not access_exists(d)
        res, maxdiff, n_native, n_elig_uncached, n_inelig = {}, 0.0, 0, 0, 0
        for sid, valid, gt in prov.scan(SEED, prenative):
            row = next(x for x in prenative if x['scenario_id'] == sid)
            res[sid] = (bool(valid.all()), gt is not None)
            with open(locators[sid]['path'], 'rb') as f:
                scene = pickle.load(f)
            v = np.asarray(scene['tracks'][row['sdc_id']]['state']['valid']).reshape(-1)[21:51].astype(bool)
            chk.setdefault('A_validity_bits_equal_source', True)
            chk['A_validity_bits_equal_source'] &= bool(np.array_equal(v, valid)) and valid.shape == (30,)
            if gt is not None:
                n_native += 1
                ref = centred_future(scene, row['sdc_id'])
                maxdiff = max(maxdiff, float(np.max(np.abs(gt - ref))))
                chk.setdefault('A_native_target_30x2_finite_copy', True)
                chk['A_native_target_30x2_finite_copy'] &= gt.shape == (30, 2) and gt.dtype == np.float64 and \
                    bool(np.isfinite(gt).all()) and gt.base is None
            elif valid.all():
                n_elig_uncached += 1
            else:
                n_inelig += 1
        final = [r['scenario_id'] for r in prenative if r['cached'] and res[r['scenario_id']][0]]
        ann = prov.annotations(final)
    acc = [json.loads(x) for x in open(os.path.join(d, 'run', 'ACCESS_%d.jsonl' % SEED), encoding='utf-8')]
    chk['A_one_access_record_after_scan'] = len(acc) == 1 and acc[0]['attempt'] == 1
    chk['A_every_scene_scanned_once'] = sorted(res) == sorted(locators)
    chk['A_native_path_only_cached_all_valid'] = all(
        res[r['scenario_id']][1] == (r['cached'] and res[r['scenario_id']][0]) for r in prenative)
    chk['A_native_target_matches_independent_frame20_transform'] = n_native > 0 and maxdiff <= 0.05   # float32 path
    chk['A_native_and_wrapper_printed_nothing'] = out_buf.getvalue() == ''
    want = {k: v for k, v in expect.items() if k in set(final)}
    chk['A_annotations_union_malformed_join_final_only'] = set(ann) == set(want) and all(
        ann[k]['selected'] == want[k]['selected'] and ann[k]['unresolved'] == want[k]['unresolved'] for k in want)
    snap = PV.Boundary.snapshot()
    chk['A_ineligible_branch_exercised'] = n_inelig > 0
    ev['A'] = {'scenes': len(res), 'native_path': n_native, 'eligible_uncached': n_elig_uncached,
               'ineligible': n_inelig, 'final': len(final), 'annotated_final': len(ann),
               'max_abs_diff_native_vs_reference_m': maxdiff, 'boundary': snap}
    try:
        list(prov.scan(SEED, prenative))
        chk['A_second_scan_refused'] = False
    except Stop as e:
        chk['A_second_scan_refused'] = e.category == 'second_scan'

    # ---------------------------------------------------------------- B: refusals before the access record
    def refused_before_access(name, fn, cat):
        d_ = attempt_root(name)
        try:
            fn(d_)
            chk['B_%s_refused_before_access' % name] = False
        except Stop as e:
            chk['B_%s_refused_before_access' % name] = e.category == cat and not access_exists(d_)
            ev.setdefault('B', {})[name] = e.category

    def provider_with(cfg_, ann_, loc_=locators, census=stage0_by, name='x'):
        def go(d_):
            p_, s_ = build_release(root, name, cfg_, d_, loc_, ann_)
            v_ = REL.verify_release(p_, s_, cfg_, d_, 'real')
            PV.check_source_metadata(v_, prenative, census)
            pr = PV.select_provider('real', cfg_, os.path.join(d_, 'run'), v_)
            next(iter(pr.scan(SEED, prenative)))
        return go
    bad_ur = dict(cfg, real={'stage0_code': STAGE0_CODE, 'unitraj_root': os.path.join(root, 'no_unitraj')})
    refused_before_access('unitraj_root_absent', provider_with(bad_ur, annotations, name='b1'), 'provider_setup')
    refused_before_access('proto_dir_absent', provider_with(cfg, dict(annotations, proto_dir=os.path.join(root, 'no_proto')),
                                                            name='b2'), 'provider_setup')
    refused_before_access('annotation_file_absent', provider_with(
        cfg, dict(annotations, path=os.path.join(root, 'labels', 'missing.tfrecord')), name='b3'), 'provider_setup')
    s0 = prenative[0]['scenario_id']
    refused_before_access('join_map_empty_entry', provider_with(
        cfg, dict(annotations, track_id_counts=dict(counts, **{s0: {}})), name='b4'), 'source_metadata')
    refused_before_access('join_map_string_count', provider_with(cfg, dict(annotations, track_id_counts=dict(
        counts, **{s0: {k: str(v) for k, v in counts[s0].items()}})), name='b5'), 'source_metadata')
    refused_before_access('join_map_missing_scene', provider_with(cfg, dict(annotations, track_id_counts={
        k: v for k, v in counts.items() if k != s0}), name='b6'), 'source_metadata')
    refused_before_access('join_map_empty', provider_with(cfg, dict(annotations, track_id_counts={}), name='b7'),
                          'source_metadata')
    refused_before_access('census_sdc_differs', provider_with(cfg, annotations, census=dict(
        stage0_by, **{s0: {'sdc_id': 'not-the-sdc'}}), name='b8'), 'source_metadata')

    # ---------------------------------------------------------------- C: after the access record (single read rules)
    d = attempt_root('digest_mismatch')
    loc_bad = dict(locators, **{prenative[2]['scenario_id']: dict(locators[prenative[2]['scenario_id']], sha256='0' * 64)})
    rp, rs = build_release(root, 'c1', cfg, d, loc_bad, annotations)
    v = REL.verify_release(rp, rs, cfg, d, 'real')
    pr = PV.select_provider('real', cfg, os.path.join(d, 'run'), v)
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            list(pr.scan(SEED, prenative))
        chk['C_digest_mismatch_stops_after_consumed_access'] = False
    except Stop as e:
        chk['C_digest_mismatch_stops_after_consumed_access'] = e.category == 'source_authentication' and access_exists(d)
    try:
        pr.annotations([])
        chk['C_annotations_refused_after_failed_scan'] = False
    except Stop as e:
        chk['C_annotations_refused_after_failed_scan'] = e.category == 'annotation_order'
    pr2 = PV.select_provider('real', cfg, os.path.join(d, 'run'), v)
    try:
        next(iter(pr2.scan(SEED, prenative)))
        chk['C_new_provider_same_root_refused'] = False
    except Stop as e:
        chk['C_new_provider_same_root_refused'] = e.category == 'attempt_consumed'
    d = attempt_root('annotation_first')
    rp, rs = build_release(root, 'c3', cfg, d, locators, annotations)
    v = REL.verify_release(rp, rs, cfg, d, 'real')
    pr3 = PV.select_provider('real', cfg, os.path.join(d, 'run'), v)
    try:
        pr3.annotations([])
        chk['C_annotations_before_scan_refused_without_access'] = False
    except Stop as e:
        chk['C_annotations_before_scan_refused_without_access'] = e.category == 'annotation_order' and \
            not access_exists(d)
    ev['checks'] = chk
    with open(os.path.join(root, 'REHEARSAL_EVIDENCE.json'), 'x', encoding='utf-8') as f:
        json.dump(ev, f, indent=1, default=str)
    return chk, ev


if __name__ == '__main__':
    c, e = rehearse(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 30)
    print(json.dumps({'checks': c, 'A': e.get('A'), 'data': e.get('data')}, default=str))
