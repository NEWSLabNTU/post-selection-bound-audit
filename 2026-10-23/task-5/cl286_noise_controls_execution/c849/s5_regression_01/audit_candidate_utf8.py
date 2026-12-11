"""Independent root/member audit, run after candidate tests are frozen."""
from pathlib import Path
import hashlib
import difflib
import json
import subprocess
import sys

D = Path(__file__).resolve().parent
BASE = Path('D:\\Codex\\2026-10-23\\task-5\\cl286_noise_controls_execution')
OLD = BASE / 'amendment04_revision11_candidate'
NEW = BASE / 'amendment04_revision12_candidate'
OUT = D / 'root_review_utf8'
OUT.mkdir(exist_ok=False)
changed_allowed = {'amendment04/cl286_truth.py', 'amendment04/cl286_runtime.py'}
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
rows = []
diffs = []
manifest = []
for line in (OLD / 'CANDIDATE_SHA256SUMS_RELEASE.txt').read_text(encoding='utf-8').splitlines():
    expected, rel = line.split(None, 1)
    rel = rel.strip().replace('\\', '/')
    before, after = OLD / rel, NEW / rel
    observed_old = sha(before)
    observed_new = sha(after) if after.is_file() else None
    ok = observed_old == expected and observed_new is not None and (rel in changed_allowed or observed_new == expected)
    rows.append(dict(path=rel, expected_old=expected, observed_old=observed_old,
                     observed_new=observed_new, permitted_change=rel in changed_allowed, passed=ok))
    if observed_new is not None:
        manifest.append(observed_new + '  ' + rel)
    if observed_new != observed_old and observed_new is not None:
        diffs.extend(difflib.unified_diff(before.read_text(encoding='utf-8').splitlines(True), after.read_text(encoding='utf-8').splitlines(True), 'rev11/'+rel, 'rev12/'+rel))
expected_paths = {r['path'] for r in rows}
actual_paths = {p.relative_to(NEW).as_posix() for folder in ('amendment04', 'amendment04_authority')
                for p in (NEW/folder).rglob('*') if p.is_file() and '__pycache__' not in p.parts}
added = sorted(actual_paths - expected_paths)
extra = [p for p in added if not p.startswith('amendment04/tests/')]
for rel in added:
    manifest.append(sha(NEW/rel)+'  '+rel)
parity = subprocess.run([sys.executable, str(BASE.parent/'cl843_reviewer_candidate_root_parity/candidate_root_parity.py'), str(OLD), str(NEW)], capture_output=True, text=True)
(OUT/'parity.stdout').write_text(parity.stdout, encoding='utf-8')
(OUT/'parity.stderr').write_text(parity.stderr, encoding='utf-8')
missing = [line[8:].replace('\\', '/') for line in parity.stdout.splitlines() if line.startswith('MISSING ')]
changes = [line[8:].replace('\\', '/') for line in parity.stdout.splitlines() if line.startswith('CHANGED ')]
parity_ok = all(p.startswith('s1_audit/') for p in missing) and set(changes)==changed_allowed and not parity.stderr and parity.returncode==(1 if missing else 0)
result = dict(rows=rows, expected_changed=sorted(changed_allowed), observed_changed=changes,
              permitted_missing_audit=missing, added_tests=added, extra_members=extra, parity_rc=parity.returncode,
              passed=all(r['passed'] for r in rows) and not extra and parity_ok)
(OUT/'ROOT_AUDIT.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
(OUT/'CANDIDATE.diff').write_text(''.join(diffs), encoding='utf-8')
(OUT/'CANDIDATE_SHA256SUMS.txt').write_text('\n'.join(manifest)+'\n', encoding='utf-8')
print(json.dumps(result, indent=2))
raise SystemExit(0 if result['passed'] else 1)
