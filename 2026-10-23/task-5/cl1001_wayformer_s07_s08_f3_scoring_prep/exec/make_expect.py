"""CL1001: write the EXPECT file for check_seed_241.py from governing files (new file, never overwritten).
usage: python -B make_expect.py SEED CONSTRUCTED(0|1) REVISION     -> records/EXPECT_sNN_<REVISION>.json
Origins: DELIVERY (formal/certificate INDEX, access_check, compare); checkpoint digest from final_checkpoint.json as read
at step 1 (records/STEP1_142_RAW.txt, file digest equal to DELIVERY); cache from the formal HEADER at step 1;
a1_identities = S03_INPUTS.json 'a1' in the bundle (06 registered value); a1_06_sha256 = 06 production A1 (cl812 records);
manifests = the relay manifests written by relay_seed.py (142 sha256sum at the source)."""
import hashlib
import json
import sys
from pathlib import Path

TASK = Path(__file__).resolve().parents[1]
T5 = TASK.parent
REC = TASK / 'records'
seed, constructed, revision = int(sys.argv[1]), bool(int(sys.argv[2])), sys.argv[3]
nn = str(seed)[-2:]
DELIVERY = {20261007: ('cl788_wayformer_ledger_stage_b/records/S07_DELIVERY_20261206.json', 'cd018fd14de36df110050d3cab096634a37b366cf8da608b7fda668f7c005d84'),
            20261008: ('cl788_wayformer_ledger_stage_b/records/s08_disposition_142_copies_20261206_02/DELIVERY.json', 'c3e934b67efe7770ce98ce75d740edd2a9d354abded27f3e43a2df8633764fe4')}[seed]
CHECKPOINT = {20261007: '1ed3f76a4214269f7747a1ed8fc7f471424283b3fe13979ca42d585a2f3cd98f',
              20261008: '112099a1fc6f7e1a8368616cf1ea99ed418860bde45c550aedfb959f941f33d5'}[seed]
CACHE = '7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d'
A1_06 = '5b9acfa2865f6d51fc5ab2d7dbf5bf7414d25fe34c6a5f71f9d1c004612279c9'
raw = (T5 / DELIVERY[0]).read_bytes()
assert hashlib.sha256(raw).hexdigest() == DELIVERY[1]
art = json.loads(raw)['artefacts']
s03 = json.loads((REC / f'bundle_s{nn}/candidate_01/S03_INPUTS.json').read_bytes())
manifests = {}
for part in ('formal', 'certificate', 'receipts'):
    p = REC / f'RELAY_s{nn}_{part}_MANIFEST.txt'
    if p.exists():
        manifests[part] = [row.split() for row in p.read_text().splitlines()]
E = dict(seed=seed, root=f'/home/thsxw/cl812_s{nn}_rehearsal_01', formal_index=art['formal_index']['sha256'],
         certificate_index=art['certificate_index']['sha256'], access_check=art['access_check']['sha256'],
         compare=art['compare']['sha256'], checkpoint=CHECKPOINT, cache=CACHE, a1_identities=s03['a1'],
         a1_06_sha256=A1_06, production_a1_dir='production_a1_01', manifests=manifests, receipts_constructed=constructed)
out = REC / f'EXPECT_s{nn}_{revision}.json'
with out.open('xb') as f:
    f.write(json.dumps(E, indent=1).encode())
print(out.name, hashlib.sha256(out.read_bytes()).hexdigest(), {k: len(v) for k, v in manifests.items()})
