"""CL1001 P4 part 2 under the 2026-12-07 ruling (bwrap private view): scoring over both full ledgers with
score_mask_01/scoring_entries.py, the request = run/base.json (written by p4_fixture.py fixture) plus
decision {path, sha256} naming the seed's original decision file at its /tmp3 path, as access_gate requires
(packing_gate.py lines 20-22). This process is started inside the bwrap view (records/score_*_241.sh); the entry
subprocess inherits the view. p4_fixture.py, the scoring code, the check scripts and the decision file are unchanged.
The launch receipt has the same shape as p4_fixture.launch.
usage: python -Bu p4_score_r2.py CONFIG.json CONFIG_SHA256 DECISION_PATH DECISION_SHA256"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

from rehearse import ROOT, read, new, stamp_input
from wfledger.storage import file_sha

cfg_path, cfg_sha, decision_path, decision_sha = Path(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]
assert hashlib.sha256(cfg_path.read_bytes()).hexdigest() == cfg_sha, 'config digest differs'
C = json.loads(cfg_path.read_bytes())
run = ROOT / 'pair_01' / 'run'
assert file_sha(decision_path) == decision_sha, 'decision digest differs'
cfg = read(run / 'base.json')
assert 'decision' not in cfg
cfg['decision'] = dict(path=decision_path, sha256=decision_sha)
req = stamp_input(cfg, run, 'score')
request = new(run / 'score.request.json', req)
entry = C['score_entry']
p = subprocess.run([sys.executable, '-B', entry, 'score', request['path'], request['sha256']], capture_output=True)
rec = dict(request=request, mode='score', entry=entry, entry_sha256=file_sha(entry), rc=p.returncode,
           expected_success=True, stdout=p.stdout.decode(), stderr=p.stderr.decode())
new(run / 'score.launch.json', rec)
print('LAUNCH score score expected success True observed rc', p.returncode, flush=True)
if p.returncode != 0:
    raise ValueError('launcher result differs: score: ' + rec['stderr'][-1000:])
print('SCORE_DONE', flush=True)
