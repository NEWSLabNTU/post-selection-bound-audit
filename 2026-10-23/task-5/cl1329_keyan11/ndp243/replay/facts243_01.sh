# 243, READ-ONLY, research 11. Step 1 of SUPP_KEYAN11_243_NDPNET_REPLAY_20261219.md (fc069b97): where the original
# shard lists, job configs and products of N2 06 shard 17 and N1 08 shard 18 are, their digests, the anomalous windows.
# Reads only the four folders of the access block. Writes nothing, starts nothing on the card, no label.
nvidia-smi
date -Is
hostname; whoami; cat /proc/loadavg; nproc; grep -E "MemAvailable|MemTotal" /proc/meminfo
df -B1 /mnt/disk1 | tail -1
J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243
P=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
ls -ld /mnt/disk1/thsxw/k11_ndp_replay_20261219 2>&1
echo "#### job folder"; ls -la $J
echo "#### products of the two shards"
ls -ld $J/runs/N2_20261006_s17_* $J/runs/N1_20261008_s18_*
for d in $J/runs/N2_20261006_s17_*/ $J/runs/N1_20261008_s18_*/; do echo "== $d"; ls -la $d; done
for f in $J/runs/N2_20261006_s17_*.log $J/runs/N1_20261008_s18_*.log; do echo "== $f"; tail -c 900 $f; done
echo "#### digests"
sha256sum $J/code/n0_ledger_r5.py $J/code/check_zero.py $J/code/runner.py $J/code/config_N1*.json $J/code/config_N2*.json $J/shards/s17.txt $J/shards/s18.txt $J/s0/formal_s0_20261008.npz $P/native_v1/windows.jsonl $P/entry/shared_actions.py $P/entry/registered_pool.py $P/entry/scenario_descriptor_set.pb \
  /mnt/disk1/thsxw/cl1167_ndpnet_repeat243/weights/20261006/epoch32.ckpt /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211/weights/epoch32.ckpt
wc -l $J/shards/s17.txt $J/shards/s18.txt
echo "#### job log lines of the two shards"
grep -nE "JOB_START|N2_20261006_s17|RATE|TRIAL" $J/job_N2_06.log | cut -c1-420
grep -nE "JOB_START|N1_20261008_s18|RATE|TRIAL" $J/job_N1.log | cut -c1-420
echo "#### which processes are on this card or in this job"
ps -eo pid,user,etimes,args | grep -E "n0_ledger|runner.py|cl1180|cl1167" | grep -v grep | cut -c1-260
CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 $P/venv/bin/python -I -B - <<'PY'
import glob, json, platform, sqlite3
from collections import Counter
import numpy as np
J = '/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243'
U = 2.0 ** -24
print('python', platform.python_version(), 'numpy', np.__version__)
for tag, shard in (('N2_20261006_s17', 's17'), ('N1_20261008_s18', 's18')):
    print('########', tag)
    wins = open(f'{J}/shards/{shard}.txt').read().split()
    for f in sorted(glob.glob(f'{J}/checks/{tag}_*')):
        print('check file', f)
    z = np.load(sorted(glob.glob(f'{J}/checks/{tag}_*_a1.npz'))[0])
    w, k, d60, d30, ds, same = z['window'], z['key'], z['max_m'], z['max_m_first30'], z['max_score'], z['same_first_choice'].astype(bool)
    per = Counter(w.tolist())
    print('windows in list', len(wins), 'with rows', len(per), 'rows', len(w))
    odd = (d60 > 1e-3) | ~same
    for i in np.flatnonzero(odd).tolist():
        print('ANOMALOUS', w[i], k[i], 'place', wins.index(w[i]), 'd60_mm %.6f d30_mm %.6f score_units %.3f same %s' % (d60[i] * 1e3, d30[i] * 1e3, ds[i] / U, bool(same[i])))
    near = (d60 > 1e-4) & ~odd
    print('rows over 1e-4 m that are not anomalous:', Counter(w[near].tolist()))
    bad = sorted(set(w[odd].tolist()))
    loud = set(w[(d60 > 1e-4) | ~same].tolist())
    for b in bad:
        print('window', b, 'place', wins.index(b), 'rows', per[b], 'anomalous', int((odd & (w == b)).sum()))
        quiet = sorted((abs(per[x] - per[b]), wins.index(x), x, per[x], float(d60[w == x].max() * 1e3)) for x in per if x not in loud)
        print('  nearest quiet windows (|rows difference|, place, window, rows, largest mm):', quiet[:5])
    run = sorted(x for x in glob.glob(f'{J}/runs/{tag}_*') if not x.endswith(('.log', '.FWD_OK')))[0]
    t = [json.loads(x) for x in open(run + '/timing.jsonl')]
    wall = sum(x['wall'] for x in t if x['arm'] != 'window_setup') + sum(x['setup'] for x in t if x['arm'] == 'window_setup')
    print('timing file total s %.0f' % wall, {b: round(sum(x.get('wall', 0) + x.get('setup', 0) for x in t if x['window_id'] == b), 1) for b in bad})
    db = sqlite3.connect(f'file:{glob.glob(run + "/*.sqlite")[0]}?mode=ro', uri=True)
    print('tables', db.execute('select name, sql from sqlite_master').fetchall())
    print('metadata', {a: v[:200] for a, v in db.execute('select key, value from metadata')})
PY
date -Is
