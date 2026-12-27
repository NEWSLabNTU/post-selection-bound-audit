"""Edit 29, after known() met the real bindings and inputs on 2026-12-24 00:1x (label_time): the past times of some windows are off the 0.1 s grid. The Wayformer first
read asks only that frame 20 has the time of its row (native_provider.py:34) and takes frames by their number. So the past is treated as the future since edit 19: counted,
not refused. What catches a shifted or exchanged scene is untouched: the 21 past times and states of the file must be to the bit what the model was fed.
Usage: e29_past.py <folder with code/ and rehearsal/>"""
import sys
from pathlib import Path
Q = Path(sys.argv[1])


def change(name, *pairs):
    p = Q / name
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:70])
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')


change('code/labels41.py',
("    The thirty steps behind the anchor are taken by their number, as there; a time that is off the 0.1 s grid is counted, not refused.\n",
 "    The frames are taken by their number, as there; windows with a time off the 0.1 s grid, before or behind the anchor, are counted, not refused.\n"),
("largest=0., future_off_the_grid=0,", "largest=0., past_off_the_grid=0, future_off_the_grid=0,"),
("            self.paths = paths = set()\n", "            self.paths = paths = set()\n            self.fit['past_off_the_grid'] = 0\n"),
("                need(on_time(ts, 20), 'label_time')\n", "                self.fit['past_off_the_grid'] += not on_time(ts, 20)\n"),
("+ (not on_time(ts, 20)))\n", "+ (not on_time(ts[20:], 0)))\n"))
change('rehearsal/labels_try42.py',
("largest=0., future_off_the_grid=0, read_again=0)", "largest=0., past_off_the_grid=0, future_off_the_grid=0, read_again=0)"),
("    entry_k, _ = labels(folder / 'two_wrong', scenes,", '''    # a scene with a hole in its past: the model was fed that time, the file has it, the Wayformer route scores it
    holed = one(5, lambda s, a: s['metadata'].update(ts=np.where(np.arange(91) > 8, s['metadata']['ts'] + np.float32(.1), s['metadata']['ts']).astype(np.float32)))(scenes)
    with contextlib.redirect_stdout(io.StringIO()):
        inp_h, counts_h = inputs(folder / 'inputs_hole', ds, route, holed)
        o, = ds.process(ds.preprocess(pickle.loads(pickle.dumps(holed[5]))))
    src_h = reader(inp_h, counts_h)
    t = truth(folder / 'run_hole', src_h, labels(folder / 'hole', holed)[0])
    got = outcome(t.take)
    say(not isinstance(got, str) and np.array_equal(np.array(o['center_gt_trajs'][:30, :2], np.float64), got[5]) and (t.source.fit['past_off_the_grid'], t.source.fit['future_off_the_grid'], t.source.fit['to_the_bit']) == (1, 0, 7),
        'a hole of one step in the past, in the input and in the file: given out as by the Wayformer route, counted', got if isinstance(got, str) else t.source.fit)
    t = truth(folder / 'run_hole_not_fed', src, labels(folder / 'hole_not_fed', scenes, holed)[0])
    got = outcome(t.take)
    say(got == 'label_time', 'the same hole in the file alone', got)
    entry_k, _ = labels(folder / 'two_wrong', scenes,'''))
