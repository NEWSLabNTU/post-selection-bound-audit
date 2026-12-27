"""One read-only connection to 118 through cl820's transport.py (owner's words 12-13 11:20). The wrapper file and its host list are not changed; only the folder of its log is set to my own records."""
import hashlib, importlib.util
from pathlib import Path
D = Path(__file__).resolve().parents[1]
W = D.parents[2] / 'cl820_labdrive_loader/exec/transport.py'
assert hashlib.sha256(W.read_bytes()).hexdigest() == '4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3'
spec = importlib.util.spec_from_file_location('transport', str(W)); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
m.RECORDS = D / 'records'
b = (D / 'scripts/read_118_once_r2.sh').read_bytes().replace(b'\r\n', b'\n')
m.logged('118', ['bash', '-s'], 'READ_118_ONCE_r2.txt', b, ('read_118_once_r2.sh', hashlib.sha256(b).hexdigest()), timeout=240)
