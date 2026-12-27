"""mut2.py = mut.py for the version rebuilt from the stored edits 10 to 17, with its own list of changes."""
from pathlib import Path
W = Path(__file__).resolve().parent
t = (W / 'mut.py').read_text('utf-8')
for a, b in (("from mutations import M", "from mutations2 import M"), ("at = W / 'm' / name", "at = W / 'm2' / name"), ("W / 'snap/first_read_parent'", "W / 'snap2/first_read_parent'")):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
a = "        changes['rehearsal'] = dict(r, root=str(TOP))\n"
assert t.count(a) == 1
(W / 'mut2.py').write_text(t, 'utf-8', newline='\n')
S = 'code/seed41.py'
acc = """        try:
            put(r.path('ACCESS', self.seed), wire(dict(
                seed=self.seed, attempt=1, at=c.clock(), run=doc['run'], release=r.rel.sha, purpose=doc['kind'], labels=doc['labels'],
                ledgers={k: doc['ledgers'][str(self.seed)][k] for k in ('F', 'C', 'O', 'O_CERT')}, shared_log=doc['access_log'])))
        except FileExistsError:
            raise Refused('attempt_consumed')
"""
body = '''M = {
 'none': ('nothing', []),
 'late': ('ACCESS written only when the label file has been opened and its first window read', [(S, ACC, ''), (S, "            t = np.array(t, dtype=np.float64)\\n", "            if not i:\\n" + ''.join('        ' + x + '\\n' for x in ACC.splitlines()) + "            t = np.array(t, dtype=np.float64)\\n")]),
 'order_any': ('digest of the HOLD and name of the action not compared', [(S, "x['hold'] == sha(data) and x['action'] in allowed and x['by']", "x['by']")]),
 'values': ('mean error of the seed in the state line, and in HANDED and STATE', [(S, "        return dict(release=self.r.rel.sha, seed=self.seed, handed=", "        return dict(mean=float(np.mean(out.errors)), release=self.r.rel.sha, seed=self.seed, handed="),
      (S, "state='handed', seconds", "state='handed', mean=done['mean'], seconds")]),
 'leak': ('a refusal carries the text of any exception', [('code/common41.py', "category=str(e) if isinstance(e, Refused) else 'none'", "category=str(e)")]),
 'table_06': ('the correction table of 06 for every seed', [(S, "ledger41.table(src.files, doc['tables'][str(seed)], seed)", "ledger41.table(src.files, doc['tables']['20261006'], 20261006)")]),
 'cuts_stage': ('the history cuts over the whole stage list', [('code/ledger41.py', "history_tertile_cuts(r[3] for r in rows)", "history_tertile_cuts(r for r in stage)")]),
 'alive_off': ('two processes of one seed are not kept apart', [(S, "        alive = c.lock(c.Run(rel).admin / ('ALIVE_%d' % seed), 'seed_is_running')\\n", "")]),
}
'''
(W / 'mutations2.py').write_text('S = %r\nACC = %r\n' % (S, acc) + body, 'utf-8', newline='\n')
t = (W / 'verify_mut.py').read_text('utf-8').replace('from mutations import M', 'from mutations2 import M').replace("'snap/first", "'snap2/first")
(W / 'verify_mut2.py').write_text(t, 'utf-8', newline='\n')
q = (W / 'queue.sh').read_text('utf-8')
print(q)
(W / 'queue2.sh').write_text(q.replace('mut.py', 'mut2.py').replace('out_', 'out2_'), 'utf-8', newline='\n')
