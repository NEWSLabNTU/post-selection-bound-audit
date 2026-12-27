"""Full job: the trial it checks against is trial_03. must_fail.py: start check, full table on a limited root, YIELD."""
from pathlib import Path
C = Path(__file__).resolve().parents[1] / 'code'
def sub(name, pairs):
    p = C / name; s = p.read_text(encoding='utf-8')
    for a, b in pairs:
        assert s.count(a) == 1, (name, s.count(a), a); s = s.replace(a, b)
    p.write_bytes(s.encode()); print(name, 'edited', len(pairs))
sub('full_job.sh', [("TRIAL=__TRIAL__;", "TRIAL=trial_03;")])
sub('must_fail.py', [("print('JOB_END must_fail'", """sc = lambda *a: subprocess.run([PY, '-B', str(HERE / 'start_check.py'), 'densetnt', L.SET, *a], capture_output=True, text=True).returncode
say('F1_start_check_same_predictions', sc(), 0); say('F1a_start_check_other_seed', sc('--other-seed'), 1)
say('F2_limited_root_in_a_full_table', snippet('f2', f"import build_table as B\\nL.SET = 'full_v1'; B.load('densetnt', {seed}, [{ROOT!r}])\\n"), 8); say('F2b_same_root_in_a_trial', snippet('f2b', f"import build_table as B\\nB.load('densetnt', {seed}, [{ROOT!r}])\\n"), 0)
(T / 'YIELD').write_text('x'); say('F3_yield_file', snippet('f3', f"L.HOME = Path({str(T)!r}); L.yield_point()\\n"), 3); say('F3b_no_yield_file', snippet('f3b', f"L.HOME = Path({str(T / 'tables')!r}); L.yield_point()\\n"), 0)
print('JOB_END must_fail'""")])
