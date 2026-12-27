"""Second negative tree for precheck_t1_r2 (research 11, PC, 2026-12-22): like the DenseTNT T1 tree, the addendum
is absent from disk AND from FILES.json.  Copies walk/tree_noadd/code to walk/tree_noadd2/code and rewrites only
FILES.json without the addendum entry.  Prints the new FILES.json digest."""
import hashlib, json, shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC, DST = HERE / 'tree_noadd/code', HERE / 'tree_noadd2/code'
ADD = ('tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/governing/'
       'projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md')
assert not DST.exists()
shutil.copytree(SRC, DST)
files = json.loads((DST / 'FILES.json').read_bytes())
assert ADD in files and not (DST / ADD).exists()
del files[ADD]
raw = json.dumps(files, sort_keys=True, separators=(',', ':')).encode()
(DST / 'FILES.json').write_bytes(raw)
print('entries', len(files), 'FILES.json', hashlib.sha256(raw).hexdigest())
