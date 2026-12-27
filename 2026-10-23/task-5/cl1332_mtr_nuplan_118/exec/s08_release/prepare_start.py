"""From the release of seed 08 to the start script; sends nothing.
usage: prepare_start.py RELEASE_DOC SHA256 RECEIPT NEW_OUT_DIR
Refuses: another digest, a job digest that is not in the document, a receipt without PASS on its last line or without the digest; a start script that differs from the
rehearsed one in more than the release digest and what follows from it."""
import difflib
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
X = Path(__file__).resolve().parents[1]
T5 = X.parents[1]
sha = lambda b: hashlib.sha256(b).hexdigest()
doc, want, receipt, out = Path(sys.argv[1]).resolve(), sys.argv[2], Path(sys.argv[3]).resolve(), Path(sys.argv[4]).resolve()
raw = doc.read_bytes()
if sha(raw) != want:
    sys.exit('REFUSED: the release has digest ' + sha(raw))
c = json.loads((X / 's08_seed/config_s08.json').read_text(encoding='utf-8'))
for k in ('prod_formal_s08', 'prod_certificate_s08'):
    if c['jobs'][k]['sha256'].encode() not in raw:
        sys.exit('REFUSED: the release does not name ' + k)
note = receipt.read_text(encoding='utf-8')
if want not in note or note.rstrip().splitlines()[-1] != 'RESULT: PASS':
    sys.exit('REFUSED: receipt')
out.mkdir()
c.update(release_doc=doc.relative_to(T5).as_posix(), release_doc_sha256=want, release_receipt=receipt.relative_to(T5).as_posix())
(out / 'config_s08_release.json').write_bytes((json.dumps(c, indent=1) + '\n').encode())
r = subprocess.run([sys.executable, '-B', str(X / 'kit08/make_set_r3.py'), str(out / 'config_s08_release.json'), str(out / 'set')], capture_output=True, text=True)
if r.returncode:
    sys.exit('REFUSED by make_set: ' + (r.stderr or r.stdout)[-400:])
R = X / 'kit08/scratch/real08_release'
old, new = ((p / 'set/start/START_PROD_S08.sh').read_text(encoding='utf-8') for p in (R, out))
used = json.loads((R / 'config_test.json').read_text(encoding='utf-8'))['release_doc_sha256']
diff = [x for x in difflib.unified_diff(old.splitlines(), new.splitlines(), n=0, lineterm='') if x[:1] in '+-' and x[:3] not in ('+++', '---')]
rest = [x for x in diff if want not in x and used not in x and not re.match(r"^[+-]echo '[0-9a-f]{64}  release/prod_(formal|certificate)_s08\.json' \| sha256sum -c --quiet$", x)]
print('lines that differ from the rehearsed start script:', len(diff), '; of these not the release digest:', len(rest))
if rest:
    print('\n'.join(rest)[:1500])
    sys.exit('REFUSED: another start script than the rehearsed one')
print('START', out / 'set/start/START_PROD_S08.sh', sha(new.encode('utf-8')))
