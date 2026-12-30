"""Bind the reviewed local Python sources. No data path arguments."""
from pathlib import Path
from hashlib import sha256
import sys
from importlib import import_module

ROOT = Path(__file__).resolve().parents[4]
MODULES = {
18: ["cl1329_keyan11\\range_a04_28d_distance\\history_d1.py","7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281"],
19: ["cl1329_keyan11\\range_a04_28d_distance\\summary_d1.py","98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36"],
20: ["cl1329_keyan11\\range_a04_28e\\counts_e.py","b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb"],
21: ["cl1329_keyan11\\range_a04_28h\\route_h.py","88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44"],
17: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\mtr_projection_h.py","8d1113f0663d6bc5777d701fcc2b4ec96155c4742012dfbfc77f26204f5417b8"],
23: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_29l\\connect_l.py","314e50834aacff8767ba41727ed45f06446906271e0d9f9eaf3397b0e0a927ab"],
}


def link():
    paths = [(ROOT / p, digest) for p,digest in MODULES.values()]
    for p,digest in paths:
        if sha256(p.read_bytes()).hexdigest() != digest:
            raise ValueError('code-digest')
    old = sys.path[:]
    try:
        sys.path[:0] = list(dict.fromkeys(str(p.parent) for p,_ in paths))
        for p,_ in paths:
            module = import_module(p.stem)
            if Path(module.__file__).resolve() != p.resolve():
                raise ValueError('code-location')
        return sys.modules['connect_l']
    finally:
        sys.path[:] = old
