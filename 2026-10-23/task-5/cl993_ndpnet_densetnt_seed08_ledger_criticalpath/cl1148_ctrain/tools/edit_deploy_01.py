"""make_deploy.py: the count needs CL1148_SET too."""
from pathlib import Path
p = Path(__file__).resolve().parent / 'make_deploy.py'; s = p.read_text(encoding='utf-8'); a = "MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES='"
assert s.count(a) == 1; p.write_bytes(s.replace(a, "MKL_NUM_THREADS=1 CL1148_SET=trial_{nn} CUDA_VISIBLE_DEVICES='").encode()); print('edited 1')
