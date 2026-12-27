"""Wayformer part of the pooled candidate-range bands (follows bandcore.py in one here-document; research 11,
2026-12-23).  The Wayformer WOMD first read (CL1313 attempt a01, all three seeds passed).
Reads, each once: WF-MAIN-CL1313-0{6,7,8}-a01/private/REDUCED.bin under /home/thsxw/WF-MAIN-CL1313-a01, the private
reduction the read wrote (wf16/reduced.py pack: (seed, draw16, prelog, gate and W fields, loss, pair, stats, mu,
receipt, rows, arms, b7)).  Decoded by a copy of wf16/reduced.py load (no pickle).  Used: seed, draw16 = (roster pin,
numpy version, digest of the whole draw matrix, digest of its first 2000 rows; parent.py matrix_proof), the gate, b7
(ordered window ids, the read's own order), rows (slots, outs, per-action Top-1 ADE J, ...; reduced.py pack lines 69-70,
J = native.losses(...).J) and stats (the read's own items18_k31.cl197_bootstrap output on these windows with
shared[:2000]; native.py line 131, paper_r2.py line 68).  Per window i (its position in the ordered list, main.py line
40): m = number of filled slots minus 1, L = number of outs (native.py line 72), items18_k31 lines 79-80
deletions = J[0]-J[1:1+m], D = (J[0]-J[1+m:]).reshape(31, L), then the registered statistics_core.candidate_alignment
(D, deletions, i) (line 92).  Code: the AutoBot deploy dev35 (frozen statistics_core ccbc5d38, which the Wayformer copy
readers39/statistics_core.py f1e09120 equals except its two relative import lines; items18 0d06e9c3, whose
cl197_bootstrap lines equal those of items18_k31; womdr draws), every imported file pinned; the reproduce check of the
stored stats is the test that the recompute matches what the read computed."""
import struct
MODEL = 'Wayformer'
ATTEMPT = 'WF-MAIN-CL1313-a01'
ID = 'Wayformer-WOMD-CL1313-bandx-r1'
ROOT = '/home/thsxw/WF-MAIN-CL1313-a01'
DEPLOY = '/home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy/dev35'
WIDTH = 31
N = 5858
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
FILES = {s: 'WF-MAIN-CL1313-%s-a01/private/REDUCED.bin' % s[-2:] for s in SEEDS}
ALLOWED = tuple(FILES[s] for s in SEEDS)


def model_holds():
    s = {'reduced', 'rows.alignment', 'draw'}
    for x in SEEDS:
        s.update('seeds.%s.%s' % (x, f) for f in ('identity', 'ids', 'rows', 'draw'))
    return s


def load(np, data):
    """wf16/reduced.py load, with this program's need() (field 'reduced')."""
    def ok(c):
        need(c, 'reduced')
    size = struct.unpack('>Q', data[:8])[0]
    pos = 8 + size
    ok(pos <= len(data))

    def dec(x):
        nonlocal pos
        if type(x) != list:
            ok(x is None or type(x) in (str, bool, int) or (type(x) == float and math.isfinite(x)))
            return x
        if x[0] == 'a':
            _, d, shape = x
            dtype = np.dtype(d)
            ok(dtype.kind in 'fiub' and all(type(i) == int and i >= 0 for i in shape))
            n = math.prod(shape)
            end = pos + dtype.itemsize * n
            ok(end <= len(data))
            a = np.frombuffer(data, dtype=dtype, count=n, offset=pos).reshape(shape).copy()
            pos = end
            ok(not np.isinf(a).any())
            return a
        tag, items = x
        if tag == 'map':
            out = {}
            for key, v in items:
                k = dec(key)
                ok(k not in out)
                out[k] = dec(v)
            return out
        ok(tag in ('t', 'l'))
        return (list if tag == 'l' else tuple)(map(dec, items))
    try:
        head = json.loads(data[8:pos])
    except Exception:
        raise Hold('reduced') from None
    z = dec(head)
    ok(pos == len(data))
    return z


def extract(read, version):
    step('code')
    draws, I8, SC = registered(DEPLOY, PINS, ('.', 'frozen'))
    import numpy as np
    M, digest = Matrices(draws)(N)
    first = sha(np.ascontiguousarray(M[:2000], dtype='<i8').tobytes())
    step('seeds')
    parts, draw = {}, {}
    for s in SEEDS:
        k = 'seeds.' + s
        step('read')
        z = load(np, read(FILES[s]))
        step('seeds')
        need(type(z) is tuple and len(z) == 12, 'reduced')
        seed, d, prelog, gate, loss, pair, stats, mu, receipt, rows, arms, b7 = z
        del z
        need(seed == int(s) and type(gate) is dict and type(gate.get('gate')) is dict and
             gate['gate'].get('pass') is True and type(rows) is list and type(b7) in (list, tuple), k + '.identity')
        need(type(d) is tuple and len(d) == 4 and all(type(x) is str for x in d) and d[2] == digest and
             d[3] == first, k + '.draw')
        draw[s] = d
        ids = [t[0] if type(t) is tuple and len(t) == 6 else None for t in b7]
        need(len(ids) == len(rows) == N and len(set(ids)) == N and all(type(w) is str for w in ids), k + '.ids')
        out = []
        for i, (t, r) in enumerate(zip(b7, rows)):
            need(type(r) is tuple and len(r) == 6, k + '.rows')
            slots, outs, J = r[0], r[1], r[2]
            need(type(slots) in (list, tuple) and type(outs) in (list, tuple) and type(J) is np.ndarray and
                 J.dtype == np.float64 and J.ndim == 1 and bool(np.isfinite(J).all()), k + '.rows')
            m = sum(x is not None for x in slots) - 1
            L = len(outs)
            need(m >= 0 and t[1] == L and len(J) == 1 + m + WIDTH * L, k + '.rows')
            out.append(with_total(recompute(np, SC, J, m, L, WIDTH, i), 'rows.alignment'))
        del rows, arms, loss
        parts[s] = seed_part(np, I8, s, ids, out, stats, M, digest)
    need(all(draw[s] == draw[SEEDS[0]] for s in SEEDS), 'draw')
    return assemble(np, parts, dict(root=ROOT, numpy=version, width=WIDTH, read_numpy=draw[SEEDS[0]][1],
                                    stored='per-action Top-1 ADE in REDUCED.bin rows; alignment recomputed'))
