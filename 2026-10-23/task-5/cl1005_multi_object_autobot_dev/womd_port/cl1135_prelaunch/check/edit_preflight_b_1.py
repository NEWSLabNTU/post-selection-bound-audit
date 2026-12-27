f = 'code/preflight_b.py'
t = open(f, encoding='utf-8', newline='').read()
for old, new in (
    ("def training_scenes(d):\n", "def training_scenes(d, rows, loc):\n"),
    ("    rows, loc, want, ref = [], {}, {}, {}\n", "    want, ref = {}, {}\n"),
    ("    return rows, loc, want, ref, natural\n", "    return want, ref, natural\n"),
    ("if not p.startswith(TRAIN + '/') or", "if not p.startswith('/mnt/evo/thsxw/womd_train/') or"),
    ("    rows, loc, want, ref, natural = training_scenes(d)\n    kept = {}\n", "    rows, loc, kept = [], {}, {}\n"),
    ("            raise\n        return kept['ds'], kept['lab']\n",
     "            raise\n        # only now: the scan iterates `rows` after this returns, and unpickling before the load would change the state under test\n"
     "        kept['want'], kept['ref'], kept['natural'] = training_scenes(d, rows, loc)\n        return kept['ds'], kept['lab']\n"),
    ("    el = [x for x in got if x[1].all()]\n", "    want, ref, natural = kept.get('want', {}), kept.get('ref', {}), kept.get('natural', -1)\n    el = [x for x in got if x[1].all()]\n"),
    ("native_modules_absent=not any(m in sys.modules for m in native), release_checked",
     "native_code_absent=not any(m in sys.modules for m in native[:5]), native_libraries_loaded_before=[m for m in native[5:] if m in sys.modules], release_checked"),
):
    assert t.count(old) == 1, (t.count(old), old)
    t = t.replace(old, new)
open(f, 'w', encoding='utf-8', newline='').write(t)
import ast
ast.parse(t)
print('edited, parses')
