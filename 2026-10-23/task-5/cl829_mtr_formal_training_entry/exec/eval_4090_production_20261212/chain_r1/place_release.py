"""After a release of the coordinator: the script that puts the released document and one release file per named job on 118.  The lanes take it from there.
usage: python -B place_release.py RELEASE_DOC ITS_SHA256 RECEIPT OUT_SCRIPT
Refuses unless the document has that digest, its gate receipt names the digest and ends in RESULT: PASS, and the text names at least one job digest of QUEUE_S06.json.
A job whose digest the document does not name is not released.  Sends nothing and starts nothing."""
import base64
import hashlib
import json
import re
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
sha = lambda b: hashlib.sha256(b).hexdigest()


def build(doc, want, receipt):
    data, note = Path(doc).read_bytes(), Path(receipt).read_text(encoding='utf-8')
    if sha(data) != want:
        raise SystemExit('REFUSED: release digest')
    if want not in note or not re.search(r'(?m)^RESULT: PASS\s*$', note) or re.search(r'(?m)^RESULT: (?!PASS)', note):
        raise SystemExit('REFUSED: gate receipt')
    raw = (H / 'QUEUE_S06.json').read_bytes()
    q = json.loads(raw)
    jobs = [(t['name'], lane, v) for t in q['tasks'] for lane, v in t['on'].items() if 'job_sha256' in v and v['job_sha256'].encode() in data]
    if not jobs:
        raise SystemExit('REFUSED: the document names no job of this queue')
    name = re.sub(r'[^A-Za-z0-9_.-]', '_', Path(doc).name)
    folder = jobs[0][2]['release'].rsplit('/', 1)[0]
    b64 = base64.b64encode(data).decode()
    out = ['nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader', 'set -eu', 'umask 077', 'date -Is', "echo '%s  %s' | sha256sum -c" % (sha(raw), q['state'].rsplit('/', 1)[0] + '/QUEUE_S06.json'),
           'mkdir -p ' + folder, 'test ! -e %s/%s' % (folder, name), "base64 -d > %s/%s <<'EOF_DOC'" % (folder, name)] + [b64[i:i + 120] for i in range(0, len(b64), 120)] + ['EOF_DOC', "echo '%s  %s/%s' | sha256sum -c" % (want, folder, name)]
    for task, lane, v in jobs:
        body = json.dumps({'schema': 'cl829-mtr-ledger-release-v1', 'seed': q['seed'], 'job_core_sha256': v['job_core_sha256'], 'release_doc': name, 'release_doc_sha256': want}, sort_keys=True) + '\n'
        out += ['test ! -e ' + v['release'], "cat > %s <<'EOF_REL'" % v['release'], body.rstrip('\n'), 'EOF_REL', "echo '%s  %s' | sha256sum -c" % (sha(body.encode()), v['release'])]
    out += ['sleep 130', 'for x in gpu1 gpu0 cpu; do echo "== $x"; tail -n 4 %s/$x.log | cut -c1-600; done' % q['state'], 'date -Is', 'echo RELEASE_PLACED', '']
    return '\n'.join(out).encode('utf-8'), jobs


if __name__ == '__main__':
    doc, want, receipt, target = sys.argv[1:]
    script, jobs = build(doc, want, receipt)
    with open(target, 'xb') as f:
        f.write(script)
    print(sha(script), target)
    for task, lane, v in jobs:
        print('RELEASES', task, lane, v['job_sha256'])
