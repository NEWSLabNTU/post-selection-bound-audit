from pathlib import Path
f = Path('code/cl1162_rehearsal/rehearse_cl1162.py')
s = f.read_bytes().decode()
for a, b in (("(i.parent / r['file'])", "(i.parent / (r['window_id'] + '.npz'))"),
             ("'pid', 'seconds', 'one_window_per_batch', 'reference', 'same_batches_again', 'forward", "'pid', 'forward"),
             ("if u != v and k[-1] not in MAY_DIFFER and not (k[0]", "if u != v and k[0] != 'seconds' and k[-1] not in MAY_DIFFER and not (k[0]")):
    assert s.count(a) == 1, a
    s = s.replace(a, b)
f.write_bytes(s.encode())
