"""CL1175 section 3 item 4: entry r6 = r4 plus an option that compares each zero-amplitude N2 row with the main-ledger row as it is made and stores only rows that differ. Every replacement must match once. Writes code/n0_ledger_r6.py and outputs/R6_DIFF.txt, both new."""
import difflib, hashlib
from pathlib import Path
H = Path(__file__).resolve().parents[1]; src = (H.parent / 'cl1147_118_abd/code/n0_ledger_r4.py').read_bytes(); assert hashlib.sha256(src).hexdigest() == 'b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461'
t = src.decode(); assert '\r' not in t
R = [("     file S0_0.sqlite, key S0, no displacement and no landed table.\n",
      "     file S0_0.sqlite, key S0, no displacement and no landed table.\n\n"
      "r6 supersedes n0_ledger_r4.py (b0364fad) for the gate V arm N2:0 where the disk does not hold a second copy of the ledger. One change:\n"
      "  option --equal-to MAIN.sqlite (arm N2:0 alone): the main-ledger file of the same model, seed, weight and windows, written on the\n"
      "  same host. A row whose top_index, xy30 and scores are byte for byte the main row's is counted, not stored; any other row goes to\n"
      "  table rows as in r4. Table equal(window_id, rows, sha256): number of equal rows and the digest of key, top_index, xy30, scores of\n"
      "  those rows as THIS run computed them, production order, so that the claim can be checked against the main file afterwards.\n"),
     ("    ap.add_argument('--allow-any-checkpoint', action='store_true')\n", "    ap.add_argument('--allow-any-checkpoint', action='store_true')\n    ap.add_argument('--equal-to', type=Path)\n"),
     ("    arms = parse_arms(args.arms)\n", "    arms = parse_arms(args.arms)\n    assert args.equal_to is None or arms == [('N2', 0.0)], '--equal-to is for the arm N2:0 alone'\n"),
     ("    dbs = {}\n    for product, amp in arms:\n",
      "    dbs = {}\n    main = None\n    if args.equal_to:\n        main = sqlite3.connect(f'file:{args.equal_to.resolve().as_posix()}?mode=ro', uri=True)\n"
      "        mm = {k: json.loads(v) for k, v in main.execute('SELECT key, value FROM metadata')}\n"
      "        assert (mm['model'], mm['seed'], mm['checkpoint_sha256'], mm['product'], mm['amplitude'], mm['predictor']) == (args.model, args.seed, checkpoint_hash, 'main', 0.0, args.predictor), 'the main file is of another model, seed or weight'\n"
      "    for product, amp in arms:\n"),
     ("        if product == 'N2':\n            meta['excluded_actions'] = 'O'\n",
      "        if product == 'N2':\n            meta['excluded_actions'] = 'O'\n        if main is not None:\n"
      "            db.execute('CREATE TABLE equal (window_id TEXT PRIMARY KEY,rows INTEGER,sha256 TEXT) WITHOUT ROWID')\n"
      "            meta['equal_to'] = dict(file=str(args.equal_to), entry=mm['n0_sha256'], bytes=args.equal_to.stat().st_size)\n"),
     ("                window_offsets, items = plan(row, product, amp, index[row['scenario_id']])\n",
      "                window_offsets, items = plan(row, product, amp, index[row['scenario_id']])\n"
      "                base = {k: (t, x, s) for k, t, x, s in main.execute('SELECT key, top_index, xy30, scores FROM rows WHERE window_id=?', (row['window_id'],))} if main is not None else {}\n"
      "                same_n, same_h = 0, hashlib.sha256()\n"),
     ("                        db.execute('INSERT INTO rows VALUES (?,?,?,?,?)', (row['window_id'], key, top, xy30.tobytes(), np.asarray(scores, dtype='<f8').tobytes()))\n",
      "                        made = (top, xy30.tobytes(), np.asarray(scores, dtype='<f8').tobytes())\n"
      "                        if base.get(key) == made:\n"
      "                            same_n += 1; same_h.update(f'{key}|{top}|'.encode()); same_h.update(made[1]); same_h.update(made[2])\n"
      "                        else:\n"
      "                            db.execute('INSERT INTO rows VALUES (?,?,?,?,?)', (row['window_id'], key) + made)\n"),
     ("                tc = time.perf_counter()\n                db.commit()\n",
      "                tc = time.perf_counter()\n                if main is not None:\n"
      "                    db.execute('INSERT INTO equal VALUES (?,?,?)', (row['window_id'], same_n, same_h.hexdigest()))\n                db.commit()\n"),
     ("        assert actual == counts[(product, amp)]\n",
      "        equal_n = db.execute('SELECT COALESCE(SUM(rows), 0) FROM equal').fetchone()[0] if main is not None else 0\n        assert actual + equal_n == counts[(product, amp)]\n"),
     ("sqlite_bytes=p.stat().st_size, sha256=sha(p))\n", "sqlite_bytes=p.stat().st_size, sha256=sha(p), **(dict(equal_rows=equal_n) if main is not None else {}))\n"),
     ("Usage: python -B n0_ledger_r4.py ", "Usage: python -B n0_ledger_r6.py ")]
n = t
for a, b in R:
    assert n.count(a) == 1, (n.count(a), a[:80]); n = n.replace(a, b)
compile(n, 'r6', 'exec'); (H / 'code/n0_ledger_r6.py').open('xb').write(n.encode())
d = ''.join(difflib.unified_diff(t.splitlines(True), n.splitlines(True), 'n0_ledger_r4.py', 'n0_ledger_r6.py', n=1)); (H / 'outputs/R6_DIFF.txt').open('xb').write(d.encode())
print('R6', hashlib.sha256(n.encode()).hexdigest(), 'lines added', sum(x.startswith('+') and not x.startswith('+++') for x in d.splitlines()), 'removed', sum(x.startswith('-') and not x.startswith('---') for x in d.splitlines()))
