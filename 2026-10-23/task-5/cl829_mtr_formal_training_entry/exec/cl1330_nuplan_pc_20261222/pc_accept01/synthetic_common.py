"""Local synthetic binding only. Load named, unchanged Python definitions without Linux access modules."""
import ast, os, sys
from pathlib import Path
from types import ModuleType
import numpy as np

D = Path(__file__).resolve().parent
MT = D.parent
T5 = MT.parents[2]
SC = MT.parent / 'mtr_scoring_20261212'
CB = SC / 'bundle_s06_r2/candidate_01'
ES = T5 / 'cl100_f3_scorer'
sys.path[:0] = list(map(str, [CB, MT, SC / 'delta', ES]))
from wfledger.storage import json_new
from wfledger.ledger import Ledger

CK = 'a' * 64
SEED = 20261006


def definitions(src, names, **env):
    tree = ast.parse(src.read_bytes(), str(src))
    body = [x for x in tree.body if isinstance(x, (ast.ClassDef, ast.FunctionDef)) and x.name in names]
    assert {x.name for x in body} == set(names)
    module = ModuleType(src.stem)
    vars(module).update(env)
    exec(compile(ast.Module(body=body, type_ignores=[]), str(src), 'exec'), vars(module))
    return module


def bind(fake_index):
    assert 'mtr_binding' not in sys.modules
    b = ModuleType('mtr_binding')
    b.CHECKPOINT, b.FORMAL, b.SEED = CK, fake_index, SEED
    sys.modules['mtr_binding'] = b
    f = definitions(CB / 'f3_inputs.py', ['require', 'six_kept'], np=np)
    sys.modules['f3_inputs'] = f
    sys.modules['preconditions'] = definitions(CB / 'preconditions.py', ['ledger_from'],
                                               Ledger=Ledger, require=f.require)
    sys.modules['scoring_entries'] = definitions(CB / 'scoring_entries.py',
        ['event', 'failure', 'InjectedFailure', 'persist_json'], os=os, Path=Path, json_new=json_new)


def outputs(folder):
    folder.mkdir()
    paths = (folder / 'primary', folder / 'backup')
    for p in paths:
        p.mkdir()
    return paths
