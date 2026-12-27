"""action_ledger.py: segment 2 with the module's R gate (CL1020-31 4.3); waiter.py: later segments, one release may chain them."""
from pathlib import Path
D = Path(__file__).resolve().parents[1] / 'code/p7f'


def patch(name, pairs):
    text = (D / name).read_bytes().decode()
    for old, new in pairs:
        assert text.count(old) == 1, (name, text.count(old), old[:70])
        text = text.replace(old, new)
    (D / name).write_bytes(text.encode())


patch('noise_wf.py', [("COMMON | {'seed', 'workers'}", "COMMON | {'workers'}")])
patch('action_ledger.py', [
 ("""exact action count, a progress line, a reread of every shard, and the comparison of each window's S0 row with segment 1.
That comparison is reported, not gated: the batch a window sits in differs between the two segments.
""" if False else """action count, a progress line, a reread of every shard, and the comparison of each window's S0 row with segment 1.
That comparison is reported, not gated: the batch a window sits in differs between the two segments.
""", """action count, a progress line, a reread of every shard, and the comparison of each window's S0 row with segment 1:
the module's R gate (CL1020-31 section 4.3) on xy of all six modes and all 60 stored steps, plus Top-1.  Above 1e-4 m a
window is investigated and reported; above 1e-3 m, or with any Top-1 change, the ledger is not sealed (FAILED.json).
S0_COMPARISON.json holds the result in either case.
"""),
 ("""BYTES_PER_ACTION = 6 * 60 * 5 * 4 + 6 * 4 + 2
""", """BYTES_PER_ACTION = 6 * 60 * 5 * 4 + 6 * 4 + 2
R_LIMIT, R_INVESTIGATE, MOST = 1e-3, 1e-4, 64


def same(a, b):
    return all(x.tobytes() == y.tobytes() for x, y in zip(a, b))


def investigate(p, index, ledger, model, ref, where, found):
    \"\"\"Is a difference only the batch?  Both batches a window sat in are formed and run again; each must give its own
    stored bytes.  Then S0 alone, repeated 1 to 128 times, shows how the difference depends on the batch size.\"\"\"
    from wfledger import history as H
    maps, agents, lines = H.MAP_FIELDS, H.AGENT_FIELDS, []

    def load(i):
        return H.load_window(p['action_cache'], index['windows'][i])

    for i in found:
        window, row = load(i), ledger.windows[i]
        first, last = row['batches'][0]
        group = [H.build_action(window, a)[0] for a in window.actions[first:last]]
        fields = {f: np.stack([g[f] for g in group]) for f in agents}
        fields.update({f: np.stack([window.maps[f]] * len(group)) for f in maps})
        stored = [x[0] for x in ledger.read_predictions(row)]
        ours = same([x[0] for x in model.forward(fields)], stored)
        at = where[row['key']['recording_id']]
        start = at // 128 * 128
        group = [load(j) for j in range(start, min(start + 128, len(index['windows'])))]
        fields = {f: np.stack([w.s0[f] for w in group]) for f in agents}
        fields.update({f: np.stack([w.maps[f] for w in group]) for f in maps})
        theirs = same([x[at - start] for x in model.forward(fields)], [x[at] for x in ref])
        sweep = []
        for size in (1, 2, 4, 8, 16, 32, 64, 128):
            t, _, top = model.forward({f: np.stack([v] * size) for f, v in {**window.s0, **window.maps}.items()})
            sweep.append(dict(size=size, max_abs_xy_m=float(np.abs(t[..., :2].astype(np.float64) - stored[0][..., :2]).max()),
                              top1_changes=int((top != stored[2]).sum())))
        lines.append(dict(ordinal=i, window_id=row['window_id'], ledger_batch_reproduces=ours, segment_1_batch_reproduces=theirs,
                          batch_is_the_cause=bool(ours and theirs), sweep_against_ledger=sweep))
    return lines
"""),
 ("s0 = dict(windows=0, identical_trajectory=0, identical_probability=0, top1_changes=0, max_abs_xy30_m=0., max_abs_probability=0.)",
  "s0 = dict(windows=0, identical_trajectory=0, identical_probability=0, top1_changes=0, max_abs_xy_m=0., max_abs_xy30_m=0., max_abs_probability=0.)\n    large, changed = {}, []"),
 ("    for row in ledger.windows:                          # every shard", "    for i, row in enumerate(ledger.windows):            # every shard"),
 ("""        s0['top1_changes'] += int(got[2][0] != ref[2][at])
        s0['max_abs_xy30_m'] = max(s0['max_abs_xy30_m'], float(np.abs(got[0][0][:, :30, :2].astype(np.float64) - ref[0][at][:, :30, :2]).max()))
""", """        if got[2][0] != ref[2][at]:
            s0['top1_changes'] += 1
            changed.append(i)
        gap = np.abs(got[0][0][..., :2].astype(np.float64) - ref[0][at][..., :2])
        s0['max_abs_xy30_m'], s0['max_abs_xy_m'] = max(s0['max_abs_xy30_m'], float(gap[:, :30].max())), max(s0['max_abs_xy_m'], float(gap.max()))
        if gap.max() > R_INVESTIGATE:
            large[i] = float(gap.max())
"""),
 ("""    kinds = {}
""", """    look = sorted(set(changed) | set(large), key=lambda i: (i not in changed, -large.get(i, 0.)))
    passed = not changed and s0['max_abs_xy_m'] <= R_LIMIT
    R.dump(out / 'S0_COMPARISON.json', dict(
        gate='R', compared='xy of all six modes, all 60 stored steps, of every S0 row in the ledger; Top-1; probabilities reported',
        limit_m=R_LIMIT, investigate_above_m=R_INVESTIGATE, passed=passed, result=s0, windows_above_investigate=len(large),
        windows_with_top1_change=len(changed), investigated=min(len(look), MOST),
        windows={str(i): dict(max_abs_xy_m=large.get(i), top1_changed=i in changed) for i in look},
        investigation=investigate(p, index, ledger, model, ref, where, look[:MOST])))
    R.need(passed, 'R gate: max xy difference %.3e m, Top-1 changes %d; the ledger is not sealed' % (s0['max_abs_xy_m'], len(changed)))
    kinds = {}
"""),
 ("names = ['START.json', 'HEADER.json', 'ledger/HEADER.json', 'ledger/INDEX.json']", "names = ['START.json', 'HEADER.json', 'S0_COMPARISON.json', 'ledger/HEADER.json', 'ledger/INDEX.json']"),
 ("== {'START.json', 'HEADER.json', 'ledger'}", "== {'START.json', 'HEADER.json', 'S0_COMPARISON.json', 'ledger'}"),
 ("so the seal lists the four top files", "so the seal lists the five top files"),
])
patch('waiter.py', [
 ('"""r2: 241 GPU1 waiter for P7 of one seed (dispatch CL1020-30 item 4; card rule and logging per supplement CL1020-30b).',
  '"""241 GPU1 waiter for the later P7 segments of one seed (segment 2, zero gates, positive sets); r2 plus two changes:\n'
  'a segment may name the seal of an earlier segment of the same release as "SEAL_OF_SEGMENT_n" (filled in here from that\n'
  'segment\'s SEAL.json and written to events.jsonl), and the card rule is awaited again before every segment.\n'
  'Basis: dispatch CL1020-30 item 4; card rule and logging per supplement CL1020-30b.'),
 ("PROGRAMS = {'reference': 'ref_xy30.py'}", "PROGRAMS = {'actions': 'action_ledger.py', 'zero_gates': 'noise_wf.py', 'positive': 'noise_wf.py'}\nLATER = re.compile(r'SEAL_OF_SEGMENT_(\\d+)')"),
 ("""    for p in doc['segments']:
        if not isinstance(p, dict)""", """    for n, p in enumerate(doc['segments']):
        if isinstance(p, dict) and any(isinstance(v, str) and 'SEAL_OF_SEGMENT' in v and not (
                LATER.fullmatch(v) and int(v.rsplit('_', 1)[1]) < n) for v in p.values()):
            return None, 'a segment names the seal of a segment that does not come before it'
        if not isinstance(p, dict)"""),
 ("""    last, beat, held, polls = None, time.monotonic(), 0, 0
    while True:
        ready, state, more = look(cfg)
""", """    released = None

    def wait(first):
        \"\"\"Two readings in a row that hold.  Before a later segment the release must still be the launched one.\"\"\"
        last, beat, held, polls = None, time.monotonic(), 0, 0
        while True:
            ready, state, more = look(cfg)
            if not first:
                ready = bool(ready and more[0]['_sha256'] == released['_sha256'])
"""),
])
# the body of the loop moves one level in
text = (D / 'waiter.py').read_bytes().decode()
a = text.index("        if state != last or time.monotonic() - beat > 3600:")
b = text.index("    doc = more[0]\n    env = dict(")
body = text[a:b]
body = ''.join('    ' + x if x.strip() else x for x in body.splitlines(True))
assert body.count("                break\n") == 1 and body.count("                return 7\n") == 1
body = body.replace("                break\n", "                return more\n").replace("                return 7\n", "                return None\n")
text = text[:a] + body + "\n    more = wait(True)\n    if more is None:\n        return 7\n" + text[b:]
for old, new in (("    doc = more[0]\n    env = dict(", "    doc = released = more[0]\n    env = dict("),
                 ("""    for n, p in enumerate(doc['segments']):
        params = json.dumps(p, sort_keys=True).encode()
""", """    for n, p in enumerate(doc['segments']):
        if n and wait(False) is None:
            (work / 'EXIT.json').write_text(json.dumps(dict(status='test_end', segment=n, time=now())) + '\\n')
            return 7
        filled = {k: sha((Path(doc['segments'][int(LATER.fullmatch(v).group(1))]['output']) / 'SEAL.json').read_bytes())
                  for k, v in p.items() if isinstance(v, str) and LATER.fullmatch(v)}
        p = dict(p, **filled)
        event('segment_start', n=n, segment=p['segment'], output=p['output'], filled=filled)
        params = json.dumps(p, sort_keys=True).encode()
"""),):
    assert text.count(old) == 1, old[:60]
    text = text.replace(old, new)
(D / 'waiter.py').write_bytes(text.encode())
