"""DenseTNT part of the pooled candidate-range bands (follows bandcore.py in one here-document; research 11,
2026-12-23).  Restricted account: the response goes only into the owner-only event folder on the PC.
Reads, each once: restricted/joint.json (the first read's joint, digest 3eef44c3... as admin_join_10587.txt line 20),
restricted/<seed>/seed.json (at the digest the joint's receipts name) and restricted/<seed>/actions.jsonl (at the
digest its seed.json names under 'rows'), under /home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1.  From each private row
only 'id' and 'alignment' are used: the stored per-window values of statistics_core.candidate_alignment (reader_r2
lines 166 and 177).  Registered code: the run's own copy (code/.../dev35/womdr: draws build_matrix, matrix_digest and
ids_digest; items18 cl197_bootstrap) at the digests its FILES.json binds.  Checks per seed: identity (DenseTNT, T1,
seed), ordered list = census ok windows with ordered_ids_sha256, rows in that order, the draw-matrix record
bootstrap{seed, shape, sha} equal to the rebuilt matrix, then bandcore.seed_part."""
MODEL = 'DenseTNT'
ATTEMPT = 'DenseTNT-CL1330-T1-a01'
ID = ATTEMPT + '-bandx-r1'
ROOT = '/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1'
JOINT_SHA = '3eef44c398b76c9c85f14d1d11a324d112554ff0f3e9b2185a1045398d46e1b4'
DEV = 'code/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35'
PINS = {'womdr/__init__.py': '4670e1564f1413c041abd5eb74f0c711deb2d88197ca93989881e49e33005fee',
        'womdr/common.py': '01b2b80b24dc0d1bfb981467c123847af9479d42db87cd63c4cc9db2284fb4f4',
        'womdr/draws.py': 'edc4aee1d9daab37eff39e51bbb8edecc86116e95ad5dfdb9976284e34c1ee90',
        'womdr/items18.py': '0d06e9c3d0bf69a2d6643596bd19456eee9ead89a7b390dab67e021122a1cb3a'}
MATRIX_SEED = 20261115
ALLOWED = ('restricted/joint.json',) + tuple('restricted/%s/%s' % (s, n) for s in SEEDS
                                              for n in ('seed.json', 'actions.jsonl'))


def model_holds():
    s = {'joint', 'rows.alignment'}
    for x in SEEDS:
        s.update('seeds.%s.%s' % (x, f) for f in ('seed_sha256', 'seed', 'identity', 'ids', 'rows'))
    return s


def census_ids(d, k):
    c = d.get('census')
    need(type(c) is list and 0 < len(c) <= 10 ** 6 and
         all(type(x) is list and len(x) == 2 and type(x[0]) is str and type(x[1]) is bool for x in c), k + '.ids')
    ids = [w for w, ok in c if ok]
    need(len(set(ids)) == len(ids), k + '.ids')
    return ids


def private_rows(raw, ids, k):
    lines = raw.split(b'\n')
    need(lines[-1] == b'' and len(lines) - 1 == len(ids), k + '.rows')
    out = []
    for i, w in enumerate(ids):
        try:
            r = json.loads(lines[i])
        except Exception:
            raise Hold(k + '.rows') from None
        lines[i] = None
        need(type(r) is dict and r.get('id') == w and 'alignment' in r, k + '.rows')
        out.append(with_total(r['alignment'], 'rows.alignment'))
    return out


def extract(read, version):
    step('read')
    jraw = read('restricted/joint.json')
    need(sha(jraw) == JOINT_SHA, 'joint')
    j = parse(jraw, 'joint')
    need(type(j.get('receipts')) is dict and set(j['receipts']) == set(SEEDS), 'joint')
    step('code')
    draws, I8, _ = registered(ROOT + '/' + DEV, PINS, ('.',))
    import numpy as np
    mats = Matrices(draws)
    step('seeds')
    parts = {}
    for s in SEEDS:
        k = 'seeds.' + s
        b = read('restricted/%s/seed.json' % s)
        need(sha(b) == j['receipts'][s], k + '.seed_sha256')
        d = parse(b, k + '.seed')
        need(d.get('model') == MODEL and d.get('scope') == 'T1' and type(d.get('seed')) is int and d['seed'] == int(s),
             k + '.identity')
        ids = census_ids(d, k)
        need(d.get('ordered_ids_sha256') == draws.ids_digest(ids), k + '.ids')
        raw = read('restricted/%s/actions.jsonl' % s)
        need(sha(raw) == d.get('rows'), k + '.rows')
        rows = private_rows(raw, ids, k)
        del raw
        M, digest = mats(len(ids))
        need(d.get('bootstrap') == dict(seed=MATRIX_SEED, shape=list(M.shape), sha=digest), k + '.matrix')
        parts[s] = seed_part(np, I8, s, ids, rows, d.get('summary'), M, digest)
    return assemble(np, parts, dict(root=ROOT, joint_sha256=JOINT_SHA, numpy=version,
                                    stored='private rows: per-window candidate_alignment values'))
