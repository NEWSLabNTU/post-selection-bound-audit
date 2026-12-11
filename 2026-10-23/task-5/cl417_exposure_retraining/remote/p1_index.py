"""CL417 P1 + P2 (list part), run on 243 with CPU only.  Reads no H5 content, no truth, no labels, no results.

Chain, every link bound by SHA:
  formal root table T8_ROOTS_V3.json (243a50ae..., bound by the seed-1 formal application)
    -> h5_trainorder/<root>/file_list.pkl (record keys; SHA = T8 file_list_sha256)
    -> data/h5/<root>/provenance.jsonl (group_name -> scenario_id; SHA = T8 provenance_sha256; repack keeps group names)
    -> acceptance record of the source artifact (T8 v2.basis, SHA bound) -> its driver config (config_sha256)
    -> that config's per-batch scene_manifest {path, sha256} (scenario_id -> recording_id)
    -> train_pool_v2_recordings.csv (recording_id -> vehicle_day; SHA ce7d2a1f...)
Then the two arms: keep every sample whose vehicle_day is not in the arm's deletion set (DELETION_SETS.json), write the
filtered file_list.pkl per root (same keys in the same order, values byte-for-byte the formal ones), a symlink 0.h5 -> the formal
0.h5, and the filtered frozen H manifest (rows of the formal one, same order).  Writes only under the reserved CL417 roots.

usage: python p1_index.py WORKDIR   (WORKDIR holds T8_ROOTS_V3.json, train_pool_v2_recordings.csv, DELETION_SETS.json)
"""
import collections
import csv
import fractions
import gzip
import hashlib
import io
import json
import os
import pickle
import sys
import time

P = '/mnt/disk1/thsxw/unitraj_av2_v1'
BASE = '/mnt/disk1/thsxw/cl417_exposure'
WANT = {'T8_ROOTS_V3.json': '243a50ae0dab46e89e02ba4467e9c69f021c4a09578e5c36753a2ba55f9ebd25',
        'train_pool_v2_recordings.csv': 'ce7d2a1fb5bc6c0a4f7a74d00ef5b7517b9f21d29268b4a678edc533c30f387b',
        'DELETION_SETS.json': '36d927e286097baae1e4b4963b964078d45a04af35336dc0c1652820cf696d83'}
FORMAL_MANIFEST = P + '/code/task_CL107_formal_v3/frozen/frozen_h_manifest.jsonl'
FORMAL_MANIFEST_SHA = 'b7f960c464738ae31cb6e056e40384ed58268460a2c4a4ba26c4a1897e41ba51'
ARMS = {'M_X': BASE + '/mx', 'M_Y': BASE + '/my'}
BATCH = 128
EPOCHS = 100


def sha_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def stop(msg):
    print('STOP:', msg, flush=True)
    sys.exit(3)


def find_configs(want):
    """Driver configs by SHA: candidates are *.json under runtime/ and code/ (depth <= 4) whose name contains 'config'."""
    found = {}
    for top in (P + '/runtime', P + '/code'):
        for dirpath, dirnames, filenames in os.walk(top):
            depth = dirpath[len(top):].count('/')
            low = dirpath.lower()
            if depth >= 4 or 'confirm' in low or 'sealed' in low:
                dirnames[:] = []
            for n in filenames:
                if n.endswith('.json') and 'config' in n.lower():
                    p = os.path.join(dirpath, n)
                    try:
                        if os.path.getsize(p) > 64 << 20:
                            continue
                        s = sha_file(p)
                    except OSError:
                        continue
                    if s in want:
                        found.setdefault(s, []).append(p)
    return found


def batch_entries(node, batch_id, out):
    if isinstance(node, dict):
        if node.get('batch_id') == batch_id and isinstance(node.get('scene_manifest'), dict):
            out.append(node['scene_manifest'])
        for v in node.values():
            batch_entries(v, batch_id, out)
    elif isinstance(node, list):
        for v in node:
            batch_entries(v, batch_id, out)


