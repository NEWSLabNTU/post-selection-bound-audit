"""CL183 §5.1: Delta = 0.01 x arithmetic mean of the three seeds' dev S0 Top-1 ADE day-equal means.
The three means are read (full precision, not typed) from the descriptive outputs RUN_CHECKS.json -> reconcile.S0_top1.script
of CL152 (seed 2), CL167 (seed 3), CL182 (seed 1); each file is SHA-checked against its delivered SHA list.
usage: python -B cl183_delta.py T5 OUT.json"""
import hashlib, json, os, sys
T5, OUT = sys.argv[1], sys.argv[2]
SRC = {'20261006': ('cl182_seed1_scoring_store_b6/results/desc_fetch/desc/out/RUN_CHECKS.json', 'cl182_seed1_scoring_store_b6/SHA256SUMS_CL182.txt', 'results/desc_fetch/desc/out/RUN_CHECKS.json'),
       '20261007': ('cl152_seed2_oracle_descriptives/results/out/RUN_CHECKS.json', 'cl152_seed2_oracle_descriptives/SHA256SUMS_CL152.txt', 'results/out/RUN_CHECKS.json'),
       '20261008': ('cl167_seed3_scoring_and_descriptives/results/out/RUN_CHECKS.json', 'cl167_seed3_scoring_and_descriptives/SHA256SUMS_CL167.txt', 'cl167_seed3_scoring_and_descriptives/results/out/RUN_CHECKS.json')}
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
out, means = {'sources': {}}, []
for s, (rel, lst, entry) in SRC.items():
    p = os.path.join(T5, *rel.split('/'))
    hits = [l.split()[0] for l in open(os.path.join(T5, *lst.split('/')), encoding='utf-8') if len(l.split(None, 1)) == 2 and l.split(None, 1)[1].strip().lstrip('*') == entry]
    got = sha(p)
    if len(hits) != 1 or hits[0] != got:
        raise SystemExit('%s: SHA %s vs list %s' % (rel, got, hits))
    r = json.load(open(p, encoding='utf-8'))['reconcile']
    v = r['S0_top1']['script']
    assert r['ok'] is True and r['S0_top1']['abs_diff'] == 0.0
    out['sources'][s] = {'file': rel, 'sha256': got, 'list': lst, 'S0_top1_day_equal_mean_mm': v,
                         'n_windows': r['S0_top1']['n_windows'], 'n_days': r['S0_top1']['n_days']}
    means.append(v)
out['mean_of_three_mm'] = sum(means) / 3.0
out['delta_mm'] = 0.01 * out['mean_of_three_mm']
out['delta_mm_repr'] = repr(out['delta_mm'])
out['code_sha256'] = sha(os.path.abspath(__file__))
json.dump(out, open(OUT, 'w', encoding='utf-8'), indent=1)
print(json.dumps(out, indent=1))
