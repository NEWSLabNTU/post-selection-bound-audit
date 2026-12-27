"""(r2: window A now ties across the cut; r1 placed the tie near rank 200) PC stand-in test of build_eval_wf_b.py (numpy only; no UniTraj, no server): (a) the proxy returns scalar_argsort's
result unchanged; (b) the line-788 reading flags a tie across the 384th position, separates empty padding, and leaves
other lines alone; (c) access lines: start opens with 'x', a second start refuses, end appends; (d) end_line.py skips
when the builder wrote the end line and writes one otherwise.  usage: python -I -B test_builder_b_pc.py SCRATCH_DIR"""
import importlib.util, json, subprocess, sys, types
from pathlib import Path
import numpy as np
here = Path(__file__).resolve().parent
code = here.parent / 'code'
sys.path.insert(0, str(here.parents[1] / 'p5_phase_a_cl1014' / 'scripts' / 'p5code_r4b'))
import scalar_argsort
spec = importlib.util.spec_from_file_location('bb', code / 'build_eval_wf_b.py'); b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
scratch = Path(sys.argv[1]); scratch.mkdir(parents=True, exist_ok=False)
ok = []
def check(name, cond):
    ok.append(bool(cond)); print('CHECK', name, 'PASS' if cond else 'FAIL')
base = types.ModuleType('fake_base'); base.np = np
calls, ties = b.install_scalar_argsort(base)
# a function whose argsort call sits on line 788 / 624 of a synthetic file
src788 = '\n' * 787 + 'def f(x):\n    return np.argsort(x, axis=-1)\n'
g788 = {'np': base.np}; exec(compile('\n' * 786 + 'def f(x):\n    return np.argsort(x, axis=-1)\n', 'fake', 'exec'), g788)
g624 = {'np': base.np}; exec(compile('\n' * 622 + 'def f(x):\n    return np.argsort(x, axis=-1)\n', 'fake', 'exec'), g624)
gbad = {'np': base.np}; exec(compile('\n' * 99 + 'def f(x):\n    return np.argsort(x, axis=-1)\n', 'fake', 'exec'), gbad)
rng = np.random.default_rng(5)
# window A: 400 columns, tie across the cut (values 384th and 385th equal, non-empty)
d = np.arange(400, dtype=float); d[380:390] = 380.0; d = rng.permutation(d)[None, :]   # r2: ranks 380-389 tie, straddling the cut
b.CURRENT['key'] = 'A'; out = g788['f'](d)
check('a_result_unchanged', np.array_equal(out, scalar_argsort.argsort(d, -1)))
check('b_tie_flagged', ties['A'][0]['tie_at_cut'] and not ties['A'][0]['empty'] and ties['A'][0]['tie_group'] == 10 and ties['A'][0]['tie_kept'] == 4)
# window B: 400 columns, only 300 non-empty -> tie at cut is padding
d = np.full((1, 400), 1e10); d[0, :300] = rng.random(300)
b.CURRENT['key'] = 'B'; g788['f'](d)
check('b_empty_padding', ties['B'][0]['tie_at_cut'] and ties['B'][0]['empty'])
# window C: 200 columns -> no cut
b.CURRENT['key'] = 'C'; g788['f'](rng.random((1, 200)))
check('b_under_cut', ties['C'][0] == {'columns': 200, 'tie_at_cut': False})
# window D: distinct values -> no tie; second call for D does not overwrite
b.CURRENT['key'] = 'D'; g788['f'](rng.random((1, 500))); first = dict(ties['D'][0]); g788['f'](np.zeros((1, 500)))
check('b_no_tie_and_first_call_kept', ties['D'][0] == first and not first['tie_at_cut'])
b.CURRENT['key'] = 'E'; g624['f'](rng.random((1, 50)))
check('b_line624_not_read', 'E' not in ties and calls[624] == 1 and calls[788] == 5)
try:
    gbad['f'](rng.random((1, 5))); check('b_other_line_raises', False)
except RuntimeError:
    check('b_other_line_raises', True)
# access lines
b.ACCESS_LOG = scratch / 'INPUT_PROCESS_ACCESS.jsonl'
b.access_line('start', registered_windows=3, window_manifest_sha256='x', output_scope='s', output_future_field_count=0)
try:
    b.access_line('start', registered_windows=3); check('c_second_start_refused', False)
except FileExistsError:
    check('c_second_start_refused', True)
r = subprocess.run([sys.executable, '-I', '-B', str(code / 'end_line.py'), str(scratch), '3', 'NONE'], capture_output=True, text=True)
rows = [json.loads(l) for l in b.ACCESS_LOG.read_text(encoding='utf-8').splitlines()]
check('d_end_written_on_refusal', len(rows) == 2 and rows[1]['kind'] == 'end' and rows[1]['builder_rc'] == 3 and rows[1]['access_accounting'] == 'build, not a read')
r = subprocess.run([sys.executable, '-I', '-B', str(code / 'end_line.py'), str(scratch), '3', 'NONE'], capture_output=True, text=True)
check('d_skip_when_end_present', 'END_LINE_SKIPPED' in r.stdout and len(b.ACCESS_LOG.read_text(encoding='utf-8').splitlines()) == 2)
print('RESULT', 'PASS' if all(ok) else 'FAIL', '%d/%d' % (sum(ok), len(ok)))
