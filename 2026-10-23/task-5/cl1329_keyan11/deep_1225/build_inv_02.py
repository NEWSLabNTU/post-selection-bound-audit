"""Write l241/inv_02.sh: inv_02.py embedded verbatim as a heredoc, run once on 241 over the files that deepen batch 1
(note 8b58f774) would use (research 11, 2026-12-25).  Read-only; nothing is written on 241.  New file only.
DenseTNT items are key lists only (kind ids_t1: window keys and replaceable flags), never a field tree.
usage: python -I -B build_inv_02.py"""
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
py = (HERE / 'inv_02.py').read_text(encoding='utf-8')
assert 'PYEOF' not in py and '\r' not in py
NDP = '/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01/restricted'
DT = '/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/restricted'
AB = '/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed'
ABL = {'06': '/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261006',
       '07': '/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261007',
       '08': '/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008'}
WF = '/home/thsxw/WF-MAIN-CL1313-a01'
WFL = {'06': '/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/sets/s06_full_actions/ledger',
       '07': '/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/sets/s07_full_actions/ledger',
       '08': '/home/thsxw/wf_p7_cl1020/sets/s08_full_actions/ledger'}
S = ('06', '07', '08')
items = []
for s in S:
    items.append(('NDP_k' + s, 'ids_t1', '%s/202610%s/actions.jsonl' % (NDP, s)))
for s in S:
    items.append(('DT_k' + s, 'ids_t1', '%s/202610%s/actions.jsonl' % (DT, s)))
d = AB + '/20261006'
items += [('AB_ag', 'csv', d + '/ARM_GAINS.csv'), ('AB_wq', 'csv', d + '/window_quantities.csv'),
          ('AB_rc', 'csv', d + '/RATIO_COMPONENTS.csv'), ('AB_ns', 'csv', d + '/NOISE_SCORES.csv'),
          ('AB_pa', 'csv', d + '/PROFILE_AGGREGATES.csv'), ('AB_wi', 'jsonl', d + '/WINNERS.jsonl'),
          ('AB_mp', 'jsonl', d + '/MAPPING.jsonl'), ('AB_ce', 'jsonl', d + '/CENSUS.jsonl'),
          ('AB_ps', 'json', d + '/PROJECTION_SIGN.json'), ('AB_fi', 'json', d + '/FINAL_IDS.json'),
          ('AB_st', 'npz', d + '/store_20261006.npz'), ('AB_e0', 'dir', d + '/eps0'), ('AB_e1', 'dir', d + '/eps1'),
          ('AB_or', 'dir', d + '/original')]
for s in S:
    items.append(('AB_k' + s, 'ids_ab', '%s/202610%s/window_quantities.csv' % (AB, s)))
items += [('ABL_dir', 'dir', ABL['06']), ('ABL_hd', 'json', ABL['06'] + '/HEADER.json'),
          ('ABL_ix', 'json', ABL['06'] + '/INDEX.json'), ('ABL_id', 'jsonl', ABL['06'] + '/ACTION_IDENTITIES.jsonl'),
          ('ABL_sh', 'npzfirst', ABL['06'])]
for s in S:
    items.append(('ABL_k' + s, 'ids_abidx', ABL[s] + '/INDEX.json'))
p = WF + '/WF-MAIN-CL1313-06-a01/private'
items += [('WF_red', 'reduced', p + '/REDUCED.bin'), ('WF_nat', 'json', p + '/NATIVE_PRIVATE.json'),
          ('WF_evp', 'json', p + '/EVAL_PROFILE_PRIVATE.json'), ('WF_adm', 'json', p + '/ADMIN_PRIVATE.json')]
for s in S:
    items.append(('WF_k' + s, 'ids_wf', '%s/WF-MAIN-CL1313-%s-a01/private/REDUCED.bin' % (WF, s)))
items += [('WFL_dir', 'dir', WFL['06']), ('WFL_hd', 'json', WFL['06'] + '/HEADER.json'),
          ('WFL_ix', 'json', WFL['06'] + '/INDEX.json'), ('WFL_sh', 'npzfirst', WFL['06'])]
for s in S:
    items.append(('WFL_k' + s, 'ids_wfidx', WFL[s] + '/INDEX.json'))
args = ' \\\n  '.join('%s %s %s' % t for t in items)
sh = f"""# Deepen batch 1 (note 8b58f774), step 0: names, shapes and types of the records and ledgers the batch would use, and
# label-free window-key / replaceable-set comparisons across the four WOMD models; no values.  Read-only, writes nothing.
# Embedded program: inv_02.py sha256 {hashlib.sha256(py.encode()).hexdigest()}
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
p = HERE / 'l241' / 'inv_02.sh'
with open(p, 'x', encoding='utf-8', newline='\n') as f:
    f.write(sh)
print('WROTE', p.name, hashlib.sha256(p.read_bytes()).hexdigest(), 'items', len(items))
