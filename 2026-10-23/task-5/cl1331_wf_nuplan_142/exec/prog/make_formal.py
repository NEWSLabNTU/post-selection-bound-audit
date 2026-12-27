"""PC. Formal config from the coordinator's release file. Writes no permit and starts nothing.
usage: python make_formal.py template OUT.json            unsigned form for the coordinator
       python make_formal.py config   RELEASE.json SHA256 OUT_DIR HOURS_PER_LEG
The three empty fields owner, signed_at and coordinator_clearance are the coordinator's."""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[2]
INV = T5 / 'cl1330_keyan10/wf/approval22/preflight13/install01/FUTURE_INVENTORY.proposal.json'
ITEM = T5 / 'cl_mainline_operations_20261222/WF7B_ITEM13_20261222_r2.md'
SEEDS = ('s20261006', 's20261007', 's20261008')
H = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
inv = json.loads(INV.read_bytes())
FIXED = dict(
    scope='Wayformer-nuPlan-7b', kind='FORMAL', truth_join=False, drive_label='formal01',
    root={h: inv[h]['root'] for h in ('241', '142')},
    inventory_sha256='7a2944fd888369564a3039cf5a87bed516287a9ec2a4e266c3ebe57a973e2502',
    item13_sha256='f33e2d0294d7bbc51a72ed3da817332f634589ac7ea0f6e1f99c424976258ef6',
    accepted_comparison='c99b16cf901f57f763a41c4ba82d71d888a9843109b2ced27bb0a64f285f9e50',
    prior=dict(build='3eb88fb3236a5ffcbfb5c57849e5985107666144624da7479d77382ed07e2dab',
               compare='2c339edafb3c05c2ad28ccd50f9ef56736e1b03589aa44de698b29dce0940bd3',
               project='99989cc68811d1254973d6559f91f44aadf9973208571d60606f5abc53492e70'),
    phases={'241': ['send_history'] + ['receive_' + s for s in SEEDS],
            '142': ['receive_history'] + list(SEEDS) + ['send_' + s for s in SEEDS]},
    transfer_limit_bytes=dict(project=8 * 10 ** 9, **{s: 60 * 10 ** 9 for s in SEEDS}),
    required_free_bytes={'241': 60 * 10 ** 9, '142': 60 * 10 ** 9}, required_inodes={'241': 20000, '142': 20000},
    minimum_free_MiB=12000)
assert H(INV) == FIXED['inventory_sha256'] and H(ITEM) == FIXED['item13_sha256']

if sys.argv[1] == 'template':
    out = Path(sys.argv[2])
    with out.open('xb') as f:
        f.write((json.dumps(dict(FIXED, owner='', signed_at='', coordinator_clearance=''), indent=1, sort_keys=True) + '\n').encode())
    print(H(out), out)
else:
    rel, pin, box = Path(sys.argv[2]), sys.argv[3], Path(sys.argv[4])
    assert H(rel) == pin, 'release digest'
    r = json.loads(rel.read_bytes())
    assert set(r) == set(FIXED) | {'owner', 'signed_at', 'coordinator_clearance'}
    assert all(r[k].strip() for k in ('owner', 'signed_at', 'coordinator_clearance')), 'unsigned release'
    assert 'WALK' not in r['owner']
    loose = ('transfer_limit_bytes', 'required_free_bytes', 'required_inodes', 'minimum_free_MiB', 'drive_label')
    for k in FIXED:
        assert k in loose or r[k] == FIXED[k], 'release field ' + k
    box.mkdir(parents=True, exist_ok=True)
    extra = {'inventory.json': str(INV), 'authority/item13.md': str(ITEM)}
    (box / 'expect.json').write_text(json.dumps(dict(windows=4817, actions=4975485)))
    (box / 'pump.json').write_text(json.dumps(dict(
        tag='wf_formal', hours=max(6.0, float(sys.argv[5])), root=r['root'], python={h: inv[h]['python'] for h in ('241', '142')}, release=str(rel),
        expect=str(box / 'expect.json'), extra={'241': extra, '142': extra}), indent=1))
    print('config', box / 'pump.json')
