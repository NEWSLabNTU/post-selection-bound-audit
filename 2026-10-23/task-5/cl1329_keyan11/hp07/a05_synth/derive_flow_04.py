"""PC only. Derive my own copy of research 10's flow.py (synthetic three-seed flow builder).
Reads the original by digest, applies counted replacements, writes flow_k11_01.py beside this file.
Differences from the original, all counted:
  1. sources are read from research 10's folder (argument), outputs are written beside the derived script;
  2. the synthetic folder on 241 is made with mkdtemp and kept (no deletion on the server), its path printed.
usage: python -I -B derive_flow_04.py <T5>
"""
import hashlib, sys
from pathlib import Path

T = Path(sys.argv[1])
D = Path(__file__).resolve().parent
H = lambda b: hashlib.sha256(b).hexdigest()
src = (T / 'cl1329_hp_origin/a05_synth/flow.py').read_bytes()
assert H(src) == '5d963dc2952402fb98c5d38a049d4ffc338b24a646e5f5e0f5d9334e2c580ca1'
bridge = (T / 'cl1329_hp_origin/a05_synth/bridge.src').read_bytes()
assert H(bridge) == 'a2c5c9df9d9de0999ef1bdc0172fff5e99069160b062d9e3277b54ac1c636592'
OLD_TMP = "with tempfile.TemporaryDirectory(dir='/home/thsxw',prefix='HP_SYNTH_ONLY_') as td:\n path=Path(td)\n"
NEW_TMP = "for td in [tempfile.mkdtemp(dir='/home/thsxw',prefix='HP_SYNTH_ONLY_')]:\n path=Path(td);print('kept folder',td,flush=True)\n"
assert bridge.decode().count(OLD_TMP) == 1


def edit(s, a, b):
    assert s.count(a) == 1, a
    return s.replace(a, b)


s = src.decode()
# 02: this replacement comes first, the inserted helper repeats the same text
s = edit(s, "(D/'bridge.src').read_text()", "bridge_text()")
s = edit(s, "D=Path(__file__).resolve().parent\n",
         "D=Path(sys.argv[2]).resolve()\nOUT=Path(__file__).resolve().parent\n"
         "OLD_TMP=%r\nNEW_TMP=%r\n"
         "def bridge_text():\n"
         " t=(D/'bridge.src').read_text()\n"
         " assert t.count(OLD_TMP)==1\n"
         " return t.replace(OLD_TMP,NEW_TMP)\n" % (OLD_TMP, NEW_TMP))
s = edit(s, " with (D/n).open('xb') as f:f.write(raw)", " with (OUT/n).open('xb') as f:f.write(raw)")
# 03: research 10 built under a POSIX python; on this PC pathlib.Path gives backslashes inside the environment table
s = edit(s, "'Path':Path,", "'Path':PurePosixPath,")
s = edit(s, "from pathlib import Path\nimport ast,", "from pathlib import Path, PurePosixPath\nimport ast,")  # 04: anchored on the first line
compile(s, 'flow_k11_02.py', 'exec')
out = D / 'flow_k11_02.py'
with out.open('x', newline='', encoding='utf-8') as f:
    f.write(s)
print('flow_k11_02.py', H(s.encode()), len(s))
