"""seed41.Truth.take of the candidate with a source whose annotations are a set of numpy strings, as np.load or np.unique give them."""
import sys, json
from pathlib import Path
from types import SimpleNamespace as NS
import numpy as np
W = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w')
sys.path[:0] = [str(W / 'next5/code')]
import seed41
from fit29 import items18_k31, statistics_core
names = np.array(['101', '102', '103'])
def truth(sel):
    t = seed41.Truth(NS(doc=dict(science=dict(annotation_absent='empty_set'))), NS(ids=('w1',)), 20261006)
    t.scanned = ['the truth, read']
    t.source = NS(annotations=lambda ids: {'w1': dict(selected=sel, unresolved=0)})
    return t
for label, sel in (('str', set(map(str, names[:2]))), ('numpy strings', set(names[:2])), ('numbers', {101, 102})):
    try:
        t = truth(sel); t.take(); print(label, '-> taken;', '101 found:', '101' in t.selected[0], '| 103 found:', '103' in t.selected[0])
    except Exception as e:
        print(label, '-> refused:', e, '| in the reader', "'101' in selected =", '101' in sel)
