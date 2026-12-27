"""run_audited.py after trial 03 on 118: the DenseTNT dry run reads one stored 12-11 ledger (/home/thsxw/dense_x118_20261211, in the
dispatch's READ list); the audit list carried it for dryrun_abd.py only. That one file is added for dryrun_dense.py, nothing else."""
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'code/run_audited.py'; s = p.read_bytes().decode()
a = "    READ += DRY\n"; assert s.count(a) == 1 and "dense_x118_20261211/run/N1_0.sqlite')\n" in s
s = s.replace(a, a + "elif sys.argv[2].endswith('/dryrun_dense.py'):\n    READ += ('/home/thsxw/dense_x118_20261211/run/N1_0.sqlite',)\n"); p.write_bytes(s.encode()); print('ok')
