"""The sealed F_decision of faults_1/plain with the projection's sign turned, in memory: what check_records42.decision() says. Also a record whose residual is damaged, as a control."""
import sys, json
from pathlib import Path
import numpy as np
A = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(A / 'pkg/code')]
import check_records42 as K
d = A / 'faults_1/plain'
rec = lambda n: K.record((d / n).read_bytes())
h, v = rec('F_decision'); print({k: x.tolist()[:6] for k, x in v.items() if k in ('projection', 'residual_N6_mm')}, 'negative', int((v['projection'] < 0).sum()), 'of', int(v['axis'].sum()))
import inspect
src = inspect.getsource(K.verdict); print(src[:2600])
