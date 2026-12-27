"""Second edit of the same change, after two independent readings (12-24 23:04): the sealed header now says itself what Sdonor_choice counts, since read as an index of the
window's own menu it fits often enough and gives a bound that is too small; and the acceptance no longer tells an act of S_donor that changed nothing as doubtful, for
the column ties it window by window. No number changes. Each old text must be there exactly once."""
from pathlib import Path
C = Path(__file__).resolve().parents[1] / 'code'
OLD, NEW = '-1 = none', '-1 = none; Sdonor_choice = index among the replacements of the donor window (cl259_core.first_donor), in the order of the menu of that window, -1 = none'
EDITS = {
    'staged_r11.py': [
        ("in menu order, -1 = none')", "in menu order, -1 = none; '\n                'Sdonor_choice = index among the replacements of the donor window (cl259_core.first_donor), in the order of the menu of that window, -1 = none')"),
        ("Sdonor_choice=z.fit.donor_choice)   # the latter counts in the menu of the donor window; -1 = none", "Sdonor_choice=z.fit.donor_choice)")],
    'check_records42.py': [
        ("     # an index in the menu of the donor window, which no record names\n", "     # it counts the replacements of the donor window, which no record names\n"),
        ("        if same and k not in ('C|F0', 'S|F0'):                                # these two are tied window by window above\n",
         "        if same and k not in ('C|F0', 'S|F0', 'Sdonor|F0'):                   # these three are tied window by window above\n"),
        ("differ from\n                  C-eval only where they acted. An arm other than S said", "differ from\n                  C-eval only where they acted. An arm other than S and S_donor said"),
        ("is seen for S, and for N6 or M1 alone, but", "is seen for S and S_donor, and for N6 or M1 alone, but")],
    'SHAPES42.txt': [("F_statistics\tarms\ttext total gain against the uncorrected S0, baseline = C-eval; S_choice = index among the replacements in menu order, -1 = none\n",
                      "F_statistics\tarms\ttext total gain against the uncorrected S0, baseline = C-eval; S_choice = index among the replacements in menu order, " + NEW + "\n")]}
for name, pairs in EDITS.items():
    p = C / name
    t = p.read_bytes().decode('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, a, t.count(a))
        t = t.replace(a, b)
    p.write_bytes(t.encode('utf-8'))
    print(name, len(pairs), 'places')
