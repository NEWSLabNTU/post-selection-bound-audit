from pathlib import Path
R = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent/records')
t = (R / 'unit20.py').read_text('utf-8')
for a, b in (
 ("without F_product, many states, closing without a verdict. After the third reviewer's unit.py. Usage: unit20.py <code folder> <new folder>\"\"\"",
  "without F_product, many states, closing without a verdict. After the third reviewer's unit.py. unit20.py with real files behind the digests: since\nedit23 close() opens every sealed record it hands over, and without F_product it refuses one step earlier, as nothing_to_close.\nUsage: unit23.py <code folder> <new folder>\"\"\""),
 ("s.folders, s.notes, s.owed = r, S, 0., 0, [root / 'stage_01'], 0, None", "s.folders, s.notes, s.owed = r, S, 0., 0, [r.records(S) / 'stage_01'], 0, None"),
 ("    rec = {k: 'cd' * 32 for k in ('F', 'F_product', 'F_statistics', 'F_acted', 'F_projection', 'F_profile', 'F_endpoint') if product or k != 'F_product'}\n",
  "    r.records(S).mkdir(mode=0o700)\n    s.folders[0].mkdir(mode=0o700)\n"
  "    rec = {k: store41.put(s.folders[0] / k, wire(dict(gate={'pass': False}, document=good)) + k.encode())\n"
  "           for k in ('F', 'F_product', 'F_statistics', 'F_acted', 'F_projection', 'F_profile', 'F_endpoint') if product or k != 'F_product'}\n"),
 ("('acceptance_refused', False))\n\ns, r, rel, out = world('many')", "('nothing_to_close', False))\n\ns, r, rel, out = world('many')"),
):
    assert t.count(a) == 1, (t.count(a), a[:80])
    t = t.replace(a, b)
(R / 'unit23.py').write_text(t, 'utf-8', newline='\n')
