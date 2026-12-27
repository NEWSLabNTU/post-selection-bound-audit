"""After the coordinator's release: write the two release files and the script that places them on 142 and arms the watcher and the chain.  Sends nothing.
Refuses unless the document has the given digest, its receipt ends in RESULT: PASS and names that digest, and the document names the attempt and all six digests
(configuration, launcher, chain program, chain facts, auto-resume program, auto-resume facts).
usage: python -B make_arm.py RELEASE_DOC.md ITS_SHA256 RECEIPT.txt OUT_DIR"""
import hashlib
import json
import sys
from pathlib import Path

N = Path(__file__).resolve().parents[1]
sha = lambda b: hashlib.sha256(b).hexdigest()
of = lambda p: sha((N / p).read_bytes())
doc, want, receipt, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]), Path(sys.argv[4])
raw, rec = doc.read_bytes(), receipt.read_text(encoding='utf-8')
d = {'configuration': of('package/control/MTR_NUPLAN_S20261008_A0002.json'), 'launcher': of('package/control/launch_08_a0002.py'), 'chain program': of('package/prog/chain_mtr08_gpu1.py'),
     'chain facts': of('package/prog/facts/CHAIN_FACTS.json'), 'auto-resume program': of('../mtr0708_autoresume_20261212/tools/auto_resume_142.py'),
     'auto-resume facts': of('package/prog/facts/FACTS_S08_A0002.json')}
NEW = 'cl829-mtr-nuplan-s20261008-a0002'
bad = [] if sha(raw) == want else ['document digest']
if not rec.rstrip().endswith('RESULT: PASS') or want not in rec:
    bad.append('no PASS receipt for these bytes')
text = raw.decode('utf-8')
bad += ['the document does not name the ' + k for k, v in d.items() if v not in text]
if NEW not in text:
    bad.append('the document does not name the attempt')
if bad or out.exists():
    sys.exit('REFUSED: ' + '; '.join(bad or ['the output folder exists']))
out.mkdir(parents=True)
tail = {'release_doc': doc.name, 'release_doc_sha256': want}
files = {'RELEASE_S08_A0002.json': dict(tail, schema='mtr08-gpu1-release-v1', attempt=NEW, config_sha256=d['configuration'], launcher_sha256=d['launcher'], program_sha256=d['chain program'],
                                        facts_sha256=d['chain facts']),
         'RELEASE_RESUME_S08.json': dict(tail, schema='cl1017-21-mtr-resume-release-v1', seed=20261008, program_sha256=d['auto-resume program'], facts_sha256=d['auto-resume facts'])}
L = ['nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader', '# Arms seed 08 attempt a0002: the chain starts the training by itself once seed 07 has finished.',
     'set -euo pipefail', 'umask 077', 'R=/tmp3/thsxw_mtr_formal', 'B=$R/mtr08_gpu1_20261219', 'K=$R/control/cl829-mtr-nuplan-s20261008-gpu1', 'W=$R/mtr0708_resume/package_r1/tools/auto_resume_142.py', 'date -Is',
     'test ! -e $B/state_chain', 'test ! -e $B/state_resume', 'test ! -e $R/runs/%s' % NEW,
     'echo "%s  $B/chain_mtr08_gpu1.py" | sha256sum -c' % d['chain program'], 'echo "%s  $B/facts/CHAIN_FACTS.json" | sha256sum -c' % d['chain facts'],
     'echo "%s  $B/facts/FACTS_S08_A0002.json" | sha256sum -c' % d['auto-resume facts'], 'echo "%s  $W" | sha256sum -c' % d['auto-resume program'],
     'echo "%s  $K/MTR_NUPLAN_S20261008_A0002.json" | sha256sum -c' % d['configuration'], 'echo "%s  $K/launch_08_a0002.py" | sha256sum -c' % d['launcher']]
for name, value in files.items():
    body = json.dumps(value, sort_keys=True) + '\n'
    (out / name).write_bytes(body.encode())
    L += ['test ! -e $K/' + name, "printf '%%s\\n' '%s' > $K/%s" % (body.strip(), name), 'echo "%s  $K/%s" | sha256sum -c' % (sha(body.encode()), name)]
L += ['setsid nohup /usr/bin/python3 -I -S -B $W --facts $B/facts/FACTS_S08_A0002.json --facts-sha256 %s > $B/watch_stdout.txt 2>&1 < /dev/null &' % d['auto-resume facts'],
      'setsid nohup /usr/bin/python3 -I -S -B $B/chain_mtr08_gpu1.py --facts $B/facts/CHAIN_FACTS.json --facts-sha256 %s > $B/chain_stdout.txt 2>&1 < /dev/null &' % d['chain facts'],
      'sleep 12', 'pgrep -af "FACTS_S08_A0002.json|CHAIN_FACTS.json"', 'cat $B/state_resume/watch.log $B/state_chain/chain.log', 'cat $B/watch_stdout.txt $B/chain_stdout.txt', 'date -Is', 'echo ARMED_A0002']
(out / 'arm_01.sh').write_bytes(('\n'.join(L) + '\n').encode())
for p in sorted(out.iterdir()):
    print(sha(p.read_bytes()), p.name)
