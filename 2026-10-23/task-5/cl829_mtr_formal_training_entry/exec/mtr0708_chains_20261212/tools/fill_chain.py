"""Write the bound digests into chain_mtr.py.  usage: python -B fill_chain.py"""
import hashlib
from pathlib import Path
H = Path(__file__).resolve().parent
E = H.parent
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
s = (H / 'chain_mtr.py').read_text(encoding='utf-8')
cfg = E.parent / 'nuplan_mig08_acceptance_20261206/configs/r2'
for k, v in (('@LAUNCH08@', sha(E / 'launchers/launch_08_a0001.py')), ('@LAUNCH07@', sha(E / 'launchers/launch_07_a0001.py')),
             ('@CFG08@', sha(cfg / 'MTR_NUPLAN_S20261008_CANDIDATE.json')), ('@CFG07@', sha(cfg / 'MTR_NUPLAN_S20261007_CANDIDATE.json')),
             ('@ACCEPT@', sha(H / 'accept_mig08.py'))):
    assert s.count(k) == 1, k
    s = s.replace(k, v)
out = E / 'package_r1/chain_mtr.py'
out.parent.mkdir(exist_ok=False)
with open(out, 'w', encoding='utf-8', newline='\n') as f:
    f.write(s)
compile(s, 'chain', 'exec')
print(sha(out), 'package_r1/chain_mtr.py')
