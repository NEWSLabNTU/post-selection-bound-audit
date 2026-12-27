"""Diagnostic only (synthetic): print the raw first line of the in-memory run on the base synthetic files.
usage (from T5): python -I -B cl1329_keyan11/dense_t1_sum/diag_sum_01.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import synthetic_sum as t
rc, so = t.run(t.BLOBS)
print('rc', rc, 'first bytes', so[:120])
