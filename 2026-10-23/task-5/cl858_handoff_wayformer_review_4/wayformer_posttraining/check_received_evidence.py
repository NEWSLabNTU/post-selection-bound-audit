"""Check handoff identities and the scope of stored status observations, offline."""
from pathlib import Path
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
handoff = HERE / 'HANDOFF_WAYFORMER_POSTTRAINING.md'
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
assert digest(handoff) == '8b2dd3c716ab385b24a8484874de0785fa50eb293b1fc8064975f1ddc6acf009'
checks = []
for ident, path, expected in re.findall(r'^(C\d+) \| sha \| (.*?) \| ([a-f0-9]{64})$', handoff.read_text(encoding='utf-8'), re.M):
    p = ROOT / path.removeprefix('T5\\').replace('\\', '/')
    observed = digest(p)
    checks.append(dict(id=ident, path=str(p), expected=expected, observed=observed))
    assert observed == expected, ident
assert len(checks) == 4
def event(relative, prefix):
    p = ROOT / relative
    rows = [json.loads(line[len(prefix)+1:]) for line in p.read_text(encoding='utf-8').splitlines() if line.startswith(prefix+' ')]
    assert len(rows) == 1
    return dict(path=str(p), sha256=digest(p), event=rows[0])
training = event('cl471_wayformer_training/remote/ssh142_log/1566_10.2.15.142/stdout.txt', 'CL807_S4_ADMISSION')
t = training['event']
assert (t['state'], t['completed_epochs'], t['lineage_last_epoch']) == ('finished', 150, 150)
assert not t['training_signature_live'] and not t['other_registered_active']
cpu = event('cl807_wayformer_noise_production/records/CL807_S4_CPU_RESTART_PROGRESS_20261202_RAW.txt', 'CL807_S3_CPU_PENDING')
assert cpu['event']['terminal_exit'] is None and cpu['event']['same_parent_matches']
certificate = event('cl807_wayformer_noise_production/records/CL788_SHARED_GPU_READBACK_02_20261202_RAW.txt', 'CL788_SHARED_STATUS')
assert certificate['event']['terminal'] is None
assert certificate['event']['committed_windows'] == 162
result = dict(scope='Stored observations only; not a live query, training acceptance or downstream release',
              handoff_sha256=digest(handoff), bindings=checks, training=training, cpu=cpu,
              certificate=certificate, script_sha256=digest(Path(__file__)), status='PASS')
print(json.dumps(result, indent=2, ensure_ascii=False))
