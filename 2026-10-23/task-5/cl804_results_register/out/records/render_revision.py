"""Prepare a separately named renderer and independent end-to-end test, preserving both originals."""
from pathlib import Path
from hashlib import sha256
import difflib
import json
R = Path(__file__).resolve().parent
O = R.parent
def save(p,b):
    with p.open("xb") as f: f.write(b)
old = (O/"make_tables.py").read_bytes()
def replace(b, old, new):
    assert b.count(old) == 1
    return b.replace(old,new)
updated = replace(old,b'groups[quantity(r)][r["seed"]] = r',
                  b'key_fields = (quantity(r), r["quantity_plain_zh"], r["quantity_plain_en"], r["unit"])\n        groups[key_fields][r["seed"]] = r')
updated = replace(updated,b'directory = output / "tables"', b'directory = output / ("tables_r2" if output == cli_output_root else "tables")')
updated = replace(updated,b'from build_register import ROOT', b'from build_register import OUT as cli_output_root, ROOT')
save(O/"make_tables_r2.py",updated)
save(R/"renderer.diff","".join(difflib.unified_diff(old.decode().splitlines(True),updated.decode().splitlines(True),fromfile="make_tables.py",tofile="make_tables_r2.py")).encode())
checker=(R/"check_delivery.py").read_bytes()
save(R/"check_delivery_r2.py",replace(replace(checker,b'out/"tables"',b'out/"tables_r2"'),b'"delivery_check.json"',b'"delivery_check_r2.json"'))
replay=O/"selftest"/"renderer_replay"
replay.mkdir()
# Keep the validator entry point available to the archived test's CLI case.
save(replay/"validate_register.py",(O/"validate_register.py").read_bytes())
(replay/"fixtures").mkdir()
print("reason: 19 labels per language differed from the registered quantity names in the first tables")
for p in [O/"make_tables_r2.py", R/"check_delivery_r2.py", O/"selftest/acceptance.py"]:
    print(p.name,sha256(p.read_bytes()).hexdigest())

