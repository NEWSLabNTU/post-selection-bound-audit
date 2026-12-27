"""make_seed_r2.py from make_seed.py: the evaluation config keeps its seed_policy list (it names all three seeds); only the three identity fields change."""
from pathlib import Path
H = Path(__file__).resolve().parent
s = (H / 'make_seed.py').read_bytes().decode('utf-8')
for a, b in (("    def put(rel, text):\n        for old in (", "    def put(rel, text, keep=0):\n        if keep != text.count(SEED7):\n            sys.exit('REFUSED: %s names the seed 07 %d times' % (rel, text.count(SEED7)))\n        for old in ("),
             ("for old in (SEED7, RUN7,", "for old in (RUN7,"),
             ("swap(source(*OTHER['eval']), [(SEED7, seed, 3)], 'eval'))", "swap(source(*OTHER['eval']), [('\"value\": ' + SEED7, '\"value\": ' + seed, 2), ('\"PYTHONHASHSEED\": \"' + SEED7, '\"PYTHONHASHSEED\": \"' + seed, 1)], 'eval'), keep=1)"),
             ("python -B make_seed.py CHECKPOINT", "python -B make_seed_r2.py CHECKPOINT")):
    assert s.count(a) == 1, a
    s = s.replace(a, b)
with open(H / 'make_seed_r2.py', 'xb') as f:
    f.write(s.encode('utf-8'))
