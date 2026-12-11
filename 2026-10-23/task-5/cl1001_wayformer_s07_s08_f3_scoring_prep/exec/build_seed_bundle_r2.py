"""r2 of build_seed_bundle.py: r1 asserted 35 members; the 06 manifest has 32 (+2 score_mask_01 = 34). Only that line differs.
CL1001 P1: build the seed-bound bundle for seed 20261007 or 20261008 from the 06 module set that ran 06's real F3
(candidate_01) and real scoring (score_mask_01), changing only the seed constants listed in TABLE.
usage: build_seed_bundle.py 20261007|20261008
Seed values are read from bound files: formal INDEX digest from the seed's DELIVERY; checkpoint digest from the
final_checkpoint.json bytes printed in records/STEP1_142_RAW.txt, whose SHA-256 must equal the DELIVERY digest.
Writes (new only): records/bundle_sNN/{candidate_01,score_mask_01}/..., records/bundle_sNN/BUILD.json,
records/bundle_sNN/P1_DIFF_vs_06.diff, records/bundle_sNN/deploy_sNN_241.sh."""
import base64
import difflib
import gzip
import hashlib
import io
import json
import re
import sys
import tarfile
from pathlib import Path

T5 = Path(__file__).resolve().parents[2]
TASK = Path(__file__).resolve().parents[1]
REC = TASK / 'records'
sha = lambda b: hashlib.sha256(b).hexdigest()

seed = int(sys.argv[1])
assert seed in (20261007, 20261008)
nn = str(seed)[-2:]
DELIVERY = {20261007: T5 / 'cl788_wayformer_ledger_stage_b/records/S07_DELIVERY_20261206.json',
            20261008: T5 / 'cl788_wayformer_ledger_stage_b/records/s08_disposition_142_copies_20261206_02/DELIVERY.json'}[seed]
DELIVERY_SHA = {20261007: 'cd018fd14de36df110050d3cab096634a37b366cf8da608b7fda668f7c005d84',
                20261008: 'c3e934b67efe7770ce98ce75d740edd2a9d354abded27f3e43a2df8633764fe4'}[seed]
raw = DELIVERY.read_bytes()
assert sha(raw) == DELIVERY_SHA, 'DELIVERY digest differs'
dl = json.loads(raw)
assert dl['seed'] == seed
formal = dl['artefacts']['formal_index']['sha256']
ck_want = dl['artefacts']['final_checkpoint']['sha256']
ckpt = None
for line in (REC / 'STEP1_142_RAW.txt').read_bytes().splitlines():
    if line.startswith(b'{"completed_epochs"') and (sha(line) == ck_want or sha(line + b'\n') == ck_want):
        doc = json.loads(line)
        assert doc['seed'] == seed
        ckpt = doc['sha256']
assert ckpt and re.fullmatch('[0-9a-f]{64}', ckpt), 'final checkpoint bytes not found'

C06 = 'aee1b31ce302ddc9c10437ce6e2028226b23d8bddcd9ef9f66db9e3504f3056f'
F06 = '0010142df508811959bb2d0f31118ce3bbcdfcd62e6c643bd2a23e0ef51aff95'
ENTRY = [(f"'{C06}'", f"'{ckpt}'"),
         (f"formal.sha256=='{F06}'", f"formal.sha256=='{formal}'"),
         ("'production requires the registered 20261006 formal ledger and checkpoint'",
          f"'production requires the registered {seed} formal ledger and checkpoint'")]
TABLE = {
    'candidate_01/scoring_entries.py': ENTRY,
    'score_mask_01/scoring_entries.py': ENTRY,
    'candidate_01/preconditions.py': [('binding = dict(seed=20261006,', f'binding = dict(seed={seed},')],
    'candidate_01/access_io.py': [("ROOT = Path('/home/thsxw/cl812_s06_rehearsal_01')", f"ROOT = Path('/home/thsxw/cl812_s{nn}_rehearsal_01')"),
                                  ("require(unlock.get('seed') == 20261006, 'wrong unlock seed')", f"require(unlock.get('seed') == {seed}, 'wrong unlock seed')")],
    'candidate_01/rehearse.py': [(f"FORMAL_SHA = '{F06}'", f"FORMAL_SHA = '{formal}'"),
                                 ('binding = dict(seed=20261006,', f'binding = dict(seed={seed},')],
}
if seed == 20261007:
    # The wrong-seed mutation must stay a seed other than the bundle's own; 20261006 is the other registered seed.
    TABLE['candidate_01/verify_pair.py'] = [("('binding.seed',20261007)", "('binding.seed',20261006)")]

