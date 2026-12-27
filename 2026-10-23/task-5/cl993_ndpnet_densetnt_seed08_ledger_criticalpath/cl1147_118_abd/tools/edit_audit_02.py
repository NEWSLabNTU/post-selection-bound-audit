"""Edit of my own draft run_audited.py before its first run: the dry run reads more than one start check, so its read folders are added when the script is dryrun_abd.py."""
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'code/run_audited.py'; s = p.read_bytes().decode()
a = "LIBRARY = ("
b = """DRY = ('/home/thsxw/ndp_hours118_20261211/code/', '/home/thsxw/ndp_hours118_20261211/cpu_dryrun/', '/home/thsxw/ndp_hours118_20261211/smoke/',
       '/home/thsxw/ndpnet_womd_prep_20261202/formal_06_07/20261007/', '/home/thsxw/ndpnet_womd_prep_20261202/formal_08/20261008/', '/home/thsxw/dense_x118_20261211/run/N1_0.sqlite')
if sys.argv[2].endswith('/dryrun_abd.py'):
    READ += DRY
"""
assert s.count(a) == 1; p.write_bytes(s.replace(a, b + a).encode()); print('ok')
