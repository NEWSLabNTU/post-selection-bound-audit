"""CL1001 step 1: generate the two read-only server scripts from the bound DELIVERY files and the 06 manifest.
Writes records/step1_241.sh and records/step1_142.sh (new files only). Read-only on the servers."""
import json
from pathlib import Path

T5 = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parents[1] / 'records'
CL812 = T5 / 'cl812_wayformer_s06_dev_scoring_prelaunch'
CL788 = T5 / 'cl788_wayformer_ledger_stage_b' / 'records'

manifest = json.loads((CL812 / 'records/candidate_01_manifest.json').read_bytes())
pre = json.loads((CL812 / 'final_review_s06_20261205/records/real_score_06_01/preconditions.json').read_bytes())
deliveries = {
    '20261007': json.loads((CL788 / 'S07_DELIVERY_20261206.json').read_bytes()),
    '20261008': json.loads((CL788 / 's08_disposition_142_copies_20261206_02/DELIVERY.json').read_bytes()),
}

r06 = '/home/thsxw/cl812_s06_rehearsal_01'
p06 = '/home/thsxw/cl812_s06_production_01'
expect = []
for name, sha in sorted(manifest.items()):
    expect.append((sha, f'{r06}/candidate_01/{name}'))
for path, sha in sorted(pre['modules'].items()):
    if '/score_mask_01/' in path or '/formal_s20261007/' in path:
        expect.append((sha, path))
expect += [
    ('9fad0f6727af72800210fe1d81eac018b80124a301096d5979bea52abd4add8c', f'{p06}/groups.json'),
    ('5b9acfa2865f6d51fc5ab2d7dbf5bf7414d25fe34c6a5f71f9d1c004612279c9', f'{p06}/A1.primary/A1.json'),
    ('0010142df508811959bb2d0f31118ce3bbcdfcd62e6c643bd2a23e0ef51aff95', f'{r06}/ledgers/formal/INDEX.json'),
    ('f695e7267eb4c7720dbfd97dc10a0a4c5b301213e4539f47d09ad240732d2d09', f'{r06}/dec05_pair_01/ledger/INDEX.json'),
    ('03cc9b95659f1ae4efc15584fcc43279adaae6676f444515ed39b9c4d37800cf', f'{r06}/dec05_pair_01/compare/RECEIPT.json'),
    ('7facdba8f6e367609ccda6de696aa5540353e8b02f7ee1933c5f3b14d62068b7', f'{r06}/dec05_pair_01/access_check.json'),
    ('bed878e8b237d03083577d8aa277e9342cb7fd808422adde9b9cc98a4a4b9a67', f'{r06}/dec05_pair_01/production_RANK.json'),
    ('a4f2445a014dd2e0f3e2fb6b3d795eb9a64f1bbfbc11eb04af6cd5534c948886', f'{r06}/dec05_pair_01/production_B10.json'),
]
s241 = ['set -u', 'echo "== nvidia-smi"', 'nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader',
        'echo "== clock $(date -Is) host $(hostname)"', 'uptime', 'nproc', 'free -b | head -2']
for d in ('/home/thsxw/cl812_s07_rehearsal_01', '/home/thsxw/cl812_s08_rehearsal_01', '/home/thsxw/cl1001_delta_wf_lock_01'):
    s241.append(f'if test -e {d}; then echo "ROOT {d} EXISTS"; else echo "ROOT {d} absent"; fi')
s241 += ['echo "== df /home/thsxw"', 'df -B1 /home/thsxw', 'findmnt -T /home/thsxw -o TARGET,SOURCE,FSTYPE',
         f'echo "== expected 06 files: {len(expect)}"', "sha256sum -c - <<'LIST' 2>&1 | sed 's/^/CHECK /'"]
s241 += [f'{sha}  {path}' for sha, path in expect]
s241 += ['LIST', f'echo "== extra files in candidate_01 not in manifest"',
         f'cd {r06}/candidate_01 && find . -type f | LC_ALL=C sort | sed "s/^/CANDFILE /"',
         f'cd {r06}/score_mask_01 && find . -type f | LC_ALL=C sort | sed "s/^/MASKFILE /"',
         'echo "== cl149_gate"', 'cd /home/thsxw/cl131/cl149_gate && find . -maxdepth 2 -type f -name "*.py" | LC_ALL=C sort | xargs -r sha256sum | sed "s/^/GATE /"',
         'echo "== 06 sizes"',
         f'du -sb {r06}/ledgers/formal {r06}/dec05_pair_01/ledger {r06}/dec05_pair_01/run 2>&1 | sed "s/^/SIZE /"',
         f'ls {r06}/dec05_pair_01/run | sed "s/^/RUN /"',
         f'du -sb {r06}/dec05_pair_01/run/score.primary {r06}/dec05_pair_01/run/score.backup {r06}/dec05_pair_01/run/synthetic.h5 2>&1 | sed "s/^/SIZE /"',
         'echo "== end $(date -Is)"']
(OUT / 'step1_241.sh').open('x', encoding='ascii', newline='\n').write('\n'.join(s241) + '\n')

s142 = ['set -u', 'echo "== nvidia-smi"', 'nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader',
        'echo "== clock $(date -Is) host $(hostname)"']
for seed, dl in deliveries.items():
    s142.append(f'echo "== DELIVERY {seed}"')
    s142.append("sha256sum -c - <<'LIST' 2>&1 | sed 's/^/CHECK " + seed + " /'")
    for key, art in sorted(dl['artefacts'].items()):
        s142.append(f"{art['sha256']}  {art['path']}")
    s142.append('LIST')
    base = f'/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_{seed}'
    cert = Path(dl['artefacts']['certificate_index']['path']).parent.as_posix()
    s142 += [f'du -sb {base}/formal {cert} | sed "s/^/SIZE {seed} /"',
             f'echo "FILES {seed} formal $(find {base}/formal -type f | wc -l) certificate $(find {cert} -type f | wc -l)"',
             f'echo "HEADER {seed} formal"; cat {base}/formal/HEADER.json; echo',
             f'echo "FINAL {seed}"; cat {base}/final_checkpoint.json; echo']
    gates = f'/tmp3/thsxw_wf/cl807/s{seed[-2:]}_gates_r1/records'
    s142.append(f'echo "== gate receipts {seed}"; ls -la {gates} | grep -E "production_(RANK|B10)" || echo "NONE {seed}"')
    for g in ('RANK', 'B10'):
        f = f'{gates}/production_{g}.json'
        s142.append(f'if test -f {f}; then sha256sum {f}; cat {f}; echo; else echo "ABSENT {f}"; fi')
s142.append('echo "== end $(date -Is)"')
(OUT / 'step1_142.sh').open('x', encoding='ascii', newline='\n').write('\n'.join(s142) + '\n')
print('expected 06 files', len(expect))
