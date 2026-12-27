"""decision_try42.py compares with a run of the version before last, whose F_statistics has no column Sdonor_choice: from now on that one record differs as well."""
from pathlib import Path
p = Path(__file__).resolve().parents[2] / 'first_read_s_donor/rehearsal/decision_try42.py'
t = p.read_bytes().decode('utf-8')
a = "check('%d records of the delivered program, all with the same bytes' % seed,"
b = "sorted(set(there) - set(old))), ([], ['F_decision']))"
assert t.count(a) == t.count(b) == 1
t = t.replace(a, "check('%d records of the version before last (r10), all but the one that gained a column with the same bytes' % seed,").replace(b, "sorted(set(there) - set(old))), (['F_statistics'], ['F_decision']))")
p.write_bytes(t.encode('utf-8'))
print('two places')
