"""CL1180 section 2: entry r5 = r4 plus an option that also keeps frames 31 to 60. Every replacement must match once. Usage: make_r5.py (writes code/n0_ledger_r5.py and outputs/R5_DIFF.txt, both new)"""
import difflib, hashlib
from pathlib import Path
H = Path(__file__).resolve().parents[1]; src = (H.parent / 'cl1147_118_abd/code/n0_ledger_r4.py').read_bytes(); assert hashlib.sha256(src).hexdigest() == 'b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461'
t = src.decode(); assert '\r' not in t
R = [("     file S0_0.sqlite, key S0, no displacement and no landed table.\n",
      "     file S0_0.sqlite, key S0, no displacement and no landed table.\n\n"
      "r5 supersedes n0_ledger_r4.py (b0364fad) for zero-amplitude arms whose gate reads all 60 frames (CL1180). One change:\n"
      "  option --keep-tail: each row's frames 31..60 are kept beside it in table tail(window_id, key, xy BLOB = <f8 [6, 30, 2]);\n"
      "  metadata gains 'tail' and receipt.json 'tail_rows'. Table rows, its columns and every stored byte are as in r4; without the\n"
      "  option the files are those of r4 except for the entry digest.\n"),
     ("    ap.add_argument('--allow-any-checkpoint', action='store_true')\n", "    ap.add_argument('--allow-any-checkpoint', action='store_true')\n    ap.add_argument('--keep-tail', action='store_true')\n"),
     ("        if product == 'N2':\n            meta['excluded_actions'] = 'O'\n",
      "        if product == 'N2':\n            meta['excluded_actions'] = 'O'\n        if args.keep_tail:\n"
      "            db.execute('CREATE TABLE tail (window_id TEXT,key TEXT,xy BLOB,PRIMARY KEY(window_id,key)) WITHOUT ROWID')\n"
      "            meta['tail'] = 'table tail: frames 31..60 of the same row, <f8 [6,30,2]'\n"),
     ("np.asarray(scores, dtype='<f8').tobytes()))\n                        t4 = time.perf_counter()\n",
      "np.asarray(scores, dtype='<f8').tobytes()))\n                        if args.keep_tail:\n"
      "                            db.execute('INSERT INTO tail VALUES (?,?,?)', (row['window_id'], key, np.ascontiguousarray(np.asarray(xy, dtype='<f8')[:, 30:, :]).tobytes()))\n"
      "                        t4 = time.perf_counter()\n"),
     ("        assert landed_rows_n == landed_counts[(product, amp)]\n        db.close()\n",
      "        assert landed_rows_n == landed_counts[(product, amp)]\n        tail_n = db.execute('SELECT COUNT(*) FROM tail').fetchone()[0] if args.keep_tail else None\n"
      "        assert tail_n is None or tail_n == actual\n        db.close()\n"),
     ("sqlite_bytes=p.stat().st_size, sha256=sha(p))\n", "sqlite_bytes=p.stat().st_size, sha256=sha(p), **(dict(tail_rows=tail_n) if args.keep_tail else {}))\n"),
     ("Usage: python -B n0_ledger_r4.py ", "Usage: python -B n0_ledger_r5.py ")]
n = t
for a, b in R:
    assert n.count(a) == 1, a[:60]; n = n.replace(a, b)
compile(n, 'r5', 'exec'); (H / 'code/n0_ledger_r5.py').open('xb').write(n.encode())
d = ''.join(difflib.unified_diff(t.splitlines(True), n.splitlines(True), 'n0_ledger_r4.py', 'n0_ledger_r5.py', n=1)); (H / 'outputs/R5_DIFF.txt').open('xb').write(d.encode())
print(d); print('R5', hashlib.sha256(n.encode()).hexdigest(), 'lines added', sum(x.startswith('+') and not x.startswith('+++') for x in d.splitlines()), 'removed', sum(x.startswith('-') and not x.startswith('---') for x in d.splitlines()))
