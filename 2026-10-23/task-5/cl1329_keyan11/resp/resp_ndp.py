"""Model response table, NDPNet reader layer (research 11, 2026-12-25; 241 only).

Order: coordinator 2026-12-25 part 2 ("NDPNet 就是原来那个无标签重复候选检查，改照这件第三、四节出数"); science: main board
note c1c9e9c7... sections 3-5.  The computation is response_core.py (beside this file, digest-checked); this layer only
reads the three NDPNet WOMD evaluation ledgers with the bound reader of the T1 code directory (r9_input.py, as the
label-free duplicate count t1_dup_count_01 did) and passes, per window, the ledger's own action keys.
  Top-1 of an action: xy[top] of its ledger row, top = the stored first maximum of the six scores (r9_input.py line 68
  checks top == scores.argmax()); the J scoring takes the same row (cl1084_g/candidate/reader_r2.py lines 142-147:
  J = 1000 * mean_t ||xy[top] - gt||).  The 30 frames are the ledger's 30 stored (scored) frames.
  Whole stored output: the row's xy (6 x 30 x 2) and scores (6) bytes.
  O(i) actions (the own-slot control) are not passed; their number is reported.
No label: an audit hook refuses any open of the label roots, of a path carrying a truth word, of a restricted path, of
the T1 root outside its code directory and of DenseTNT files; two refusal probes on non-existent label paths must be
refused before the first ledger byte is read.  Writes only into <out>: windows_<seed>.tsv (per-window table, stays on
this host), dup_groups.json (label-free; positions p = (i-1)*L + j) and summary.json.
usage: python -I -B resp_ndp.py <T1 code entry dir> <out dir, empty> <response_core sha256>"""
import hashlib
import json
import os
import sys
import time

