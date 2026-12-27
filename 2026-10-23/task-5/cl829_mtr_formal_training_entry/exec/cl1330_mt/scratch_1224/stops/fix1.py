import sys
p = sys.argv[1]
t = open(p, encoding='utf-8').read()
def swap(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
swap("            yield (m, raw, truths47.one('toward_other', m.sid, raw['traj'][0, top], (), np.array(raw['traj'][0, raw['kept_ids'][0]], np.float64), src.cv[i]),\n                   None if src.cv[i] is None else src.cv[i] + 100., side, oside, oarr)\n    for i, item in enumerate(pair.formal((m, raw, y, cv, side, oside, oarr) for m, raw, y, cv, side, oside, oarr in inputs())):\n        m, raw, y, cv, o = item\n",
     "            y = truths47.one('toward_other', m.sid, raw['traj'][0, top], (), np.array(raw['traj'][0, raw['kept_ids'][0]], np.float64), src.cv[i])\n            yield (m, raw, y, None if src.cv[i] is None else src.cv[i] + 100.), side, oside, oarr\n    for i, (m, raw, y, cv, o) in enumerate(pair.formal(inputs())):\n")
open(p, 'w', encoding='utf-8', newline='\n').write(t)
