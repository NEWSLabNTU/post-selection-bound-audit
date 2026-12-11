"""CL123: element-level differences between saved initial_model_state.pt files (read only; local torch).  For each pair and each tensor that
differs: element count, how many elements differ, the largest absolute difference and the largest distance in float32 units in the last place.
  python -B tools/tensor_diff.py LABEL=FILE LABEL=FILE ...   (every pair is compared)  -> JSON on stdout"""
import hashlib
import itertools
import json
import sys

import torch


def ulp_distance(a, b):
    ia = a.contiguous().view(torch.int32).to(torch.int64)
    ib = b.contiguous().view(torch.int32).to(torch.int64)
    ia = torch.where(ia < 0, -(ia & 0x7FFFFFFF), ia)  # sign-magnitude to a monotone integer line
    ib = torch.where(ib < 0, -(ib & 0x7FFFFFFF), ib)
    return int((ia - ib).abs().max())


def main(argv):
    files = dict(x.split('=', 1) for x in argv)
    states = {k: torch.load(v, map_location='cpu', weights_only=True) for k, v in files.items()}
    out = {'files': {k: hashlib.sha256(open(v, 'rb').read()).hexdigest() for k, v in files.items()}, 'torch': torch.__version__, 'pairs': {}}
    for a, b in itertools.combinations(states, 2):
        rows = {}
        for name, ta in states[a].items():
            tb = states[b][name]
            if ta.dtype != tb.dtype or ta.shape != tb.shape:
                rows[name] = {'shape_or_dtype_differs': [str(ta.dtype), list(ta.shape), str(tb.dtype), list(tb.shape)]}
                continue
            if torch.equal(ta, tb):
                continue
            d = (ta.double() - tb.double()).abs()
            row = {'elements': ta.numel(), 'differing': int((ta != tb).sum()), 'max_abs': float(d.max()), 'dtype': str(ta.dtype)}
            if ta.dtype == torch.float32:
                row['max_ulp'] = ulp_distance(ta, tb)
            rows[name] = row
        out['pairs']['%s vs %s' % (a, b)] = rows
    json.dump(out, sys.stdout, indent=1, sort_keys=True)
    print()


if __name__ == '__main__':
    main(sys.argv[1:])
