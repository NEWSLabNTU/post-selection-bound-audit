"""Write l241/inv_01.sh: inv_01.py embedded verbatim as a heredoc, run once over the stored first-read records of the
four WOMD cells (research 11, 2026-12-25).  Read-only; nothing is written on 241.  New file only.
usage: python -I -B build_inv_01.py"""
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
py = (HERE / 'inv_01.py').read_text(encoding='utf-8')
assert 'PYEOF' not in py and '\r' not in py
NDP = '/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01'
DT = '/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1'
AB = '/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root'
WF = '/home/thsxw/WF-MAIN-CL1313-a01'
items = []
for tag, root in (('NDP', NDP), ('DT', DT)):
    if tag == 'DT':
        items.append(('DT_root', 'dir', root))
    items.append((tag + '_r', 'dir', root + '/restricted'))
    for s in ('06', '07', '08'):
        d = '%s/restricted/202610%s' % (root, s)
        items += [(tag + '_d' + s, 'dir', d), (tag + '_a' + s, 'jsonl', d + '/actions.jsonl'),
                  (tag + '_s' + s, 'json', d + '/seed.json'), (tag + '_c' + s, 'npz', d + '/components.npz')]
items.append(('AB_seed', 'dir', AB + '/seed'))
for s in ('06', '07', '08'):
    d = '%s/seed/202610%s' % (AB, s)
    items += [('AB_d' + s, 'dir', d), ('AB_g' + s, 'json', d + '/SEED_AGGREGATES.json'),
              ('AB_e' + s, 'json', d + '/ENDPOINT_AGGREGATES.json'), ('AB_i' + s, 'json', d + '/INPUT_STATUS.json')]
items += [('AB_j', 'dir', AB + '/joint'), ('AB_rd', 'json', AB + '/joint/READINGS.json'),
          ('AB_rs', 'csv', AB + '/joint/RESULTS.csv'), ('AB_fc', 'csv', AB + '/joint/FORECASTS.csv'),
          ('AB_je', 'json', AB + '/joint/ENDPOINT_AGGREGATES.json'), ('WF_root', 'dir', WF)]
for s in ('06', '07', '08'):
    d = '%s/WF-MAIN-CL1313-%s-a01' % (WF, s)
    items += [('WF_d' + s, 'dir', d), ('WF_p' + s, 'dir', d + '/private'),
              ('WF_r' + s, 'reduced', d + '/private/REDUCED.bin'), ('WF_x' + s, 'json', d + '/exit.json')]
items.append(('WF_int', 'json', WF + '/internal.json'))
args = ' \\\n  '.join('%s %s %s' % t for t in items)
sh = f"""# Ruler sheet (note e18a3493) and deepen batch 1 (note 8b58f774), step 0: names, shapes and types of the stored
# first-read records of AutoBot, Wayformer, NDPNet and DenseTNT (WOMD); no values.  Read-only, writes nothing.
# Embedded program: inv_01.py sha256 {hashlib.sha256(py.encode()).hexdigest()}
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1"
echo "STEP host $(hostname) $(date '+%F %T %z')"
cd /home/thsxw || exit 3
nice -n 19 taskset -c 8,11,15,16,17,18,21,22 $ENVV "$PY" -I -B - \\
  {args} <<'PYEOF'
{py}PYEOF
echo "RC $?"
date '+DATE %F %T %z'
"""
p = HERE / 'l241' / 'inv_01.sh'
with open(p, 'x', encoding='utf-8', newline='\n') as f:
    f.write(sh)
print('WROTE', p.name, hashlib.sha256(p.read_bytes()).hexdigest(), 'items', len(items))