src = json.loads((REC / 'BUNDLE_SOURCES_06.json').read_bytes())
members = {}
for name, row in sorted(src.items()):
    p = Path(row['source']) if row['source'] else REC / 'generated_06' / name.split('/', 1)[1]
    b = p.read_bytes()
    assert sha(b) == row['expected'], name
    members[name] = b
assert len(members) == sum(n.startswith("candidate_01/") for n in src) + 2 == 34  # r2: the 06 manifest holds 32 members (r1 assumed 33); plus 2 score_mask_01 files

out = {}
log = []
diff = []
for name, b in members.items():
    new = b
    for old, rep in TABLE.get(name, []):
        n = new.count(old.encode())
        assert n == 1, (name, old, n)
        new = new.replace(old.encode(), rep.encode())
        log.append(dict(file=name, old=old, new=rep, count=n))
    out[name] = new
    if new != b:
        diff += difflib.unified_diff(b.decode().splitlines(True), new.decode().splitlines(True),
                                     'seed06/' + name, f'seed{nn}/' + name, n=0)
    if name.endswith('.py'):
        compile(new, name, 'exec')
cand = {n.split('/', 1)[1]: sha(b) for n, b in out.items() if n.startswith('candidate_01/')}
manifest = json.dumps(cand, sort_keys=True).encode()
out['candidate_01/candidate_manifest.json'] = manifest

bdir = REC / f'bundle_s{nn}'
bdir.mkdir()
for name, b in out.items():
    p = bdir / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.open('xb').write(b)
(bdir / 'P1_DIFF_vs_06.diff').open('x', encoding='utf-8', newline='\n').write(''.join(diff))

root = f'/home/thsxw/cl812_s{nn}_rehearsal_01'
arch = io.BytesIO()
with tarfile.open(fileobj=arch, mode='w') as t:
    for name, b in sorted(out.items()):
        e = tarfile.TarInfo(name)
        e.size = len(b)
        t.addfile(e, io.BytesIO(b))
packed = gzip.compress(arch.getvalue(), compresslevel=2, mtime=0)
token = base64.b64encode(packed).decode().replace('/', '_s').replace('+', '_p').rstrip('=')
listing = {n: sha(b) for n, b in sorted(out.items())}
script = f"""set -eu
umask 077
/usr/bin/python3 -ISB - <<'CL1001'
import gzip,tarfile,base64,hashlib,io,json
from pathlib import Path
root=Path({root!r})
s={token!r}.replace('_s','/').replace('_p','+')
data=base64.b64decode(s+'='*(-len(s)%4),validate=True)
assert hashlib.sha256(data).hexdigest()=={sha(packed)!r}
want={json.dumps(listing)!r}
want=json.loads(want)
assert root.is_dir() and not (root/'candidate_01').exists() and not (root/'score_mask_01').exists()
with tarfile.open(fileobj=io.BytesIO(gzip.decompress(data))) as t:
    for item in t:
        p=root/item.name
        assert item.isfile() and item.name in want and root in p.resolve().parents
        p.parent.mkdir(exist_ok=True,parents=True)
        with p.open('xb') as f: f.write(t.extractfile(item).read())
for n,h in want.items():
    assert hashlib.sha256((root/n).read_bytes()).hexdigest()==h,n
print('DEPLOY',root,len(want),hashlib.sha256((root/'candidate_01/candidate_manifest.json').read_bytes()).hexdigest())
CL1001
"""
(bdir / f'deploy_s{nn}_241.sh').open('x', encoding='ascii', newline='\n').write(script)
build = dict(seed=seed, delivery=dict(path=str(DELIVERY), sha256=DELIVERY_SHA), checkpoint_sha256=ckpt,
             formal_sha256=formal, replacements=log, files=listing, archive_sha256=sha(packed),
             candidate_manifest_sha256=sha(manifest), deploy_script_sha256=sha(script.encode()),
             unchanged_with_hits=['candidate_01/run_cl807.py (06 CL807 runner, not imported; hashed only as a constructed-receipt code digest)',
                                  'candidate_01/S03_INPUTS.json (formal_sha256 field not consumed by any bundle module)',
                                  'candidate_01/paired/*, candidate_01/pair_cache/* (06 four-window rehearsal fixture, pair mode only)'])
(bdir / 'BUILD.json').open('x', encoding='utf-8').write(json.dumps(build, indent=1))
print('SEED', seed, 'ckpt', ckpt, 'formal', formal)
for r in log:
    print('REPLACED', r['file'], '|', r['old'][:70], '->', r['new'][:70])
print('FILES', len(out), 'CHANGED', sum(out[n] != members.get(n) for n in out), 'manifest', sha(manifest), 'deploy', sha(script.encode()), 'bytes', len(script))