ROOT = '/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01'
LABEL_ROOTS = ('/mnt/evo/thsxw/womd_eval', '/home/thsxw/cl436_womd_reader')
WORDS = ('converted', 'truth', 'heldout', 'held_out', 'groundtruth', 'ground_truth')
SAMPLE_EVERY = 100


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def main(code, out, core_sha):
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, 'response_core.py'), 'rb') as f:
        core_raw = f.read()
    if sha_bytes(core_raw) != core_sha:
        print('STOP core digest')
        return 5
    with open(os.path.abspath(__file__), 'rb') as f:
        me = sha_bytes(f.read())
    sys.path.insert(0, here)
    import response_core as rc
    res = rc.selftest()
    for name, ok, info in res:
        print('SELFTEST', 'PASS' if ok else 'FAIL', name, '' if ok else info)
    if not all(ok for _, ok, _ in res):
        print('STOP selftest')
        return 3
    if os.listdir(out):
        print('STOP out not empty')
        return 5
    opened = []
    allowed = (code + '/', sys.prefix + '/', sys.base_prefix + '/', here + '/')

    def hook(event, args):
        if event != 'open' or not args or isinstance(args[0], int):
            return
        ap = os.path.abspath(os.fsdecode(args[0]))
        if ap.startswith(out + '/'):
            return
        low = ap.lower()
        if (ap.startswith(LABEL_ROOTS) or any(w in low for w in WORDS) or 'restricted' in ap or 'C_TRAIN' in ap
                or 'densetnt' in low or (ap.startswith(ROOT + '/') and not ap.startswith(code + '/'))):
            raise PermissionError('guard refused an open')
        if not ap.startswith(allowed):
            opened.append(ap)

    sys.addaudithook(hook)
    for probe in (LABEL_ROOTS[0] + '/__label_probe_does_not_exist__', ROOT + '/restricted/__probe_does_not_exist__'):
        try:
            open(probe, 'rb')
            print('STOP probe accepted', probe)
            return 6
        except PermissionError:
            print('PROBE refused', probe)
        except OSError as e:
            print('STOP probe reached the file system', type(e).__name__)
            return 6
    sys.path.insert(0, code)
    import numpy as np
    import resource
    import r9_input as A
    print('CODE response_core', core_sha, 'resp_ndp', me, 'r9_input', A.r.digest(type(A.H)(A.__file__)),
          'numpy', np.__version__, flush=True)
    t0 = time.perf_counter()
    menu, ordered = A.roster(A.H / 'inputs/windows.jsonl', A.H / 'inputs/indexes/cache/WINDOWS.jsonl',
                             A.H / 'k31_a.jsonl', True)
    print('ROSTER windows', len(ordered), 'replaceable', sum(1 for m in ordered if m['outside']),
          'seconds', round(time.perf_counter() - t0, 1), flush=True)
    seeds, dups, files = {}, {}, {}
    for seed in A.SEEDS:
        t = time.perf_counter()
        st, pin = A.real_stream('NDPNet', seed)
        files[str(seed)] = dict(ledger=str(st.path), bytes=os.stat(st.path).st_size, sha256_manifest=pin)
        S = rc.Seed()
        o_actions = 0
        sampled = sample_equal = 0
        dups[str(seed)] = {}
        with open(os.path.join(out, 'windows_%d.tsv' % seed), 'x', encoding='utf-8') as tsv:
            tsv.write('\t'.join(('window_id', 'n', 'L', 'deletions', 'replacements', 'eq_s0', 'eq_d', 'full_s0',
                                 'full_d', 'effective', 'slot_distinct_min', 'slot_distinct_max', 'invisible',
                                 'max_d_mm', 'max_r_mm', 'max_all_mm', 'dup_groups', 'partition', 'dup_sig')) + '\n')
            for z, m in enumerate(ordered):
                n, L = len(m['slots']) - 1, len(m['outside'])
                rows = st.window(m)
                keep = [x for x in rows if x[0][0] != 'O']
                o_actions += len(rows) - len(keep)
                keys = [x[0] for x in keep]
                top1 = np.stack([x[1][x[3]] for x in keep]).astype(np.float64, copy=False)
                full = [x[1].tobytes() + x[2].tobytes() for x in keep]
                rec, dD, dR, dup = rc.window(keys, top1, full, n, L)
                if z % SAMPLE_EVERY == 0:
                    s0x = next(x for x in keep if x[0][0] == 'S0')
                    s0 = s0x[1][s0x[3]]
                    order = [('D', i, -1) for i in range(1, n + 1)] + [('R', i, j) for i in range(1, n + 1)
                                                                       for j in range(L)]
                    by = {tuple(x[0]): x[1][x[3]] for x in keep}
                    ind = rc.independent_displacement([by[k].tolist() for k in order], s0.tolist())
                    sampled += 1
                    sample_equal += ind == dD + dR
                S.add(m['id'], rec, dD, dR)
                if dup:
                    dups[str(seed)][m['id']] = dup
                ps = rec['per_slot']
                tsv.write('\t'.join(str(v) for v in (
                    m['id'], n, L, rec['deletions'], rec['replacements'], rec['eq_s0'], rec['eq_d'], rec['full_s0'],
                    rec['full_d'], rec['effective'], min(ps) if ps else None, max(ps) if ps else None,
                    rec['invisible'], repr(rec['max_d']), repr(rec['max_r']), repr(rec['max_all']), rec['dup_groups'],
                    rec['partition'], rec['dup_sig'])) + '\n')
        seeds[str(seed)] = S
        summ = S.summary()
        summ.update(o_actions_not_passed=o_actions, independent_displacement=dict(windows=sampled, equal=sample_equal))
        print('SEED', seed, json.dumps(summ, sort_keys=True))
        print('SEED', seed, 'seconds', round(time.perf_counter() - t, 1), 'rss_KiB',
              resource.getrusage(resource.RUSAGE_SELF).ru_maxrss, flush=True)
        seeds[str(seed)].summary_cache = summ
        if sample_equal != sampled:
            print('STOP independent displacement differs')
            return 4
    cx = rc.cross(seeds)
    print('CROSS', json.dumps(cx, sort_keys=True))
    with open(os.path.join(out, 'dup_groups.json'), 'x', encoding='utf-8') as f:
        f.write(json.dumps(dups, sort_keys=True))
    total = dict(model='NDPNet', core=core_sha, reader=me, version=rc.VERSION, numpy=np.__version__,
                 ledgers=files, seeds={k: v.summary_cache for k, v in seeds.items()}, cross=cx,
                 seconds=round(time.perf_counter() - t0, 1))
    with open(os.path.join(out, 'summary.json'), 'x', encoding='utf-8') as f:
        f.write(json.dumps(total, sort_keys=True, indent=1))
    print('OPENED', json.dumps(sorted(set(opened))))
    for name in sorted(os.listdir(out)):
        with open(os.path.join(out, name), 'rb') as f:
            b = f.read()
        print('FILE', name, len(b), sha_bytes(b))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main(os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]), sys.argv[3]))
    except Exception as e:
        import traceback
        print('ERROR', type(e).__name__, str(e)[:200])
        print(' | '.join(traceback.format_exc().splitlines()[-4:])[:800])
        sys.exit(1)