def main():
    work = sys.argv[1]
    t0 = time.time()
    for n, w in WANT.items():
        got = sha_file(os.path.join(work, n))
        if got != w:
            stop('%s SHA %s != %s' % (n, got, w))
    t8 = json.load(open(os.path.join(work, 'T8_ROOTS_V3.json'), encoding='utf-8'))
    roots = t8['roots']
    if t8.get('status') != 'FINAL_V3' or len(roots) != 20 or sum(r['h_count'] for r in roots) != 705832:
        stop('T8 table shape')
    pool = {r['recording_id']: r for r in csv.DictReader(open(os.path.join(work, 'train_pool_v2_recordings.csv'), encoding='utf-8'))}
    dels = json.load(open(os.path.join(work, 'DELETION_SETS.json'), encoding='utf-8'))
    if not dels.get('all_equal'):
        stop('deletion sets do not match the registry')

    # acceptance / receipt records (three formats: ACCEPTANCE_*, BATCH_RECEIPT, D_PARENT_RECEIPT) and their driver configs
    def collect(node, key, out):
        if isinstance(node, dict):
            for k, v in node.items():
                if k == key and isinstance(v, str):
                    out.add(v)
                collect(v, key, out)
        elif isinstance(node, list):
            for v in node:
                collect(v, key, out)
    acc = {}
    for r in roots:
        b = r['v2']['basis']
        if sha_file(b['path']) != b['sha256']:
            stop('%s acceptance basis SHA differs' % r['root_id'])
        a = json.load(open(b['path'], encoding='utf-8'))
        want_batch = r['root_id'].split('-autobot')[0]
        cs, ps = set(), set()
        collect(a, 'config_sha256', cs)
        collect(a, 'provenance_sha256', ps)
        if len(cs) != 1 or a.get('batch_id') != want_batch or (ps and ps != {r['provenance_sha256']}):
            stop('%s basis record: config_sha256 %s, batch_id %r, provenance %s' % (r['root_id'], sorted(cs), a.get('batch_id'), sorted(ps)))
        a = {'config_sha256': cs.pop(), 'batch_id': want_batch, 'basis_file': os.path.basename(b['path']), 'provenance_in_record': bool(ps)}
        acc[r['root_id']] = a
    cfg_shas = {a['config_sha256'] for a in acc.values()}
    cfgs = find_configs(cfg_shas)
    print('driver configs: %d distinct SHAs, found %d' % (len(cfg_shas), len(cfgs)), flush=True)
    for s in sorted(cfg_shas):
        print('  config', s, cfgs.get(s), flush=True)
        if s not in cfgs:
            stop('driver config %s not found' % s)

    sample_rows = []  # (root_id, key, scenario_id, recording_id, vehicle_day)
    per_root = []
    problems = collections.Counter()
    for r in roots:
        rid = r['root_id']
        a = acc[rid]
        fl = os.path.join(P, 'data/h5_trainorder', rid, 'file_list.pkl')
        if sha_file(fl) != r['file_list_sha256']:
            stop('%s formal file_list SHA differs' % rid)
        raw = open(fl, 'rb').read()
        flist = pickle.loads(raw)
        keys = list(flist.keys())
        if len(keys) != r['h_count'] or len(set(keys)) != len(keys):
            stop('%s file_list count %d / unique %d vs h_count %d' % (rid, len(keys), len(set(keys)), r['h_count']))
        prov_path = os.path.join(P, 'data/h5', rid, 'provenance.jsonl')
        if sha_file(prov_path) != r['provenance_sha256']:
            stop('%s provenance SHA differs' % rid)
        g2s = {}
        n_prov = 0
        dup = 0
        fields = None
        with open(prov_path, encoding='utf-8') as f:
            for line in f:
                row = json.loads(line)
                if fields is None:
                    fields = sorted(row)
                n_prov += 1
                g = row['group_name']
                if g in g2s:
                    dup += 1
                g2s[g] = str(row['scenario_id'])
        keyset = set(keys)
        missing = [k for k in keys if k not in g2s]       # sample with no provenance row
        orphan = [g for g in g2s if g not in keyset]       # provenance row with no training sample
        # scene manifest bound by the driver config named in the acceptance record
        cfg = json.load(open(cfgs[a['config_sha256']][0], encoding='utf-8'))
        ents = []
        batch_entries(cfg, a['batch_id'], ents)
        ents = [e for i, e in enumerate(ents) if e not in ents[:i]]
        how = 'batch_id entry'
        if not ents:  # fallback: any scene_manifest binding whose path names this batch directory
            allm = []
            def any_manifest(node):
                if isinstance(node, dict):
                    for k, v in node.items():
                        if k == 'scene_manifest' and isinstance(v, dict) and '/%s/' % a['batch_id'] in str(v.get('path', '')) and v.get('sha256'):
                            allm.append(v)
                        any_manifest(v)
                elif isinstance(node, list):
                    for v in node:
                        any_manifest(v)
            any_manifest(cfg)
            ents = [e for i, e in enumerate(allm) if e not in allm[:i]]
            how = 'path names the batch'
        if len(ents) != 1:
            stop('%s: config %s has %d scene_manifest entries for %s' % (rid, a['config_sha256'][:8], len(ents), a['batch_id']))
        man = ents[0]
        if sha_file(man['path']) != man['sha256']:
            stop('%s scene manifest SHA differs' % rid)
        m = json.load(open(man['path'], encoding='utf-8'))
        s2rec = {}
        mdup = 0
        for row in m['scenes']:
            sid = str(row['scenario_id'])
            if sid in s2rec and s2rec[sid] != row['recording_id']:
                mdup += 1
            s2rec[sid] = row['recording_id']
        unknown_scen = 0
        not_in_pool = 0
        recs = collections.Counter()
        for k in keys:
            sid = g2s.get(k)
            rec = s2rec.get(sid) if sid is not None else None
            if sid is not None and rec is None:
                unknown_scen += 1
            vd = pool[rec]['vehicle_day'] if rec in pool else None
            if rec is not None and vd is None:
                not_in_pool += 1
            recs[rec] += 1
            sample_rows.append((rid, k, sid, rec, vd))
        row = {'root_id': rid, 'batch_id': a['batch_id'], 'h_count': r['h_count'], 'provenance_rows': n_prov, 'provenance_fields': fields,
               'provenance_dup_group': dup, 'samples_without_provenance': len(missing), 'provenance_orphans': len(orphan),
               'basis_file': a['basis_file'], 'provenance_sha_in_basis': a['provenance_in_record'], 'manifest_binding': how,
               'config_sha256': a['config_sha256'], 'config_path': cfgs[a['config_sha256']][0], 'scene_manifest': man,
               'manifest_scenes': len(m['scenes']), 'manifest_conflicting_dup_scenario': mdup, 'scenario_not_in_manifest': unknown_scen,
               'recording_not_in_train_pool': not_in_pool, 'recordings': len(recs), 'pickle_protocol': raw[1] if raw[:1] == b'\x80' else None}
        for k in ('provenance_dup_group', 'samples_without_provenance', 'provenance_orphans', 'manifest_conflicting_dup_scenario',
                  'scenario_not_in_manifest', 'recording_not_in_train_pool'):
            problems[k] += row[k]
        per_root.append(row)
        print('ROOT', json.dumps(row, sort_keys=True), flush=True)

    total = len(sample_rows)
    mapped = sum(1 for x in sample_rows if x[4] is not None)
    ident = collections.Counter((x[0], x[1]) for x in sample_rows)
    rec_counts = collections.Counter(x[3] for x in sample_rows)
    vd_counts = collections.Counter(x[4] for x in sample_rows)
    rec_roots = collections.defaultdict(set)
    for x in sample_rows:
        rec_roots[x[3]].add(x[0])
    summary = {'samples': total, 'mapped_to_vehicle_day': mapped, 'unmapped': total - mapped,
               'duplicate_identities': sum(1 for v in ident.values() if v > 1), 'problems': dict(problems),
               'recordings_with_samples': len([k for k in rec_counts if k is not None]), 'pool_recordings': len(pool),
               'pool_recordings_without_samples': sorted(set(pool) - set(rec_counts)),
               'vehicle_days_with_samples': len([k for k in vd_counts if k is not None]),
               'recordings_split_across_roots': sum(1 for k, v in rec_roots.items() if k is not None and len(v) > 1)}
    print('SUMMARY', json.dumps(summary, sort_keys=True), flush=True)
    if total != 705832 or mapped != total or summary['duplicate_identities'] or any(problems.values()):
        stop('no unique mapping of all 705,832 samples (see SUMMARY)')

    # formal frozen manifest
    if sha_file(FORMAL_MANIFEST) != FORMAL_MANIFEST_SHA:
        stop('formal frozen H manifest SHA differs')
    fm_lines = open(FORMAL_MANIFEST, 'rb').read().splitlines(keepends=True)
    fm_rows = [json.loads(l) for l in fm_lines]
    if len(fm_rows) != 705832 or {(x['root_id'], x['record_key']) for x in fm_rows} != set(ident):
        stop('formal frozen manifest rows differ from the 705,832 samples')

    key_vd = {(x[0], x[1]): x[4] for x in sample_rows}
    root_by_id = {r['root_id']: r for r in roots}
    results = {}
    for arm, droot in ARMS.items():
        deleted = set(dels['arms'][arm]['deleted_vehicle_days'])
        kept_vd = sorted(v for v in vd_counts if v is not None and v not in deleted)
        lists = {}
        for r in roots:
            rid = r['root_id']
            fl = os.path.join(P, 'data/h5_trainorder', rid, 'file_list.pkl')
            raw = open(fl, 'rb').read()
            flist = pickle.loads(raw)
            keep = {k: v for k, v in flist.items() if key_vd[(rid, k)] not in deleted}
            proto = raw[1] if raw[:1] == b'\x80' else pickle.DEFAULT_PROTOCOL
            data = pickle.dumps(keep, protocol=proto)
            if pickle.loads(data).keys() != keep.keys():
                stop('round trip')
            d = os.path.join(droot, 'inputs/data/h5_trainorder', rid)
            os.makedirs(d)
            out = os.path.join(d, 'file_list.pkl')
            fd = os.open(out, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)
            os.write(fd, data)
            os.close(fd)
            os.chmod(out, 0o444)
            os.symlink(os.path.join(P, 'data/h5_trainorder', rid, '0.h5'), os.path.join(d, '0.h5'))
            lists[rid] = {'h_count': len(keep), 'file_list_sha256': hashlib.sha256(data).hexdigest(), 'formal_h_count': r['h_count'],
                          'removed': r['h_count'] - len(keep), 'pickle_protocol': proto}
        kept_ids = {(rid, k) for (rid, k), vd in key_vd.items() if vd not in deleted}
        mlines = [l for l, x in zip(fm_lines, fm_rows) if (x['root_id'], x['record_key']) in kept_ids]
        mdata = b''.join(mlines)
        os.makedirs(os.path.join(droot, 'inputs/frozen'))
        mp = os.path.join(droot, 'inputs/frozen/frozen_h_manifest.jsonl')
        fd = os.open(mp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)
        os.write(fd, mdata)
        os.close(fd)
        os.chmod(mp, 0o444)
        n = sum(v['h_count'] for v in lists.values())
        if n != len(mlines) or n != len(kept_ids):
            stop('%s count mismatch list %d manifest %d ids %d' % (arm, n, len(mlines), len(kept_ids)))
        steps_epoch = -(-n // BATCH)
        kept_recs = sorted({x[3] for x in sample_rows if x[4] not in deleted})
        del_recs = sorted({x[3] for x in sample_rows if x[4] in deleted})
        results[arm] = {'N': n, 'steps_per_epoch': steps_epoch, 'planned_optimizer_steps_100_epochs': steps_epoch * EPOCHS,
                        'removed_samples': total - n, 'kept_vehicle_days_with_samples': len(kept_vd),
                        'kept_recordings_with_samples': len(kept_recs), 'deleted_recordings_with_samples': len(del_recs),
                        'deleted_vehicle_days_with_samples': len({x[4] for x in sample_rows if x[4] in deleted}),
                        'frozen_manifest_sha256': hashlib.sha256(mdata).hexdigest(), 'roots': lists,
                        'empty_roots': [k for k, v in lists.items() if v['h_count'] == 0]}
        print('ARM', arm, json.dumps({k: v for k, v in results[arm].items() if k != 'roots'}, sort_keys=True), flush=True)

    def ratio(a, b):
        fa, fb = fractions.Fraction(a), fractions.Fraction(b)
        return abs(fa - fb) / ((fa + fb) / 2)
    NX, NY = results['M_X']['N'], results['M_Y']['N']
    SX, SY = results['M_X']['planned_optimizer_steps_100_epochs'], results['M_Y']['planned_optimizer_steps_100_epochs']
    r_n, r_s = ratio(NX, NY), ratio(SX, SY)
    t1 = {'N_X': NX, 'N_Y': NY, 'N_X_minus_N_Y': NX - NY, 'r_samples': str(r_n), 'r_samples_float': float(r_n),
          'steps_X': SX, 'steps_Y': SY, 'steps_X_minus_steps_Y': SX - SY, 'r_steps': str(r_s), 'r_steps_float': float(r_s),
          'r_samples_gt_0_10': r_n > fractions.Fraction(1, 10), 'r_steps_gt_0_10': r_s > fractions.Fraction(1, 10)}
    print('T1', json.dumps(t1, sort_keys=True), flush=True)

    # sealed index of all samples (compressed; stays on 243) and per-vehicle-day counts
    buf = io.BytesIO()
    with gzip.GzipFile(fileobj=buf, mode='wb', mtime=0) as g:
        for x in sample_rows:
            g.write(('\t'.join('' if v is None else str(v) for v in x) + '\n').encode())
    idx = os.path.join(BASE, 'p1/SAMPLE_PROVENANCE_INDEX.tsv.gz')
    fd = os.open(idx, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
    os.write(fd, buf.getvalue())
    os.close(fd)
    doc = {'schema': 'cl417-p1-v1', 'inputs': WANT, 'formal_manifest': [FORMAL_MANIFEST, FORMAL_MANIFEST_SHA], 'per_root': per_root,
           'summary': summary, 'arms': results, 't1': t1, 'index': [idx, hashlib.sha256(buf.getvalue()).hexdigest()],
           'samples_per_vehicle_day': dict(sorted((k, v) for k, v in vd_counts.items() if k is not None)),
           'samples_per_recording': dict(sorted((k, v) for k, v in rec_counts.items() if k is not None)),
           'elapsed_s': time.time() - t0}
    data = json.dumps(doc, indent=1, sort_keys=True).encode() + b'\n'
    out = os.path.join(BASE, 'p1/P1_P2_RESULT.json')
    fd = os.open(out, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
    os.write(fd, data)
    os.close(fd)
    print('RESULT', out, hashlib.sha256(data).hexdigest(), 'elapsed', round(time.time() - t0, 1), flush=True)


if __name__ == '__main__':
    main()
