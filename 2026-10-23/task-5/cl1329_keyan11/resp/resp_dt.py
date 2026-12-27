"""Model response table, DenseTNT reader layer (research 11, 2026-12-25; 241 only).

Order: coordinator 2026-12-25 part 2 ("DenseTNT 在受限账户里算，数值只交主线总表（二），不进台账。逐窗表都留在主机上");
science: main board note c1c9e9c7... sections 2-5.  Made from resp_ndp.py (f3e82e0c..., the NDPNet layer) with these
changes only: the model is DenseTNT (r9_input.real_stream('DenseTNT', seed): /home/thsxw/womd_recv_v1/densetnt, the
manifest, the window index and the stream, read with the same bound reader r9_input.py of the T1 code directory, which
checks each window's span, ordinals, row keys and byte digest, finiteness and top == scores.argmax()); the guard
refuses the DenseTNT T1 root (/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1) and the NDPNet stream instead of DenseTNT
files; NO number derived from the DenseTNT outputs is printed: stdout carries stage names, times, memory, the roster
counts (label- and model-free), the stop or error word and the digests of the files written.  The values stay in
<out> (a 0700 folder on 241): windows_<seed>.tsv (per-window table, stays on the host), dup_groups.json and
summary.json; summary.json reaches the main board (2) only through the owner-only custody route on the PC.
  Top-1 of an action: xy[top] of its ledger row (top = stored first maximum; the J scoring takes the same row,
  cl1084_g/candidate/reader_r2.py lines 141-147).  Whole stored output: xy (6 x 30 x 2) and scores (6) bytes.
  O(i) actions are not passed; their number goes into summary.json.
usage: python -I -B resp_dt.py <T1 code entry dir> <out dir, empty> <response_core sha256>"""
import hashlib
import json
import os
import sys
import time

ROOT = '/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01'
DT_T1 = '/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1'
NDP_STREAM = '/home/thsxw/womd_recv_v1/ndpnet'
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
                or ap.startswith(DT_T1 + '/') or ap.startswith(NDP_STREAM + '/')
                or (ap.startswith(ROOT + '/') and not ap.startswith(code + '/'))):
            raise PermissionError('guard refused an open')
        if not ap.startswith(allowed):
            opened.append(ap)

    sys.addaudithook(hook)
    for probe in (LABEL_ROOTS[0] + '/__label_probe_does_not_exist__', ROOT + '/restricted/__probe_does_not_exist__',
                  DT_T1 + '/__probe_does_not_exist__'):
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
    print('CODE response_core', core_sha, 'resp_dt', me, 'r9_input', A.r.digest(type(A.H)(A.__file__)),
          'numpy', np.__version__, flush=True)
    t0 = time.perf_counter()
    menu, ordered = A.roster(A.H / 'inputs/windows.jsonl', A.H / 'inputs/indexes/cache/WINDOWS.jsonl',
                             A.H / 'k31_a.jsonl', True)
    print('ROSTER windows', len(ordered), 'replaceable', sum(1 for m in ordered if m['outside']),
          'seconds', round(time.perf_counter() - t0, 1), flush=True)
    seeds, dups, files = {}, {}, {}
    for seed in A.SEEDS:
        t = time.perf_counter()
        st, pin = A.real_stream('DenseTNT', seed)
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
        print('SEED', seed, 'done; values only in summary.json; seconds', round(time.perf_counter() - t, 1), 'rss_KiB',
              resource.getrusage(resource.RUSAGE_SELF).ru_maxrss, flush=True)
        seeds[str(seed)].summary_cache = summ
        if sample_equal != sampled:
            print('STOP independent displacement differs')
            return 4
    cx = rc.cross(seeds)
    print('CROSS done; values only in summary.json')
    with open(os.path.join(out, 'dup_groups.json'), 'x', encoding='utf-8') as f:
        f.write(json.dumps(dups, sort_keys=True))
    total = dict(model='DenseTNT', core=core_sha, reader=me, version=rc.VERSION, numpy=np.__version__,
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
        # no message text (it could carry a number of the outputs): the type and the code positions only
        import traceback
        frames = traceback.extract_tb(e.__traceback__)
        print('ERROR', type(e).__name__, ' < '.join('%s:%d %s' % (os.path.basename(f.filename), f.lineno, f.name)
                                                    for f in reversed(frames[-4:])))
        sys.exit(1)
