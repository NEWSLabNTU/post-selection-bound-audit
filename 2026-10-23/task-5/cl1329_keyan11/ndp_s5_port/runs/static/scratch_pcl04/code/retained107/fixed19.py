"""Inside E9 only. All coordinates below are local metres. No refit inside cross."""
import numpy as np
from math import fsum,hypot
from .k6_method18 import Response

def check(v):
    if not v: raise ValueError('K6 identity/numeric mismatch')

def same(a,b):
    check(np.shape(a)==np.shape(b) and np.allclose(a,b,rtol=0,atol=1e-6)
          and np.isfinite(a).all() and np.isfinite(b).all())
