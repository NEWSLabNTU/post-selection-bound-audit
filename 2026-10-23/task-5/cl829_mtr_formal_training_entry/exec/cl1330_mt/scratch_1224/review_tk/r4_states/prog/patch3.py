from pathlib import Path
def edit(name, pairs):
    p = Path(__file__).with_name(name)
    t = p.read_text(encoding='utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    p.write_text(t, encoding='utf-8', newline='\n')
edit('closing.py', [("for e, n, w, at in s['events'] if e == 'failed' and not (stale", "for e, n, w, at in s['events'] if e == 'failed' and n != 'C' and not (stale")])
edit('compare.py', [
 ("""    return dict(first=word, asks={k: q[k] for k in ('open', 'changed', 'unlogged', 'passed_over', 'differs', 'spare', 'rc', 'state') if k in q}, second""",
  """    flat = lambda v: sorted(v) if isinstance(v, list) else v
    c = h.get('handed') or {}
    return dict(first=word, asks={k: flat(q[k]) for k in ('open', 'changed', 'unlogged', 'passed_over', 'differs', 'spare', 'rc', 'state') if k in q}, second"""),
 ("changed=h.get('changed'), unlogged=h.get('unlogged'), passed_over=h.get('passed_over'),\n                differs=h.get('differs'), spare=h.get('spare'), acceptance",
  "changed=h.get('changed', []), unlogged=h.get('unlogged', []), passed_over=h.get('passed_over', []),\n                differs=sorted(h.get('differs', [])), spare=h.get('spare', 'there or not needed'), acceptance"),
 ("counts=h.get('handed'), new_state", "receipts=c.get('receipts'), failure=c.get('failure'), item12=c.get('item12'), record_error=c.get('record_error'), unrecorded=c.get('unrecorded'), new_state"),
 ("json.dumps(p)[:900], '\\n        two', json.dumps(q)[:900]", "json.dumps(p)[:260], '\\n        two', json.dumps(q)[:260]"),
])
