"""Third version of the unrun double-precision test: the two replacement operators work in blocks of queries (a batch of 128 would need more than
the card's memory in one piece); sums per query are unchanged.  Plan r2 and judge r2 stay.  Refuses to overwrite."""
import hashlib
from pathlib import Path
H = Path(__file__).resolve().parent.parent
sha = lambda b: hashlib.sha256(b).hexdigest()
old = (H / 'tools/diag_float64_r2.py').read_bytes()
t = old.decode('utf-8')
for a, b in (('python -B diag_float64_r2.py JOB', 'python -B diag_float64_r3.py JOB'),
             ('''def pair_weight(query_batch_cnt, key_batch_cnt, index_pair_batch, index_pair, query, key):
    return (query[:, None] * gathered(key_batch_cnt, index_pair_batch, index_pair, key)).sum(-1)


def pair_value(query_batch_cnt, key_batch_cnt, index_pair_batch, index_pair, weight, value):
    return (weight[..., None] * gathered(key_batch_cnt, index_pair_batch, index_pair, value)).sum(1)
''', '''def blocks(index_pair, features):
    """Query ranges whose gathered keys stay below 2^27 numbers (1 GiB)."""
    step = max(1, (1 << 27) // (index_pair.shape[1] * features.shape[1] * features.shape[2]))
    return [slice(s, s + step) for s in range(0, len(index_pair), step)]


def pair_weight(query_batch_cnt, key_batch_cnt, index_pair_batch, index_pair, query, key):
    import torch
    return torch.cat([(query[s][:, None] * gathered(key_batch_cnt, index_pair_batch[s], index_pair[s], key)).sum(-1) for s in blocks(index_pair, key)])


def pair_value(query_batch_cnt, key_batch_cnt, index_pair_batch, index_pair, weight, value):
    import torch
    return torch.cat([(weight[s][..., None] * gathered(key_batch_cnt, index_pair_batch[s], index_pair[s], value)).sum(1) for s in blocks(index_pair, value)])
''')):
    assert t.count(a) == 1
    t = t.replace(a, b)
new = t.encode('utf-8')
run = (H / 'remote/run_diag64_r2.sh').read_text(encoding='utf-8')
assert run.count(old.decode('utf-8').rstrip('\n')) == 1
run = run.replace(old.decode('utf-8').rstrip('\n'), t.rstrip('\n')).replace(sha(old), sha(new)).replace('diag_float64_r2.py', 'diag_float64_r3.py')
for p, b in ((H / 'tools/diag_float64_r3.py', new), (H / 'remote/run_diag64_r3.sh', run.encode('utf-8'))):
    if p.exists():
        raise SystemExit('exists')
    p.write_bytes(b)
    print(sha(b), p.relative_to(H).as_posix())
