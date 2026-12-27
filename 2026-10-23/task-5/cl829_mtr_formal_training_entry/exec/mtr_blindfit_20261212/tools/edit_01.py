"""One-off edit of the unrun builder: obs_driver.py names the two new inputs."""
from pathlib import Path
p = Path(__file__).resolve().parent / 'build_blindfit_mtr.py'
t = p.read_text(encoding='utf-8')
a = "    'tests/obs_driver.py': [(\"ENTRY = 'cl449-blindfit-1.0'\", \"ENTRY = 'cl829-mtr-blindfit-1.0'\")],\n"
b = ("    'tests/obs_driver.py': [(\"ENTRY = 'cl449-blindfit-1.0'\", \"ENTRY = 'cl829-mtr-blindfit-1.0'\"),\n"
     "                            (\"'ledger_index', 'cache_header', 'cache_windows')\", \"'ledger_index', 'cache_index', 'input_list')\"),\n"
     "                            (\"('ledger_dir', 'LEDGER.jsonl'), ('cache_dir', 'HEADER.json'), ('cache_dir', 'WINDOWS.jsonl')):\",\n"
     "                             \"('ledger_dir', 'INDEX.json'), ('cache_dir', 'INDEX.json'), ('input_list', None)):\")],\n")
assert t.count(a) == 1
p.write_bytes(t.replace(a, b).encode('utf-8'))
