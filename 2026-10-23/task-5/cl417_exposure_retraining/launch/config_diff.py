"""Step 5: key-by-key comparison of each CL417 arm payload (and its formal application / frozen roots / job.json) with the seed-2
payload as deployed (CL128, 56daae53...).  Every leaf that differs is put in one class; anything unclassified is reported as UNEXPECTED."""
import hashlib, json, os, re, sys
T5 = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
S2 = os.path.join(T5, 'cl128_seed2_launch_241', 'formal_241_corun', 'out', 'formal-s20261007-v1')
def load(p, want=None):
    b = open(p, 'rb').read()
    if want and hashlib.sha256(b).hexdigest() != want: sys.exit('STOP: %s' % p)
    return json.loads(b)
def flat(x, p='', out=None):
    out = {} if out is None else out
    if isinstance(x, dict):
        for k, v in x.items(): flat(v, p + '.' + k, out)
    elif isinstance(x, list) and x and all(isinstance(v, dict) and 'root_id' in v for v in x):
        for v in x: flat(v, p + '[' + v['root_id'] + ']', out)
    elif isinstance(x, list) and x and all(isinstance(v, dict) for v in x):
        for i, v in enumerate(x): flat(v, p + '[%d]' % i, out)
    else: out[p] = x
    return out
EVO, D1 = '/mnt/evo/thsxw/unitraj_av2_v1', '/mnt/disk1/thsxw/unitraj_av2_v1'
def classify(k, a, b):
    if re.search(r'\.roots\[.*\]\.(h_count|file_list_sha256|h5_dir)$', k) or k in ('.samples', '.common.cache_path', '.common.h5_path_map.to_prefix', '.frozen_sha.frozen_h_manifest.jsonl', '.frozen_sha.frozen_roots.json') or k.startswith('.cl417'):
        return 'A filtered list and what derives from it (sample count, steps, list/manifest identity, list location)'
    if re.search(r'(exp_name|write_domain|deploy_dir|\.id$|control_path|output_dir|run_identity|basis\.path|\.steps|frozen_sha\.formal_application\.json|job_payload_sha256)', k):
        return 'B run identity and output paths'
    if isinstance(a, str) and isinstance(b, str) and a.replace(EVO, D1) == b:
        return 'C host path: same file at the 243 path (bytes bound by the same SHA)'
    if re.search(r'(host|hostname|gpu_bus|gpu_target|CUDA_VISIBLE_DEVICES|corun|local_budget_basis|rulings\.gpu)', k):
        return 'C host: machine name, the one card of 243, wording of the record fields'
    return 'UNEXPECTED'
res = {}
for arm in ('mx', 'my'):
    o = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out', 'cl417-%s-s20261007-v1' % arm)
    pairs = [('job_payload', load(os.path.join(S2, 'job_payload.00000000_04_00.0.json'), '56daae5355d35f654032bd525fec45e1247ad3375f4d8d443ca917303945693e'), load(os.path.join(o, 'job_payload.json'))),
             ('job', load(os.path.join(S2, 'job.00000000_04_00.0.json')), load(os.path.join(o, 'job.json'))),
             ('formal_application', load(os.path.join(S2, 'formal_application.json')), load(os.path.join(o, 'formal_application.json'))),
             ('frozen_roots', load(os.path.join(S2, 'frozen_roots.json')), load(os.path.join(o, 'frozen_roots.json')))]
    rows = []
    for name, a, b in pairs:
        fa, fb = flat(a), flat(b)
        for k in sorted(set(fa) | set(fb)):
            if fa.get(k, '<absent>') != fb.get(k, '<absent>'):
                rows.append({'file': name, 'key': k, 'seed2': fa.get(k, '<absent>'), 'arm': fb.get(k, '<absent>'), 'class': classify(k, fa.get(k), fb.get(k))})
        if name == 'job_payload':
            same = sum(1 for k in fa if k in fb and fa[k] == fb[k])
            print(arm, name, 'leaves seed2', len(fa), 'arm', len(fb), 'identical', same)
    res[arm] = rows
    from collections import Counter
    print(arm, Counter(r['class'][:1] for r in rows), [r['key'] for r in rows if r['class'] == 'UNEXPECTED'])
data = json.dumps(res, indent=1, ensure_ascii=False, sort_keys=True).encode() + b'\n'
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'CONFIG_DIFF_vs_seed2.json'), 'wb').write(data)
print('CONFIG_DIFF_vs_seed2.json', hashlib.sha256(data).hexdigest())
