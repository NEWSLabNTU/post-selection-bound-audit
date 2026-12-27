"""build_s08_r2.py: MOVE_CONF.json also names the folder of the reference shards on 139 and their place on 241 (read by fetch_refs.py); nothing else differs."""
from pathlib import Path
H = Path(__file__).resolve().parent
t = (H / "build_s08.py").read_bytes().decode()
old, new = '"rows_limit_s": LIMIT}, indent=1', '"rows_limit_s": LIMIT,\n                                         "formal139": "/var/tmp/thsxw_mtr_womd08_139_20261212/production/formal", "ref241": R + "/ref_formal"}, indent=1'
assert t.count(old) == 1
(H / "build_s08_r2.py").write_bytes(t.replace(old, new).encode())
