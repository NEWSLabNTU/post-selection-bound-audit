from pathlib import Path
Q = Path(__file__).resolve().parents[2]
def edit(p, pairs):
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (t.count(a), a)
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')
edit(Q / 'rehearsal/makeup41.py', [
("""def agents(objects, places):
    \"\"\"Zero tracks (as made) and masks with the last history_valid_frames frames.\"\"\"
    seen = np.zeros((places, 21), bool)
    for row, x in zip(seen, objects):
        row[21 - x['history_valid_frames']:] = x['current_valid']
    return np.zeros((places, 21, 39), np.float32), seen
""", """def agents(objects, places, mark):
    \"\"\"Zero tracks (as made), a number per object in column 3 (length, read by no feature), masks with the last history_valid_frames frames.\"\"\"
    x, seen = np.zeros((places, 21, 39), np.float32), np.zeros((places, 21), bool)
    for j, o in enumerate(objects):
        x[j, :, 3] = mark + j
        seen[j, 21 - o['history_valid_frames']:] = o['current_valid']
    return x, seen
"""),
("agents(stage['context'], PLACES - 1)", "agents(stage['context'], PLACES - 1, 1)"),
("agents(stage['outside'], len(outs))", "agents(stage['outside'], len(outs), PLACES)"),
("""    their tracks stay zero, as made. Ranks""", """    their tracks stay zero, as made, except for a number in column 3 that tells the fed inputs apart. Ranks""")])
edit(Q / 'records/makeup41/test1.py', [
("want = lambda name, old, new: [(m['name'], m['dtype'], [new if s == old else s for s in m['shape']])", "want = lambda name, old, new: [(m['name'], m['dtype'], [new if s == old and m['name'][:2] != 'w_' else s for s in m['shape']])"),
("""np.array_equal(h, W.history['s0_obj_trajs'].astype(np.float32)) and""", """np.array_equal(np.delete(h, 3, 2), np.delete(W.history['s0_obj_trajs'].astype(np.float32), 3, 2)) and np.array_equal(h[0], W.history['s0_obj_trajs'][0].astype(np.float32)) and""")])
print('done')
