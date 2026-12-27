"""After the coordinator's release: write the two release files and the script that places them on 142 and arms both watchers.
usage: python -B make_resume_arm.py RELEASE_DOC.md ITS_SHA256 RECEIPT.txt OUT_DIR
Refuses unless the document has that digest, its receipt ends in RESULT: PASS and names the digest, and the document itself names
the program digest and both facts digests.  Sends nothing."""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
R = '/tmp3/thsxw_mtr_formal'
PKG = R + '/mtr0708_resume/package_r1'
doc, want, receipt, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]), Path(sys.argv[4])


def sha(b):
    return hashlib.sha256(b).hexdigest()


raw, rec = doc.read_bytes(), receipt.read_text(encoding='utf-8')
program = sha((HERE / 'tools/auto_resume_142.py').read_bytes())
facts = {n: sha((HERE / ('facts/FACTS_S%s.json' % n)).read_bytes()) for n in ('07', '08')}
if sha(raw) != want:
    sys.exit('REFUSED: release document digest differs')
if not rec.rstrip().endswith('RESULT: PASS') or want not in rec:
    sys.exit('REFUSED: no PASS receipt for these bytes')
missing = [x for x in [program] + list(facts.values()) if x not in raw.decode('utf-8')]
if missing:
    sys.exit('REFUSED: the document does not name %s' % missing)
out.mkdir(parents=True)
lines = ['nvidia-smi --query-gpu=index,uuid,memory.used --format=csv,noheader', 'set -euo pipefail', 'umask 077', 'P=' + PKG]
for n in ('08', '07'):
    body = json.dumps({'schema': 'cl1017-21-mtr-resume-release-v1', 'seed': int('202610' + n), 'program_sha256': program, 'facts_sha256': facts[n],
                       'release_doc': doc.name, 'release_doc_sha256': want}, sort_keys=True)
    (out / ('RELEASE_RESUME_S%s.json' % n)).write_bytes((body + '\n').encode())
    ctrl = '%s/control/cl829-mtr-nuplan-s202610%s' % (R, n)
    lines += ['test ! -e %s/RELEASE_RESUME_S%s.json' % (ctrl, n), "printf '%%s\\n' '%s' > %s/RELEASE_RESUME_S%s.json" % (body, ctrl, n),
              'echo "%s  %s/RELEASE_RESUME_S%s.json" | sha256sum -c' % (sha((body + '\n').encode()), ctrl, n)]
for n in ('08', '07'):
    lines.append('setsid /usr/bin/python3 -I -S -B $P/tools/auto_resume_142.py --facts $P/facts/FACTS_S%s.json --facts-sha256 %s > %s/mtr0708_resume/watch_%s_stdout.txt 2>&1 < /dev/null &' % (n, facts[n], R, n))
lines += ['sleep 5', 'pgrep -af auto_resume_142.py || true', 'tail -n 3 %s/mtr0708_resume/state_0*/watch.log' % R, 'date -Is', 'echo ARMED_RESUME']
(out / 'arm_resume.sh').write_bytes(('\n'.join(lines) + '\n').encode())
for p in sorted(out.iterdir()):
    print(sha(p.read_bytes()), p.name)
