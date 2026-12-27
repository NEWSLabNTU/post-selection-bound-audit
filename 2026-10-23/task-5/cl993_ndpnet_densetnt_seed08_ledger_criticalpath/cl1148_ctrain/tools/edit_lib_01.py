"""ctrain_lib.py: 'testing', 'validation' and 'truth' count on the data disks only (numpy and torch have a folder named testing); a finished file whose receipt was lost in a break gets one again."""
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'code/ctrain_lib.py'; s = p.read_text(encoding='utf-8')
for a, b in [
 ("EVAL_WORDS = ('evalprep', 'validation', 'testing', 'held_out', 'heldout', 'native_v1', 'truth', 'womd_recv')\n",
  "EVAL_WORDS = ('evalprep', 'held_out', 'heldout', 'native_v1', 'womd_recv')\nEVAL_WORDS_DATA = ('validation', 'testing', 'truth')        # on the data disks; Python packages also have a folder named testing\nDATA_DISKS = ('/mnt/', '/home/thsxw/labdrive_home/')\n"),
 ("    parts = [x.lower() for x in Path(os.path.realpath(path)).parts]\n    return any(w in x for x in parts for w in EVAL_WORDS)\n",
  "    real = os.path.realpath(path); words = EVAL_WORDS + (EVAL_WORDS_DATA if real.startswith(DATA_DISKS) else ())\n    return any(w in real.lower() for w in words)\n"),
 ("    if not (path.exists() and r.exists()):\n        if path.exists():\n            stop(7, f'{path.name} has no receipt')\n        stop(7, f'{path.name} is missing but has a receipt')\n",
  "    if not path.exists():\n        stop(7, f'{path.name} is missing but has a receipt')\n    if not r.exists():                                        # broken off between the rename of a complete file and its receipt\n        save_json(r, dict(sha256=sha(path), note='receipt written on resume'))\n"),
]:
    assert s.count(a) == 1, a; s = s.replace(a, b)
p.write_bytes(s.encode()); print('edited 3')
