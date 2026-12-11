"""CL968 supplement 07 local rehearsal fixture (STAND-IN data, never sent to a server).
usage: python3 -I -B build_fixture.py all BASE N STANDIN_DRIVER WRITER_COPY CMP_COPY
Creates under BASE (must not exist):
  src/            stand-in for 243 out_h0_a: scenarios/sd_nuplan_v1.1_<tok>.pkl (metadata.scenario_id, sdc_id 'ego'),
                  dataset_summary.pkl, dataset_mapping.pkl, plus .runtime/ and production_manifest.json (not pulled)
  cl133/          stand-in for /home/thsxw/cl133: code/run_cl133_b1.py (= the stand-in driver),
                  code/base_dataset_provenance_cl133.py (copy of the real writer file), code/cl133_compare.py (copy of
                  the real comparison module), code/other.py; sums file cl133_sums.txt for those files
  dev_ok/, dev_bad/  stand-in dev H5 dirs (0.h5, provenance.jsonl, build_receipt.json) holding the N scope scenes and 2
                  scenes outside the scope; dev_ok differs from the stand-in build by one class-2 record (two
                  distance-tied polylines swapped) and one class-1 record (ego slot, future index 59 still valid);
                  dev_bad adds one unclassified difference (obj_trajs of one ego record)
  inputs/         s07_rows.json, s07_rows_plus1.json (one extra row), manifest_s07.json, s07_pull_sums.txt,
                  plan_s07.json (paths under BASE/T, BASE/cl133), dev_ok.sha, dev_bad.sha
Tokens are synthetic hex strings; recording ids are 'rehearsal-rec-<k>'.
"""
import hashlib, importlib.util, json, os, pickle, shutil, sys
from pathlib import Path

cmd, base, n, drv, wcopy, ccopy = sys.argv[1:7]
base, n = Path(base), int(n)
if base.exists():
    raise SystemExit('BASE exists')
spec = importlib.util.spec_from_file_location('standin_driver', drv)
D = importlib.util.module_from_spec(spec)
spec.loader.exec_module(D)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


toks = [hashlib.sha256(b'cl968-s07-rehearsal-%d' % i).hexdigest()[:16] for i in range(n + 2)]
scope, outside = toks[:n], toks[n:]
src = base / 'src'
(src / 'scenarios').mkdir(parents=True)
(src / '.runtime').mkdir()
(src / 'production_manifest.json').write_text('{}')
mapping = {}
for t in scope:
    name = 'sd_nuplan_v1.1_%s.pkl' % t
    (src / 'scenarios' / name).write_bytes(pickle.dumps({'metadata': {'scenario_id': t, 'sdc_id': 'ego'}, 'tracks': {}}))
    mapping[name] = 'scenarios'
(src / 'dataset_summary.pkl').write_bytes(pickle.dumps({k: {'id': k} for k in mapping}))
(src / 'dataset_mapping.pkl').write_bytes(pickle.dumps(mapping))

c = base / 'cl133' / 'code'
c.mkdir(parents=True)
shutil.copyfile(drv, c / 'run_cl133_b1.py')
shutil.copyfile(wcopy, c / 'base_dataset_provenance_cl133.py')
shutil.copyfile(ccopy, c / 'cl133_compare.py')
(c / 'other.py').write_text('# untouched file\n')
(base / 'cl133' / 'cl133_sums.txt').write_text(''.join('%s  code/%s\n' % (sha(c / x), x) for x in
                                                       ('run_cl133_b1.py', 'base_dataset_provenance_cl133.py', 'cl133_compare.py')))

inp = base / 'inputs'
inp.mkdir()
rows = [{'start_token': t, 'recording_id': 'rehearsal-rec-%d' % (i // 3), 'actual_anchor_timestamp_us': 1000000 + i}
        for i, t in enumerate(scope)]
(inp / 's07_rows.json').write_text(json.dumps({'rows': rows}, indent=1))
extra = dict(rows[0], start_token=outside[0], actual_anchor_timestamp_us=999)
(inp / 's07_rows_plus1.json').write_text(json.dumps({'rows': rows + [extra]}, indent=1))
T = base / 'T'
man = {'batch_id': 'dev-v1', 'scenes': [
    {'recording_id': r['recording_id'], 'actual_anchor_timestamp_us': r['actual_anchor_timestamp_us'],
     'scenario_id': r['start_token'], 'export_name': 'sd_nuplan_v1.1_%s.pkl' % r['start_token'],
     'path': 'unused-by-standin', 'sha256': sha(src / 'scenarios' / ('sd_nuplan_v1.1_%s.pkl' % r['start_token']))}
    for r in rows]}
(inp / 'manifest_s07.json').write_text(json.dumps(man, indent=1))
order = ['dataset_summary.pkl', 'dataset_mapping.pkl'] + sorted('scenarios/' + k for k in mapping)
(inp / 's07_pull_sums.txt').write_text(''.join('%s  %s\n' % (sha(src / k), k) for k in order))
plan = {'output_root': str(T / 'h5'), 'work_dir': str(T / 'work'), 'scenario_root': str(T / 'scenes'),
        'scene_manifest': {'path': str(T / 'inputs' / 'manifest_s07.json'), 'sha256': sha(inp / 'manifest_s07.json')},
        'provenance_base_dataset': {'path': str(base / 'cl133' / 'code' / 'base_dataset_provenance_cl133.py'),
                                    'sha256': sha(wcopy)}}
(inp / 'plan_s07.json').write_text(json.dumps(plan, indent=1, sort_keys=True))

for mode in ('ok', 'bad'):
    dd = base / ('dev_' + mode)
    dd.mkdir()
    recs = []
    for t in list(reversed(scope)) + outside:          # other group order than the build
        for cid in ('a2', 'ego', 'a1'):
            rec, slots = D.make_record(t, cid)
            if t == scope[0] and cid == 'a1':          # class 2: tied polylines 2 and 3 swapped
                mp = rec['map_polylines'].copy()
                mp[[2, 3]] = mp[[3, 2]]
                rec['map_polylines'] = mp
            if t == scope[1] and cid == 'a1':          # class 1: ego slot, future index 59 still valid
                s = slots.index('ego')
                rec['obj_trajs_future_mask'][s, 59] = True
                rec['obj_trajs_future_state'][s, 59, :] = 1.5
            if mode == 'bad' and t == scope[2] and cid == 'ego':
                rec['obj_trajs'][0, 0, 0] += 1.0
            recs.append((t, cid, rec, slots))
    D.write_h5(dd, recs)
    (dd / 'build_receipt.json').write_text('{}')
    (inp / ('dev_%s.sha' % mode)).write_text(sha(dd / '0.h5'))
print('fixture: %d scope scenes, %d outside; dev_ok %s; dev_bad %s'
      % (len(scope), len(outside), (inp / 'dev_ok.sha').read_text()[:12], (inp / 'dev_bad.sha').read_text()[:12]))
