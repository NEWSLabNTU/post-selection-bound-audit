"""Local evidence replay. Use the four committed fixtures, followed by two contract probes."""
from pathlib import Path
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[3]
base = root / 'cl436_womd_reader_implementation/s12/records/cl875_a_prep'
rev = base.with_name('cl875_a_prep_r2')
doc = (rev / 'DELIVERY_CL436_A_LOCAL_CORRECTION_r2.md').read_text(encoding='utf8')
rows = re.findall(r'^C\d+ \| sha \| (.+?) \| ([0-9a-f]{64})$', doc, re.M)
assert len(rows) == 21
for name, pin in rows:
    assert not re.search(r'truth|真值|sealed|封存|confirmation|judgement|\.\.', name, re.I)
    assert hashlib.sha256((root / name).read_bytes()).hexdigest() == pin, name
print('delivery claim digests verified', len(rows), flush=True)
env = dict(os.environ, PYTHONPATH=os.pathsep.join(map(str, (rev, base, base / 'candidate/dev34'))))
with tempfile.TemporaryDirectory() as tmp:
    runner = Path(tmp) / 'revision_fixtures.py'
    shutil.copyfile(rev / runner.name, runner)
    subprocess.run([sys.executable, '-B', str(runner)], env=env, check=True)
    sys.path[:0] = [str(rev), str(base)]
    import json
    from build_a_release import Inventory
    from a_control import consume_refusal, inspect_root
    fixtures = Path(tmp) / 'fixture_01'
    case = fixtures / 'test_extract_source_to_adapter_and_payload_swap'
    plan = json.loads((case / 'source.json').read_bytes())
    groups = {'cache','stage0','exclusions','original_06','original_07','original_08'}
    plan['inventory'] = [r for r in plan['inventory'] if r['group'] in groups and not r['path'].endswith('group.json')]
    try:
        Inventory(plan)
    except ValueError as exc:
        print('six source groups:', str(exc))
    else:
        print('six source groups: accepted')
    d = fixtures / 'test_refusal_is_not_identity_availability'
    target = Path(tmp) / 'other_root'
    target.mkdir()
    result = consume_refusal(target, inspect_root(target), d / 'early.jsonl', None, lambda x: None)
    print('foreign clean history and unknown registry:', result)
