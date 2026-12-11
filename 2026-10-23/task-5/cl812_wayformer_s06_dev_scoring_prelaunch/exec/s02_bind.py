from hashlib import sha256
from pathlib import Path

task = Path(__file__).resolve().parents[1]
root = task.parent
name = 'SUPPLEMENT_02_CL812_RESUME_AND_CONNECTION_SCOPE'
bindings = [
    (task / (name + '.md'), '50b716fa26925d3640157becf86042eecca14f6a0d2e85c28a76e15da06db3b9'),
    (root / 'cl131_post_seed2_tools/phase_b/ssh_log.py', 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'),
    (root / 'cl471_wayformer_training/remote/ssh142.py', '03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d'),
]
for path, expected in bindings:
    actual = sha256(path.read_bytes()).hexdigest()
    print(path.name, 'expected', expected, 'observed', actual, flush=True)
    if actual != expected:
        raise SystemExit(1)
receipt = (task / ('CLAIMS_' + name + '.txt')).read_text(encoding='utf-8-sig').splitlines()
print('receipt', receipt[1], 'last', receipt[-1], 'expected bound digest and RESULT: PASS')
if receipt[1] != 'draft sha256 after fill: ' + bindings[0][1] or receipt[-1] != 'RESULT: PASS':
    raise SystemExit(1)
