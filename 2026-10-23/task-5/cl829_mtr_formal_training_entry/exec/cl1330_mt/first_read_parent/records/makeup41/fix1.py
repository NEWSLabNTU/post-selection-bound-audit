from pathlib import Path
p = Path(__file__).resolve().parents[2] / 'rehearsal/makeup41.py'
t = p.read_text('utf-8')
def sub(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
sub("agents([None] and stage['context'], PLACES - 1)", "agents(stage['context'], PLACES - 1)")
sub("        h[0] = m.history['s0_obj_trajs'][0]\n", "        need(not m.history['s0_obj_trajs'][1:].any())\n        h[0] = m.history['s0_obj_trajs'][0]\n")
p.write_text(t, 'utf-8', newline='\n')
print('done')
