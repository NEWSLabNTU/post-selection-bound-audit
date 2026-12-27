"""r2: the release names job FILE digests (the v6 gate can bind those), not content digests; supersedes make_prod_start.py.  Start script of a production set from the coordinator's release document.
usage: python -B tools/make_prod_start.py SET RELEASE_DOC RELEASE_SHA256 RECEIPT OUT_SCRIPT
Refuses unless the document has that digest, its gate receipt names the digest and ends in RESULT: PASS, and the text names the file digest of
every job of the set.  The script carries the jobs, the release files and the chain, checks every digest on 118 and starts only on an empty card."""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ledger_4090_r2 as L  # noqa: E402

H = Path(__file__).resolve().parent.parent
sha = lambda b: hashlib.sha256(b).hexdigest()


def build(name, doc, want, receipt):
    data, note = Path(doc).read_bytes(), Path(receipt).read_text(encoding='utf-8')
    if sha(data) != want:
        raise SystemExit('REFUSED: release digest')
    if want not in note or not re.search(r'(?m)^RESULT: PASS\s*$', note) or re.search(r'(?m)^RESULT: FAIL', note):
        raise SystemExit('REFUSED: gate receipt')
    chain = (H / 'tools/chain_prod.sh').read_bytes()
    files, card = {'tools/chain_prod.sh': chain, 'jobs/%s/ORDER.txt' % name: (H / 'jobs' / name / 'ORDER.txt').read_bytes()}, None
    for line in files['jobs/%s/ORDER.txt' % name].decode().splitlines():
        job, digest, core = line.split()
        raw = (H / 'jobs' / name / (job + '.json')).read_bytes()
        j = json.loads(raw)
        if sha(raw) != digest or L.core_sha(j) != core:
            raise SystemExit('REFUSED: job digest')
        if digest.encode() not in data:
            raise SystemExit('REFUSED: the release does not name ' + job)
        if card not in (None, j['gpu_uuid']):
            raise SystemExit('REFUSED: the jobs of one set are on different cards')
        card = j['gpu_uuid']
        files['jobs/%s/%s.json' % (name, job)] = raw
        files['release/%s.json' % job] = (json.dumps(dict(schema='cl829-mtr-ledger-release-v1', seed=j['seed'], job_core_sha256=core, release_doc_sha256=want), sort_keys=True, indent=1) + '\n').encode()
    out = ['nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader', 'set -eu', 'P=/home/thsxw/mtr_eval_118_20261212/prod_r1', 'CARD=%s' % card, 'date -Is',
           'APPS=$(nvidia-smi -i $CARD --query-compute-apps=pid --format=csv,noheader)', 'echo "CARD_APPS [$APPS]"', 'test -z "$APPS"', 'test ! -e $P/log/%s' % name,
           'cd $P', 'sha256sum -c --quiet SUMS.sha256 && echo PACKAGE_OK', 'df -BG --output=avail /home/thsxw/labdrive_home $P', 'mkdir -p $P/release $P/log/%s' % name, 'mkdir $P/jobs/%s' % name]
    for i, (rel, b) in enumerate(sorted(files.items())):
        tag = 'EOF_%d' % i
        if ('\n' + tag + '\n').encode() in b or not b.endswith(b'\n'):
            raise SystemExit('REFUSED: file content')
        out += ['test ! -e $P/%s' % rel, "cat > $P/%s <<'%s'" % (rel, tag), b.decode('utf-8').rstrip('\n') if not b.endswith(b'\n\n') else b.decode('utf-8')[:-1], tag, "echo '%s  %s' | sha256sum -c" % (sha(b), rel)]
    out += ['setsid nohup bash $P/tools/chain_prod.sh %s $CARD > $P/log/%s/chain.log 2>&1 < /dev/null &' % (name, name), 'echo "CHAIN_PID $!"', 'sleep 100', 'cat $P/log/%s/chain.log' % name,
            'tail -n 4 $P/log/%s/*.out | cut -c1-500' % name, 'tail -c 600 $P/log/%s/*.err' % name, 'nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader', 'echo START_DONE', '']
    return '\n'.join(out).encode('utf-8')


if __name__ == '__main__':
    name, doc, want, receipt, target = sys.argv[1:]
    script = build(name, doc, want, receipt)
    with open(target, 'xb') as f:
        f.write(script)
    print(sha(script), target)
