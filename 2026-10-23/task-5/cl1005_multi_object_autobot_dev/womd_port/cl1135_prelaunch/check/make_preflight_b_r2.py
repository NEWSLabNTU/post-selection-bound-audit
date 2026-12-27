"""preflight_b_r2.py = preflight_b.py with the scene selection corrected (records/G_DIAG_01.txt) and an empty selection
reported as such.  No check is removed and no expected value changes."""
import ast
import difflib
t0 = t = open('code/preflight_b.py', encoding='utf-8').read()
for old, new in (
    ("                p = os.path.realpath(r.get('converted_file') or '')\n                if not p.startswith('/mnt/evo/thsxw/womd_train/') or",
     "                p = r.get('converted_file') or ''                      # the recorded path; the folder is a link since 12-02\n"
     "                if not p.startswith(TRAIN + '/') or not os.path.realpath(p).startswith(os.path.realpath(TRAIN) + '/') or"),
    ("for s, _, g in el if s in ref] or [float('inf')])\n", "for s, _, g in el if s in ref] or [-1.0])\n"),
    ("    ok('P2_training_scenes', stopped='' if got else why, scenes=len(got),", "    ok('P2_training_scenes', stopped=why, selected=len(rows), some_selected=len(rows) > 0, scenes=len(got),"),
    ("diff_below_1e_3_m=diff < 1e-3)", "diff_below_1e_3_m=0 <= diff < 1e-3)"),
):
    assert t.count(old) == 1, (t.count(old), old)
    t = t.replace(old, new)
ast.parse(t)
open('code/preflight_b_r2.py', 'x', encoding='utf-8', newline='\n').write(t)
open('records/DIFF_preflight_b_r2.txt', 'x', encoding='utf-8', newline='\n').write(''.join(difflib.unified_diff(t0.splitlines(True), t.splitlines(True), 'preflight_b.py', 'preflight_b_r2.py', n=0)))
