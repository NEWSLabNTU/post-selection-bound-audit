"""diag118_07.sh from diag118_06.sh: torch_cluster 1.6.3 gives its search a ninth argument (leave out a point's own index); my replacement takes it."""
from pathlib import Path
S = Path(__file__).resolve().parents[1] / 'scripts'; t = (S / 'diag118_06.sh').read_text(encoding='utf-8')
for a, b in (('num_workers=1, batch_size=None):', 'num_workers=1, batch_size=None, ignore_same_index=False):'),
             ("    n = hit.sum(1);", "    if ignore_same_index: hit &= ~torch.eye(len(y2), len(x2), dtype=torch.bool)\n    n = hit.sum(1);"),
             ('max_num_neighbors, num_workers, batch_size)\n', 'max_num_neighbors, num_workers, batch_size, ignore_same_index)\n'),
             ("print('torch_cluster',", "import inspect; print('signature', inspect.signature(native)); print('torch_cluster',")):
    assert t.count(a) == 1, a; t = t.replace(a, b)
(S / 'diag118_07.sh').write_bytes(t.encode()); print('written')
