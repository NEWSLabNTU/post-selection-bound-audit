"""Build the handoff from the terminal 241 audit and the frozen input references."""
import hashlib
import json
from pathlib import Path

d=Path(__file__).resolve().parents[1]
r=d/'records'
audit=r/'DEC05_AUDIT_RESULT.txt'
a=json.loads(audit.read_bytes().splitlines()[0])
cfg=a['inputs']
clean=json.loads((r/'DEC05_LOCAL_CLEANUP.json').read_bytes())
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

assert [a['launches'][k]['rc'] for k in ('A1','F3','score')]==[0,0,0]
assert a['F3']['passed'] and a['F3']['read_windows']==795
assert a['label_reads']==2915
assert a['CERTIFICATE_F3']['identities_sha256']==a['F3']['identities_sha256']
lines=['# CL812 | Seed 20261006 full paired synthetic rehearsal',
       'Tier 1 - A seed mismatch or incomplete pair would invalidate this rehearsal. [C01][C02]',
       'Action: none','',
       'Both accepted entries ran on CPU on 241 in /home/thsxw/cl812_s06_rehearsal_01/dec05_pair_01/run. '
       'All targets, unlocks and access entries belonged to the private synthetic fixture. Both production gate files were read as bytes on 142 and verified against their individual FINAL_EVIDENCE digests. [C02][C03][C04]',
       '', '## Input identities','',
       '| Input | SHA-256 |','|---|---|']
bindings=json.loads((d.parent/'cl858_handoff_wayformer_review_4/wayformer_posttraining/FULL_PAIR_ASSEMBLY.json').read_bytes())
for name,value in [('Checkpoint',bindings['checkpoint_sha256']),('Formal INDEX',cfg['formal']['sha256']),
                   ('Certificate INDEX',cfg['certificate']['sha256']),('RANK',cfg['receipts']['RANK']['sha256']),
                   ('B10',cfg['receipts']['B10']['sha256']),('Formal window set','eca005f9d6fd9b929cfe270bb1f6a7319a29314ac4842b4ee4171eed8448e3a6'),
                   ('Cache INDEX','7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d'),
                   ('Matched identities',cfg['identities_sha256']),('Groups',cfg['groups']['sha256']),
                   ('Private targets',cfg['h5_sha256']),('F3 sources',cfg['f3_inputs']['sha256']),
                   ('A1',cfg['a1']['sha256']),('F3',cfg['receipts']['F3']['sha256']),('Packing',cfg['packing']['sha256']),
                   ('Disposition',cfg['receipts']['disposition']['sha256'])]:
    lines.append(f'| {name} | `{value}` [C02][C03][C04] |')
lines+=['','## Execution and comparison','',
        'A1, F3 and score each exited 0. A1 matched 795 windows across 40 vehicle days. F3 passed both registered comparisons. The two scoring passes shared the targets from 2,915 single-window reads. [C02]',
        '', '| Ledger | Windows | Action rows | Residual-flagged rows | Score receipt SHA-256 | Radii |',
        '|---|---:|---:|---:|---|---|']
for k in ['formal','certificate']:
    v=a['roles'][k]
    assert v['windows']==2915
    lines.append(f"| {k} | {v['windows']} | {v['actions']} | {v['flagged_rows']} | `{v['receipt_sha256']}` | {a[k.upper()+'_RADII_RECEIPT']['status']} [C02] |")
lines+=['','The primary and backup action and window files agreed byte for byte by SHA-256. The recorded sequence was '
        +', '.join(s['stage'] for s in a['stages'])+'. [C02]',
        '', 'The source packing comparison recorded 2,563,170 actions, 3 top-1 flips and maximum xy deviation 0.0951819553384599 mm. The paired disposition was settled/include. [C04][C08]',
        '', 'Certificate F3 descriptive comparisons (mm), paired with formal F3. [C02]', '',
        '| Comparison | Formal mean / upper | Certificate mean / upper |','|---|---|---|']
for k,v in a['CERTIFICATE_F3']['comparisons'].items():
    f=a['F3']['comparisons'][k]
    lines.append(f"| {k} | {f['mean_mm']} / {f['upper_mm']} | {v['mean_mm']} / {v['upper_mm']} [C02] |")
lines+=['', 'Stage failures: '+json.dumps(a['exceptions'])+'. Score receipt statuses: '+', '.join(k+'='+v['receipt']['status'] for k,v in a['roles'].items())+'. [C02]',
        '', '## Transfer and remaining review','',
        f"The interrupted relay resumed after the first 3,300 verified files were rechecked. The final receiver verified {clean['verified_files']:,} ledger and receipt files plus the separate differences file. The PC retained zero ledger payload copies and had {clean['free_bytes']:,} free bytes on D at completion. [C05][C06][C07]",
        '', 'The reviewer still needs to update the 06 WALK and EVIDENCE against this run and the production preparation evidence, submit them for independent GPT-side review and record the owner’s release before real access. This rehearsal supplies engineering evidence only. [C01][C09]',
        '', '```claims']
paths=[d/'DISPATCH_S06_FULL_PAIR_SYNTHETIC_20261205.md',audit,
       d.parent/'cl807_wayformer_noise_production/final_delivery_20261203/FINAL_EVIDENCE.json',
       d.parent/'cl858_handoff_wayformer_review_4/wayformer_posttraining/PAIR_INPUT_BINDINGS.json',
       r/'DEC05_LOCAL_CLEANUP.json',r/'DEC05_TRANSFER.txt',r/'DEC05_DIFF_VERIFIED.txt',
       d.parent/'cl471_wayformer_training/remote/ssh142_log/2114_10.2.15.142/stdout.txt',d/'GATE_CL812_DELIVERY_S06.md',
       r/'DEC05_PLAN.txt',r/'DEC05_BEFORE.json',d/'exec/scoring_entries.py']
for i,p in enumerate(paths,1):
    lines.append(f"C{i:02} | sha | {p.relative_to(d.parent).as_posix()} | {digest(p)}")
lines+=['```','']
(d/'HANDOFF_S06_FULL_PAIR_SYNTHETIC_20261205.md').write_bytes('\n'.join(lines).encode())
