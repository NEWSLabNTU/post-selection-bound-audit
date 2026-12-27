"""Model response table, DenseTNT cell redone on the B ledger (research 11, 2026-12-25; 241 only).

Version b_01: made from resp_dt.py (3665120b..., which read the CL1156 stream /home/thsxw/womd_recv_v1/densetnt through
r9_input.real_stream) with ONE change of input: every DenseTNT stream is the B ledger the first read scored,
/home/thsxw/womd_recv_v1/densetnt_b_cl1308, opened as in sec2/deep_dt_b_02.py (dfe7f157...) b_stream: the B4 close
record file digest and body identity, per seed the close entry (file, manifest, checkpoint), the manifest digest, its
stream / index / footer digests, sizes and source attempt, the window index digest and spans; then the same bound
reader class r9_input.Stream (r9_input 421a4f0a..., primitives dc1d4e3e..., digests checked) with its per-window checks.
Version b_02: b_01 pinned the DenseTNT tree's r9_input (f1f19dbf) while the code directory given, the same one resp_dt.py
used, holds the NDPNet tree's copy 421a4f0a (resp_dt's own run printed it, resp/l241/resp_dt_01_call01.txt); b_01 stopped
at that check before any stream was opened (ssh #12247).  The two copies differ only in Stream.scan's NDPNet-only
actual_prepare option (lines 94, 118-127); Stream.window and the classes used here are the same text.  b_02 pins 421a4f0a,
so that the reader is the one resp_dt.py used and only the input changes.
The guard also refuses the CL1156 stream folder.  Order: coordinator 2026-12-25 evening, schedule item 1
(T5\\cl1329_keyan11\\ORDER_TONGCHOU_SEC4_SCHEDULE_V5_20261225.md): "模型响应表 DenseTNT 格在 B 账本上重做".
Unchanged from resp_dt.py: the computation (response_core.py 536c2e4f...), the outputs, what is printed.

Earlier text of resp_dt.py follows.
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
# B ledger (copied from sec2/deep_dt_b_02.py dfe7f157..., lines 43-58 and 99-102)
SEEDS = ('20261006', '20261007', '20261008')
R9_SHA = '421a4f0aa5c289ec986d30042499175318fc477be4772bec3e84834495271fdb'
PRIM_SHA = 'dc1d4e3e00c6c16630af6f109266d9063ad707f03efe3262d1db48801ecf7bbb'
B_ROOT = '/home/thsxw/womd_recv_v1/densetnt_b_cl1308'
A_ROOT = '/home/thsxw/womd_recv_v1/densetnt'
CLOSE_PATH = '/home/thsxw/womd_recv_v1/DenseTNT_CL1312_AB/DenseTNT-CL1312-B4/0-B4-close'
CLOSE_FILE_SHA = 'c2804f067504e5df5472bc87fc8d2aeed1e9551038a8a0257b1e645f9643aae5'
CLOSE_IDENT = '833462aeed08591729e5c69e9acf24d4f847643a73173f5273595022002e3a44'
WEIGHTS = {'20261006': '3483cbf8639bfbacfd0acde5fe226f5d241a386bb371cdb0ea5c3004bc0a97ce',
           '20261007': '9835d5fcee321f277b0b3d1989c724b3bb51f1bb28b5fc961be7edc52178a156',
           '20261008': '205d819a7d18e8fcd91ff32821af4c37b4dac5b77dd66573f994086072293d0d'}
B1_ATTEMPT = {'20261006': 'DT-B1-CL1307-a01', '20261007': 'DT-B1-CL1322-07-a01', '20261008': 'DT-B1-CL1322-08-a01'}
N, ROWB, NWIN = 3299254, 2933, 5858
SIZE = N * ROWB


class Stop(Exception):
    pass


def need(v, msg):
    if not v:
        raise Stop(msg)


def read_bytes(p):
    with open(p, 'rb') as f:
        return f.read()


def ident(x):
    """profile13.ident of the DT tree (as deep_dt_b_02.py line 89)."""
    return hashlib.sha256(json.dumps(x, ensure_ascii=False, sort_keys=True, allow_nan=False).encode()).hexdigest()


def names(seed):
    p = 'densetnt_' + seed
    return p + '_first30.bin', p + '_windows.jsonl', p + '_manifest.json'


def read_close():
    b = read_bytes(CLOSE_PATH)
    need(sha_bytes(b) == CLOSE_FILE_SHA, 'B4 close file digest')
    x = json.loads(b)
    need(x['step'] == 'B4-close' and x['seed'] == 0, 'B4 close record')
    need(x['hash'] == ident(x['body']) == CLOSE_IDENT, 'B4 close body identity')
    L = x['body']['ledgers']
    need(sorted(L) == list(SEEDS), 'B4 close seeds')
    return L


def b_stream(A, ledgers, seed):
    from pathlib import Path
    e = ledgers[seed]
    f, ix, mf = names(seed)
    need(e['file'] == B_ROOT + '/' + f and e['manifest'] == mf and e['checkpoint'] == WEIGHTS[seed], 'close entry')
    mb = read_bytes(os.path.join(B_ROOT, mf))
    need(sha_bytes(mb) == e['manifest_sha'], 'B manifest digest')
    meta = json.loads(mb)
    need((meta['model'], meta['seed'], meta['file']) == ('densetnt', int(seed), f), 'B manifest identity')
    need(meta['stream_sha256'] == e['payload'] and meta['index_sha256'] == e['index_sha']
         and meta['footer_sha256'] == e['footer_sha'], 'B manifest digests against the close')
    need((meta['bytes'], meta['rows'], meta['windows'], meta['row_bytes']) == (SIZE, N, NWIN, ROWB), 'B sizes')
    need(meta['source']['checkpoint_sha256'] == WEIGHTS[seed] and meta['source']['attempt'] == B1_ATTEMPT[seed],
         'B source anchor')
    path = Path(B_ROOT) / f
    need(path.stat().st_size == SIZE, 'B file size')
    ib = read_bytes(os.path.join(B_ROOT, ix))
    need(sha_bytes(ib) == e['index_sha'], 'B window index digest')
    wins, pos = [], 0
    for line in ib.splitlines():
        z = json.loads(line)
        need(z['start'] == pos, 'B index span')
        wins.append((z['window_id'], z['start'], z['rows'], z['key_sha256'], z['bytes_sha256']))
        pos += z['rows']
    need(len(wins) == NWIN and pos == N, 'B index size')
    return A.Stream('DenseTNT', int(seed), path, WEIGHTS[seed], wins), sha_bytes(mb)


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
                or ap.startswith(DT_T1 + '/') or ap.startswith(NDP_STREAM + '/') or ap.startswith(A_ROOT + '/')
                or (ap.startswith(ROOT + '/') and not ap.startswith(code + '/'))):
            raise PermissionError('guard refused an open')
        if not ap.startswith(allowed):
            opened.append(ap)

    sys.addaudithook(hook)
    for probe in (LABEL_ROOTS[0] + '/__label_probe_does_not_exist__', ROOT + '/restricted/__probe_does_not_exist__',
                  DT_T1 + '/__probe_does_not_exist__', A_ROOT + '/__probe_does_not_exist__'):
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
    need(os.path.dirname(os.path.abspath(A.__file__)) == code, 'reader path')
    need(sha_bytes(read_bytes(A.__file__)) == R9_SHA and sha_bytes(read_bytes(A.r.__file__)) == PRIM_SHA,
         'reader digests')
    need(tuple(str(s) for s in A.SEEDS) == SEEDS, 'seeds')
    ledgers = read_close()
    print('CODE response_core', core_sha, 'resp_dt_b', me, 'r9_input', A.r.digest(type(A.H)(A.__file__)),
          'numpy', np.__version__, 'close', CLOSE_IDENT, flush=True)
    t0 = time.perf_counter()
    menu, ordered = A.roster(A.H / 'inputs/windows.jsonl', A.H / 'inputs/indexes/cache/WINDOWS.jsonl',
                             A.H / 'k31_a.jsonl', True)
    print('ROSTER windows', len(ordered), 'replaceable', sum(1 for m in ordered if m['outside']),
          'seconds', round(time.perf_counter() - t0, 1), flush=True)
    seeds, dups, files = {}, {}, {}
    for seed in A.SEEDS:
        t = time.perf_counter()
        st, pin = b_stream(A, ledgers, str(seed))
        files[str(seed)] = dict(ledger=str(st.path), bytes=os.stat(st.path).st_size, sha256_manifest=pin,
                                close=CLOSE_IDENT, payload=ledgers[str(seed)]['payload'])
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
    except Stop as e:
        # fixed check names written in this file, never a value
        print('STOP', str(e))
        sys.exit(4)
    except Exception as e:
        # no message text (it could carry a number of the outputs): the type and the code positions only
        import traceback
        frames = traceback.extract_tb(e.__traceback__)
        print('ERROR', type(e).__name__, ' < '.join('%s:%d %s' % (os.path.basename(f.filename), f.lineno, f.name)
                                                    for f in reversed(frames[-4:])))
        sys.exit(1)
