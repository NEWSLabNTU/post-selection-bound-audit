"""H4: the held-out build refuses before anything is opened.  Runs on the PC, where none of the held-out paths exists: a program that went
past the check would die on a missing file instead of printing REFUSED.  usage: python -B test_refusals.py"""
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

H = Path(r'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/mtr_heldout_prep_20261212')
B = Path(__file__).resolve().parents[1] / 'build_inputs_split_r2.py'
sha = lambda b: hashlib.sha256(b).hexdigest()
facts = H / 'pkg/FACTS_heldout.json'
fsha = sha(facts.read_bytes())
man = json.loads(facts.read_text(encoding='utf-8'))['scene_manifest_sha256']
tmp = Path(tempfile.mkdtemp(prefix='mtr_ho_'))
template = json.loads((H / 'pkg/REGISTRATION_heldout_TEMPLATE.json').read_text(encoding='utf-8'))
good = tmp / 'release.md'
good.write_text('synthetic release for the refusal test: scenes %s facts %s\n' % (man, fsha), encoding='utf-8')
other = tmp / 'other.md'
other.write_text('a document that names nothing\n', encoding='utf-8')


def run(name, **change):
    reg = dict(template, recorded='test', release=str(good), release_sha256=sha(good.read_bytes()))
    reg.update(change)
    p = tmp / (name + '.json')
    p.write_text(json.dumps(reg), encoding='utf-8')
    out = tmp / ('out_' + name)
    r = subprocess.run([sys.executable, '-B', str(B), '--facts', str(facts), '--facts-sha256', fsha, '--registration', str(p), '--registration-sha256', sha(p.read_bytes()),
                        '--select', 'all', '--out', str(out)], capture_output=True, text=True)
    return r.returncode, (r.stderr.strip().splitlines() or [''])[-1][:140], out.exists()


CASES = {'no_release': dict(release=None, release_sha256=None), 'release_digest': dict(release_sha256='0' * 64), 'wrong_split': dict(split='dev'), 'dev_event': dict(event='MTR nuPlan development input build, not a read'),
         'release_names_nothing': dict(release=str(other), release_sha256=sha(other.read_bytes())), 'other_facts': dict(facts_sha256='0' * 64)}
ok = 0
for n, c in CASES.items():
    rc, last, made = run(n, **c)
    good_case = rc == 1 and last.startswith('REFUSED') and not made
    ok += good_case
    print('CASE', n, 'rc', rc, last, 'out_made', made, 'OK' if good_case else 'BAD')
rc, last, made = run('valid')
passed = rc != 0 and not last.startswith('REFUSED') and not made
print('CONTROL valid release goes past the check and stops at the first missing file: rc', rc, last, 'OK' if passed else 'BAD')
print('REFUSALS', 'PASS' if ok == len(CASES) and passed else 'FAIL', '%d/%d' % (ok, len(CASES)))
sys.exit(0 if ok == len(CASES) and passed else 1)
