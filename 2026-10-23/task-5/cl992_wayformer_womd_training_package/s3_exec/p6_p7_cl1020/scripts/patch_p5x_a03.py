from pathlib import Path
p = Path('code/p5x/build_candidates_wf.py'); s = p.read_bytes().decode()
a = "sample['obj_trajs'].shape[0] != max(SLOTS, n) or sample['obj_trajs_mask'][n:].any():"
b = "sample['obj_trajs'].shape[0] != max(SLOTS, len(ids)) or sample['obj_trajs_mask'][n:].any():"
assert s.count(a) == 1
p.write_bytes(s.replace(a, b).encode())
