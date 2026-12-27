"""Synthetic-side probe (research 11, 2026-12-22): can the registered main main_candidate_CL1318 be imported on the PC
from the extracted deployed bytes (code241), with the menu28.so stand-in of syn_join_gen.py? (r2: stub ade is a function) Prints the outcome
and, on failure, the exception type and the last frames. Reads code only.
usage (from T5): probe_main_import.py <code folder>"""
import ctypes
import sys
import traceback
from pathlib import Path
from unittest.mock import patch

CODE = Path(sys.argv[1]).resolve()
MAIN = CODE / 'cl436_womd_reader_implementation/k31_cl1027/cl1257_main'


class Lib:
    def __init__(self, path):
        assert Path(path).name == 'menu28.so'
        self.ade = lambda *a: None   # a function object: cl240_core sets argtypes on it


sys.path.insert(0, str(MAIN))
try:
    with patch.object(ctypes, 'CDLL', Lib):
        import main_candidate_CL1318 as m
    print('imported', m.__file__)
    print('private', m.private.__code__.co_firstlineno, 'encode', m.encode.__module__, 'l', m.l.__file__)
except BaseException as e:
    print('FAILED', type(e).__name__, str(e)[:300])
    traceback.print_exc(limit=-6)
