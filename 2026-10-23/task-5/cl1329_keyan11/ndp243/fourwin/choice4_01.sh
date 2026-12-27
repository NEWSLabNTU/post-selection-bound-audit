nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader
# 243, READ-ONLY, research 11: the rows with another first choice out of my own tables.log: ranks, score gaps, distances between first-choice trajectories.
/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/bin/python -I -B - /mnt/disk1/thsxw/k11_ndp_fourwin_20261219/tables.log <<'PY'
import json, sys
for x in open(sys.argv[1]):
    if x.startswith('CHOICE'): print(x.strip())
    if x.startswith('   {'):
        r = json.loads(x); d = r['mean_distance_first30_m']
        print(r['window'], r['key'], 'choice', r['formal_choice'], '->', r['zero_choice'], 'ranks formal', tuple(r['rank_in_formal'].values()), 'zero', tuple(r['rank_in_zero'].values()), 'gap units', tuple(r['score_gap_units_of_2_24'].values()), 'dist m: choices %.6f modes in formal %.6f same mode %.2e' % tuple(d.values()))
PY
