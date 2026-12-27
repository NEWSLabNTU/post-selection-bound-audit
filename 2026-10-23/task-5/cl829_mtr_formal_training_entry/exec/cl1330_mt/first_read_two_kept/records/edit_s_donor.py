"""The change of 2026-12-24 22:43 (owner: store the S_donor column), made in the copies of first_read_s_donor/code only. Each old text must be there exactly once."""
from pathlib import Path
C = Path(__file__).resolve().parents[1] / 'code'
EDITS = {
    'staged_r11.py': [
        ("S_choice=z.fit.s_choice)",
         "S_choice=z.fit.s_choice,Sdonor_choice=z.fit.donor_choice)   # the latter counts in the menu of the donor window; -1 = none"),
        ("and nothing else. It stands beside the others:",
         "and one array of F_statistics, Sdonor_choice (owner, 2026-12-24 22:42). F_decision stands beside the others:")],
    'check_records42.py': [
        ("['N6-1se', 'M1', 'M2', 'S_choice'],", "['N6-1se', 'M1', 'M2', 'S_choice', 'Sdonor_choice'],"),
        ("                wrong.append(arm + ': arrays')\n",
         "                wrong.append(arm + ': arrays, ' + ', '.join(sorted(set(v) ^ set(allowed) | {k for k, x in v.items() if len(x) != self.n or not np.isfinite(x).all()})))\n"),
        ("        bad.append(who + 'S|F0 and the inputs S chose are not the same decisions')\n",
         "        bad.append(who + 'S|F0 and the inputs S chose are not the same decisions')\n"
         "    j, most = t['Sdonor_choice'], max(r['rows'] - 1 - r['order_rows'] for r, _ in f)     # an index in the menu of the donor window, which no record names\n"
         "    if not np.array_equal(on['Sdonor|F0'], j >= 0) or not np.isin(j, np.arange(-1, most)).all():\n"
         "        bad.append(who + 'Sdonor|F0 and Sdonor_choice are not the same decisions')\n"),
        ("    F_acted       a flag of 0 or 1 per arm and window; the S flags = the inputs S chose, their counts = those the reader took;\n",
         "    F_acted       a flag of 0 or 1 per arm and window; the S flags = the inputs S chose, their counts = those the reader took; the S_donor\n"
         "                  flags = where Sdonor_choice holds an index, which is no larger than the longest menu allows;\n"),
        ("of the projection the donor, companion and raw-ID tables,", "which input S_donor chose where it acted; of the projection the donor, companion and raw-ID tables,")],
    'SHAPES42.txt': [("F_statistics\tarrays\tlist of 15\n", "F_statistics\tarrays\tlist of 16\n")]}
for name, pairs in EDITS.items():
    p = C / name
    t = p.read_bytes().decode('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, a, t.count(a))
        t = t.replace(a, b)
    p.write_bytes(t.encode('utf-8'))
    print(name, len(pairs), 'places')
