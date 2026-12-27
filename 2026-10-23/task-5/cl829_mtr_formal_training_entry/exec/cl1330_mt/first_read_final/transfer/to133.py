"""One logged connection to 133 with the accepted contact tool (same options, other address) (contact08.deliver); the records go beside this file. The same word rules as the 241 wrapper apply.
Usage: to133.py <tag> <script.sh>"""
import hashlib, importlib.util, sys, types
from pathlib import Path
D = Path(__file__).resolve().parent
L = D.parents[1] / 'link08prod/contact08.py'
b = L.read_bytes()
assert hashlib.sha256(b).hexdigest() == '7a9307045cef25467733b7dd8b07f3741735ff408766d916fde02290aa2c5b33'
s = importlib.util.spec_from_file_location('w', 'D:/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b/ssh_log.py')
w = importlib.util.module_from_spec(s)
s.loader.exec_module(w)
raw = Path(sys.argv[2]).read_bytes()
assert b'\r' not in raw and not w.DENY.findall(raw.decode()) and not w.RM.findall(raw.decode())
(D / 'records').mkdir(exist_ok=True)
m = types.ModuleType('contact08')
m.__file__ = str(D / 'records/contact08.py')            # its records go to this folder
b2 = b.replace(b"thsxw@10.4.42.139", b"thsxw@10.4.42.133")
assert b2 != b
exec(compile(b2, str(L), 'exec'), m.__dict__)
m.deliver(sys.argv[1], 'bash --noprofile --norc -s', raw)
