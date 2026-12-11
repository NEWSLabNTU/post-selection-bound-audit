"""CL999G supplement 01 section 4: dev positive control of the new reader against the existing dev read path.

Window selection (fixed here, before any read): every window of the bound dev cache whose metadata carries an
h5_group, in UTF-8 byte order of the window id.  The same list goes to both paths.
  new path : ho7b_join_reader.LabelReader.dev (bound dev H5 path and digest, check_split, first 30 frames)
  old path : cl131.scoring.H5Truth('dev', ...) (the existing dev reader; check_split in its constructor), get(wid)
For each window: the new traj equals the old traj[:30] in dtype, shape and bytes; the same for the mask.
Also the dev-side structure metadata asked for in supplement 01 section 1: for each of the two fields, the distinct
(full shape, dtype) pairs over the selected windows with their window counts.
Output: OUT_DIR/dev_control_counts.json and the same counts on stdout.  No array value, window id or path is written.
usage: python -I -B dev_control_compare.py CODE_ROOT CACHE_DIR PURPOSE REGISTRATION_PATH REGISTRATION_SHA256 OUT_DIR
       [--standin-binding JSON]   (rehearsal only: a ho7b_join_reader.Binding with a standin_root)
The dev H5 path is never an argument: it is the bound path of the binding in use.
"""

import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def select_windows(cache_build, cache_dir):
    _, rows = cache_build.cache_index(str(cache_dir))
    keys = []
    for wid in sorted(rows, key=lambda s: s.encode('utf-8')):
        meta, _ = cache_build.load_window(str(cache_dir), dict(rows[wid], npz_file=None))
        if meta.get('h5_group'):
            keys.append(wid)
    return keys


def same(a, b):
    return a.dtype == b.dtype and a.shape == b.shape and a.tobytes() == b.tobytes()


def compare(new_traj, new_mask, old_items, frames):
    """old_items: list of (traj, mask) full arrays.  Counts only."""
    counts = {'traj_same': 0, 'traj_diff': 0, 'mask_same': 0, 'mask_diff': 0}
    structure = {'center_gt_trajs': Counter(), 'center_gt_trajs_mask': Counter()}
    for i, (traj, mask) in enumerate(old_items):
        counts['traj_same' if same(new_traj[i], traj[:frames]) else 'traj_diff'] += 1
        counts['mask_same' if same(new_mask[i], mask[:frames]) else 'mask_diff'] += 1
        structure['center_gt_trajs'][(tuple(traj.shape), str(traj.dtype))] += 1
        structure['center_gt_trajs_mask'][(tuple(mask.shape), str(mask.dtype))] += 1
    shapes = {name: [{'shape': list(k[0]), 'dtype': k[1], 'windows': n} for k, n in sorted(c.items())]
              for name, c in structure.items()}
    return counts, shapes


def main(argv):
    args = argv[1:]
    standin = None
    if len(args) == 8 and args[6] == '--standin-binding':
        standin, args = args[7], args[:6]
    if len(args) != 6:
        print('usage: dev_control_compare.py CODE_ROOT CACHE_DIR PURPOSE REGISTRATION_PATH REGISTRATION_SHA256 OUT_DIR')
        return 2
    code_root, cache_dir, purpose, reg_path, reg_sha, out_dir = args
    if not sys.flags.isolated:
        print('refused: run with python -I -B')
        return 2
    sys.path[:0] = [str(Path(code_root).resolve()), str(HERE)]
    import ho7b_join_reader as R
    binding = R.REAL
    if standin is not None:
        spec = json.loads(Path(standin).read_text(encoding='utf-8'))
        binding = R.Binding(**spec)
        if binding.standin_root is None:
            print('refused: a stand-in binding needs a standin_root')
            return 2
    common, cache_build = R._bound_modules()
    from cl131.scoring import H5Truth
    unlock = {'purpose': purpose, 'phrase': 'DEV-UNBLIND:%s:%s' % (purpose, reg_sha),
              'registration_sha256': reg_sha, 'registration_path': reg_path}
    keys = select_windows(cache_build, cache_dir)
    reader = R.LabelReader.dev(binding.dev_h5_path, cache_dir, keys, purpose, unlock, binding=binding)
    with reader:
        new_traj, new_mask = reader.read(keys)
    old = H5Truth('dev', binding.dev_h5_path, cache_dir, purpose=purpose, unlock=unlock)
    try:
        old_items = [old.get(k) for k in keys]
    finally:
        old.f.close()
    counts, shapes = compare(new_traj, new_mask, old_items, R.SCORE_FRAMES)
    body = {'schema': 'cl999g-dev-control-v1', 'selected': len(keys), 'windows_read_new': reader.windows_read,
            **counts, 'structure': shapes, 'h5_digest_seconds': round(reader.timing['h5_digest_seconds'], 3),
            'reader_sha256': R.own_sha256(), 'standin': standin is not None}
    out = Path(out_dir) / 'dev_control_counts.json'
    with out.open('x', encoding='utf-8') as handle:
        json.dump(body, handle, sort_keys=True, separators=(',', ':'))
    print(json.dumps(body, sort_keys=True))
    ok = counts['traj_diff'] == 0 and counts['mask_diff'] == 0 and reader.windows_read == len(keys)
    print('DEV CONTROL', 'SAME' if ok else 'DIFFERENT')
    return 0 if ok else 1


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
