"""AutoBot part of the pooled candidate-range bands (follows bandcore.py in one here-document; research 11,
2026-12-23).  The AutoBot WOMD formal read (CL436, task root /home/thsxw/cl436_womd_reader/formal_dev35_evo20).
Reads, each once, under run-root: shared/INDEX_RECEIPT.json (ordered list digest, n, shape and digest of the shared
draw matrix) and, per seed, seed/<s>/SEED_AGGREGATES.json (the stored cells, items_1_8), seed/<s>/INPUT_STATUS.json
(state, n, ordered_ids_sha256), seed/<s>/store_<s>.npz (window_ids_json = the ordered final list, offsets, top1_ade =
each window's per-action Top-1 ADE in ledger order without the order controls; seed_main.py lines 327-332) and
seed/<s>/window_quantities.csv (L_w, n_occ per window, the same order; lines 333-334).  No label: these are the read's
stored per-action errors.  Per window k (its position in the final list, as census.py line 107 compact[w]):
items18.window_row_items18's lines deletions = J[0]-J[1:1+n_occ], D = (J[0]-J[1+n_occ:]).reshape(14, L), then the
registered statistics_core.candidate_alignment(D, deletions, k) (items18 line 92).  Registered code: the deployed
dev35 folder the read ran (womdr, frozen and the cl131 helpers statistics_core imports), every imported file pinned."""
MODEL = 'AutoBot'
ATTEMPT = 'AutoBot-WOMD-CL436-formal_dev35_evo20'
ID = 'AutoBot-WOMD-CL436-bandx-r1'
ROOT = '/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root'
DEPLOY = '/home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy/dev35'
WIDTH = 14
PINS = {'womdr/__init__.py': '4670e1564f1413c041abd5eb74f0c711deb2d88197ca93989881e49e33005fee',
        'womdr/common.py': '01b2b80b24dc0d1bfb981467c123847af9479d42db87cd63c4cc9db2284fb4f4',
        'womdr/draws.py': '526e1b3dfff77039b788549c89ddf8bb434d821c0dbb253629118506928d2b85',
        'womdr/items18.py': '0d06e9c3d0bf69a2d6643596bd19456eee9ead89a7b390dab67e021122a1cb3a',
        'frozen/statistics_core.py': 'ccbc5d38e21f17b7d03b563e7ace0a07f89acc030aa72b652e2041317b538d1c',
        'frozen/cl155_posthoc.py': '4ae24d7d31d4bcfb439c609bb118b48a79329ebad95acb7bfdeb146875495640',
        'frozen/cl172_analysis.py': '60965bf642cfe674b2268a7f3ab4c124f09b9b0658bae2557cbe2172f7ee6b0f',
        'frozen/cl172_sampler.py': 'e4afc1bb0156cb2c395bb818ec3bb036c5ed1d3eedc1bf063f015c3712399d08',
        'cl131/__init__.py': '989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126',
        'cl131/cache_build.py': 'b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3',
        'cl131/ledger.py': '45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5',
        'cl131/scoring.py': '3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231',
        'cl131/semantics.py': 'ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289',
        'cl131/common.py': '26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa',
        'cl131/model_adapter.py': '24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb',
        'cl131/native_rows.py': 'a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa'}
STORE = {'window_ids_json', 'offsets', 'top1_ade', 'pw_ade', 'min_ade', 'top1_mode'}
HEADER = ['window_id', 'L_w', 'n_occ', 'H_top1', 'S0_top1', 'S0_pw', 'S0_min']
ALLOWED = ('shared/INDEX_RECEIPT.json',) + tuple(
    'seed/%s/%s' % (s, n) for s in SEEDS
    for n in ('SEED_AGGREGATES.json', 'INPUT_STATUS.json', 'store_%s.npz' % s, 'window_quantities.csv'))


def model_holds():
    s = {'receipt', 'rows.alignment'}
    for x in SEEDS:
        s.update('seeds.%s.%s' % (x, f) for f in ('aggregates', 'status', 'identity', 'store', 'ids', 'quantities'))
    return s


def extract(read, version):
    import csv
    import io
    step('read')
    rec = parse(read('shared/INDEX_RECEIPT.json'), 'receipt')
    step('code')
    draws, I8, SC = registered(DEPLOY, PINS, ('.', 'frozen'))
    import numpy as np
    mats = Matrices(draws)
    step('seeds')
    parts = {}
    for s in SEEDS:
        k = 'seeds.' + s
        agg = parse(read('seed/%s/SEED_AGGREGATES.json' % s), k + '.aggregates')
        status = parse(read('seed/%s/INPUT_STATUS.json' % s), k + '.status')
        need(agg.get('seed') == int(s) and status.get('seed') == int(s) and status.get('state') == 'complete' and
             type(agg.get('n')) is int and status.get('n') == agg['n'], k + '.identity')
        try:
            with np.load(io.BytesIO(read('seed/%s/store_%s.npz' % (s, s))), allow_pickle=False) as z:
                need(set(z.files) == STORE, k + '.store')
                ids = json.loads(bytes(z['window_ids_json']).decode('utf-8'))
                offs, J = z['offsets'], z['top1_ade']
        except Hold:
            raise
        except Exception:
            raise Hold(k + '.store') from None
        need(type(ids) is list and len(ids) == agg['n'] and len(set(ids)) == len(ids) and
             all(type(w) is str for w in ids), k + '.ids')
        need(draws.ids_digest(ids) == status.get('ordered_ids_sha256') == rec.get('ordered_ids_sha256'), k + '.ids')
        need(offs.dtype == np.int64 and offs.shape == (len(ids) + 1,) and int(offs[0]) == 0 and
             int(offs[-1]) == len(J) and bool((np.diff(offs) > 0).all()) and J.dtype == np.float64 and
             J.ndim == 1 and bool(np.isfinite(J).all()), k + '.store')
        table = list(csv.reader(io.StringIO(read('seed/%s/window_quantities.csv' % s).decode('utf-8'), newline='')))
        need(table and table[0] == HEADER and len(table) == len(ids) + 1, k + '.quantities')
        rows = []
        for i, w in enumerate(ids):
            t = table[i + 1]
            need(len(t) == 7 and t[0] == w and t[1].isdigit() and t[2].isdigit(), k + '.quantities')
            L, n_occ = int(t[1]), int(t[2])
            j = J[int(offs[i]):int(offs[i + 1])]
            need(len(j) == 1 + n_occ + WIDTH * L, k + '.store')
            rows.append(with_total(recompute(np, SC, j, n_occ, L, WIDTH, i), 'rows.alignment'))
        M, digest = mats(len(ids))
        need(rec.get('n') == len(ids) and rec.get('shape') == list(M.shape) and
             rec.get('matrix_sha256_int64_le_c') == digest, k + '.matrix')
        parts[s] = seed_part(np, I8, s, ids, rows, agg.get('items_1_8'), M, digest)
    return assemble(np, parts, dict(root=ROOT, numpy=version, width=WIDTH,
                                    stored='per-action Top-1 ADE (store npz) and L, n_occ; alignment recomputed'))
