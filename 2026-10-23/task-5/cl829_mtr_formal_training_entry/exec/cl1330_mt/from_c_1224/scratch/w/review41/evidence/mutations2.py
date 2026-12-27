S = 'code/seed41.py'
ACC = "        try:\n            put(r.path('ACCESS', self.seed), wire(dict(\n                seed=self.seed, attempt=1, at=c.clock(), run=doc['run'], release=r.rel.sha, purpose=doc['kind'], labels=doc['labels'],\n                ledgers={k: doc['ledgers'][str(self.seed)][k] for k in ('F', 'C', 'O', 'O_CERT')}, shared_log=doc['access_log'])))\n        except FileExistsError:\n            raise Refused('attempt_consumed')\n"
M = {
 'none': ('nothing', []),
 'late': ('ACCESS written only when the label file has been opened and its first window read', [(S, ACC, ''), (S, "            t = np.array(t, dtype=np.float64)\n", "            if not i:\n" + ''.join('        ' + x + '\n' for x in ACC.splitlines()) + "            t = np.array(t, dtype=np.float64)\n")]),
 'order_any': ('digest of the HOLD and name of the action not compared', [(S, "x['hold'] == sha(data) and x['action'] in allowed and x['by']", "x['by']")]),
 'values': ('mean error of the seed in the state line, and in HANDED and STATE', [(S, "        return dict(release=self.r.rel.sha, seed=self.seed, handed=", "        return dict(mean=float(np.mean(out.errors)), release=self.r.rel.sha, seed=self.seed, handed="),
      (S, "state='handed', seconds", "state='handed', mean=done['mean'], seconds")]),
 'leak': ('a refusal carries the text of any exception', [('code/common41.py', "category=str(e) if isinstance(e, Refused) else 'none'", "category=str(e)")]),
 'table_06': ('the correction table of 06 for every seed', [(S, "ledger41.table(src.files, doc['tables'][str(seed)], seed)", "ledger41.table(src.files, doc['tables']['20261006'], 20261006)")]),
 'cuts_stage': ('the history cuts over the whole stage list', [('code/ledger41.py', "history_tertile_cuts(r[3] for r in rows)", "history_tertile_cuts(r for r in stage)")]),
 'alive_off': ('two processes of one seed are not kept apart', [(S, "        alive = c.lock(c.Run(rel).admin / ('ALIVE_%d' % seed), 'seed_is_running')\n", "")]),
}
# the same three with the repaired rehearsal
H, D = 'rehearsal/hooks41.py', 'rehearsal/run41.py'
FIX = [(H, "                f.write(str(path) + '\\n')\n", "                s = [k for k, v in self.doc['labels']['seeds'].items() if str(path) in [e['path'] for e in v.values()]][0]\n"
            "                f.write('%s %s\\n' % (path, (Path(self.doc['root']) / 'admin' / ('ACCESS_%s.jsonl' % s)).exists()))\n"),
       (D, "(len(labels), len(set(labels)), sorted(ran)),\n", "(len(labels), len({x for x in labels if x.endswith(' True')}), sorted(ran)),\n"),
       (D, "changes nothing' % seed, p.poll(), None)", "changes nothing' % seed, (p.poll(), sum(b'order taken' in q.read_bytes() for q in (root / 'admin').glob(seed + '_*.out'))), (None, 0))")]
for k in ('none', 'late', 'order_any'):
    M['r_' + k] = (M[k][0] + '; repaired rehearsal', M[k][1] + FIX)
