"""Are the two entry folders used in the rehearsal the ones production uses?  first attempt: digests in the configuration seed 08 runs under; resume: digests
in the facts.  Local, read-only.  usage: python -B check_entry_bytes.py"""
import hashlib
import json
from pathlib import Path

RS = Path(__file__).resolve().parents[1]
EXEC = RS.parents[2]
AR = EXEC / 'mtr0708_autoresume_20261212'
cfg = EXEC / 'nuplan_mig08_acceptance_20261206/configs/r2/MTR_NUPLAN_S20261008_CANDIDATE.json'
facts = json.loads((RS / 'facts/FACTS_S08_R3.json').read_bytes())
assert hashlib.sha256(cfg.read_bytes()).hexdigest() == facts['config_sha256']
want = {'entry_bound_142': json.loads(cfg.read_bytes())['fields']['entry_code_sha256']['value'], 'entry_resume': facts['entry_resume_sha256']}
for folder, names in want.items():
    have = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (AR / folder).glob('*.py')}
    print('%s %d files: %s' % (folder, len(names), 'EQUAL' if have == names else 'DIFFERENT %s' % sorted(n for n in set(have) | set(names) if have.get(n) != names.get(n))))
