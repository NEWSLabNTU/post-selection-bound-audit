from pathlib import Path
code = Path(__file__).resolve().parents[2] / 'code/ledger41.py'
test = Path(__file__).with_name('check_ledger41.py')
def sub(p, a, b):
    t = p.read_text('utf-8')
    assert t.count(a) == 1, (a, t.count(a))
    p.write_text(t.replace(a, b), 'utf-8', newline='\n')
sub(code, "RULES = dict(last_two_valid=lambda xy, seen: cl247_core.cv_pred(xy, seen), latest", "RULES = dict(last_two_valid=cl247_core.cv_pred, latest")
sub(code, "need(cand.dtype == np.bool_ and cand.shape[1:] == (21,) and len(cand) >= len(outs), 'history_shape')",
    "need(not outs or cand.dtype == np.bool_ and cand.shape[1:] == (21,) and len(cand) >= len(outs), 'history_shape')")
sub(code, "not kept: all of them together take several hundred MB.", "not kept: 3,150,786 of them take about 0.3 GB.")
sub(test, "lists('history stored as float64',", """v = fx.varied_inputs(d, root / 'lists/no_candidate_array', npzs={1: changed(cand_obj_trajs_mask=lambda x: np.zeros(0))})
equal('histories: no candidate, whatever empty array is stored', len(ready(v).history), 4)
lists('candidate masks stored as float64', 'history_shape', True, npzs={3: changed(cand_obj_trajs_mask=lambda x: x.astype(float))})
lists('history stored as float64',""")
print('four places changed')
