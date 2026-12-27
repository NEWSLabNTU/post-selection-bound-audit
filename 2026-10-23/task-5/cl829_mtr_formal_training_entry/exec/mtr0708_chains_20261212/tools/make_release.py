"""Turn a 科研（7） release document into the script that places the release file on 142.
Refuses unless the document's CLAIMS receipt ends in RESULT: PASS and records the document's digest, and the document names the
seed, the config digest and the launcher digest of this package.
usage: python -B make_release.py --seed 7|8 --doc PATH --doc-sha256 H --receipt PATH --out remote/place_release_SNN.sh"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

E = Path(__file__).resolve().parents[1]
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
ap = argparse.ArgumentParser()
ap.add_argument('--seed', type=int, choices=(7, 8), required=True)
for k in ('doc', 'doc-sha256', 'receipt', 'out'):
    ap.add_argument('--' + k, required=True)
a = ap.parse_args()
ss = '%02d' % a.seed
cfg = sha(E.parent / ('nuplan_mig08_acceptance_20261206/configs/r2/MTR_NUPLAN_S202610%s_CANDIDATE.json' % ss))
lau = sha(E / ('launchers/launch_%s_a0001.py' % ss))
doc = Path(a.doc).read_text(encoding='utf-8')
rec = Path(a.receipt).read_text(encoding='utf-8', errors='replace')
bad = [n for n, ok in (('document digest', sha(a.doc) == a.doc_sha256), ('receipt PASS', rec.rstrip().splitlines()[-1].strip() == 'RESULT: PASS'),
                       ('receipt records the digest', a.doc_sha256 in rec), ('document names the seed', '202610' + ss in doc),
                       ('document names the config digest', cfg in doc), ('document names the launcher digest', lau in doc)) if not ok]
if bad:
    sys.exit('REFUSED: ' + ', '.join(bad))
o = {'schema': 'cl1017-19-mtr-release-v1', 'seed': 20261000 + a.seed, 'config_sha256': cfg, 'launcher_sha256': lau,
     'release_doc': str(a.doc), 'release_doc_sha256': a.doc_sha256}
d = '/tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s202610' + ss
t = '\n'.join(['nvidia-smi', 'set -eu', 'date -Is', 'D=' + d, 'test ! -e "$D/RELEASE_S%s.json"' % ss, "cat > \"$D/RELEASE_S%s.json.part\" <<'J'" % ss,
               json.dumps(o, sort_keys=True, ensure_ascii=False), 'J', 'mv "$D/RELEASE_S%s.json.part" "$D/RELEASE_S%s.json"' % (ss, ss),
               'sha256sum "$D/RELEASE_S%s.json"' % ss, 'sleep 20', 'tail -n 3 /tmp3/thsxw_mtr_formal/mtr0708_chain/state_%s/chain.log' % ss, 'echo RELEASE_PLACED', ''])
p = Path(a.out)
if p.exists():
    sys.exit('exists')
p.write_bytes(t.encode())
print(sha(p), p)
