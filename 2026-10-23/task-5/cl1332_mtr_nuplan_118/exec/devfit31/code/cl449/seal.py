"""CL449 sealed handoff (spec v0.2 section 3): fixed-layout serialization, in-process read-back check, permissions.

HANDOFF.bin = b'CL449HO1' | u64 little-endian META_BYTES | interpretation metadata (canonical JSON, space-padded to
META_BYTES) | array blob.  The blob follows the CL162 core.py save_arrays pattern (C-order bytes, sorted keys, index of
key / dtype / shape / offset); the metadata carries that index, the blob SHA-256, identity and interpretation.  Every
numerical value - including thresholds, choices, nulls and status codes - is a typed array in the blob, so the metadata and
the file length do not depend on the outcome.  The handoff digest is SHA-256 of the complete file bytes (binary and
interpretation metadata).  The seal record (SEAL.json: digest, entry version, launch id, UTC seal time) sits next to it in
the sealed directory; it is outside the digest so that two launches on the same inputs give the same handoff digest.
"""
import hashlib
import json
import os
import struct

import numpy as np

MAGIC = b'CL449HO1'
META_BYTES = 1 << 17
N_P10, N_P3 = 10, 3
P3_CUTS = (0.5, 5.0)
NULL_INT = -1


class SealError(Exception):
    pass


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), ensure_ascii=True, allow_nan=False)


def f8(x):
    return np.array([x], dtype=np.float64)


def i8(x):
    return np.array([x], dtype=np.int64)


def i1(x):
    return np.array([x], dtype=np.int8)


# ================================================================================================ arrays of one system
def handoff_arrays(res, pd):
    """Fixed-shape arrays of the section-3 records from the private result tree res (fitcore.run_section2) and the P_diff
    record pd (pdiff.fit)."""
    A = {}
    fin = res['final']
    cal = fin['cal']
    # ---- C-med (final table C[empty])
    A['cmed.p10_cuts'] = np.asarray(cal.p10['cuts'], dtype=np.float64)
    occ = np.zeros(N_P10, dtype=np.int8); cnt = np.zeros(N_P10, dtype=np.int64); med = np.full((N_P10, 30, 2), np.nan)
    for s, v in cal.med10.items():
        occ[s] = 1; cnt[s] = cal.p10['count'][s]; med[s] = v
    A['cmed.p10_occupied'], A['cmed.p10_count'], A['cmed.p10_median'] = occ, cnt, med
    A['cmed.p3_cuts'] = np.asarray(P3_CUTS, dtype=np.float64)
    occ = np.zeros(N_P3, dtype=np.int8); cnt = np.zeros(N_P3, dtype=np.int64); med = np.full((N_P3, 30, 2), np.nan)
    for s, v in cal.med3.items():
        occ[s] = 1; cnt[s] = cal.p3['count'][s]; med[s] = v
    A['cmed.p3_occupied'], A['cmed.p3_count'], A['cmed.p3_median'] = occ, cnt, med
    # ---- N6, S and CG(F0) ridge bindings, independent even at equal alpha
    for nm, rg, ch in (('n6', fin['ridge_N6'], res['chN']), ('s', fin['ridge_S'], res['chS']),
                       ('cg', fin['ridge_CG'], res['chCG'])):
        A[nm + '.mu'] = np.asarray(rg.mu, dtype=np.float64)
        A[nm + '.safe_sd'] = np.asarray(rg.sd, dtype=np.float64)
        A[nm + '.keep'] = np.asarray(rg.keep, dtype=np.int8)
        A[nm + '.ybar'] = np.asarray(rg.ybar, dtype=np.float64)
        A[nm + '.beta'] = np.asarray(rg.beta, dtype=np.float64)
        A[nm + '.alpha'] = f8(ch['alpha'])
        A[nm + '.tau'] = f8(ch['tau'])
        A[nm + '.grid'] = i8(ch['grid'])
        A[nm + '.row'] = i8(ch['row'])
    A['n6.kappa'] = f8(res['chN']['p'])
    A['s.lam'] = f8(res['chS']['lam'])
    A['cg.lam'] = f8(res['chCG']['lam'])
    A['cg.kappa'] = f8(0.0)
    occ = np.zeros(N_P10, dtype=np.int8); V = np.zeros((N_P10, 30, 2)); b = np.zeros(N_P10)
    for s, (v, m) in fin['n6'].items():
        occ[s] = 1; V[s] = v; b[s] = m
    A['n6.layer_occupied'], A['n6.V'], A['n6.b_mm'] = occ, V, b
    # ---- N6-1se
    one = res['n6_1se']
    A['n6_1se.defined'] = i1(1 if one['defined'] else 0)
    A['n6_1se.m'] = i8(one['m'])
    A['n6_1se.reason'] = i1(one['reason'])
    A['n6_1se.se_mm'] = f8(one['SE'] if one['defined'] else np.nan)
    A['n6_1se.tau'] = f8(one['tau'] if one['defined'] else np.nan)
    A['n6_1se.grid'] = i8(one['grid'] if one['defined'] else NULL_INT)
    A['n6_1se.row'] = i8(one['row'] if one['defined'] else NULL_INT)
    # ---- M1 / M2: references to the selected N6 row only
    for nm in ('m1', 'm2'):
        A[nm + '.ref_n6_grid'] = i8(res['chN']['grid'])
        A[nm + '.ref_n6_row'] = i8(res['chN']['row'])
        A[nm + '.ref_n6_tau'] = f8(res['chN']['tau'])
    # ---- internal candidate tables (duplicates preserved, original order)
    for nm, rows, par in (('cand_n6', res['rowsN'], 'p'), ('cand_s', res['rowsS'], 'lam'),
                          ('cand_cg', res['rowsCG'], 'lam')):
        A[nm + '.alpha'] = np.array([c['alpha'] for c in rows], dtype=np.float64)
        A[nm + '.param'] = np.array([c[par] for c in rows], dtype=np.float64)
        A[nm + '.grid'] = np.array([c['grid'] for c in rows], dtype=np.int64)
        A[nm + '.tau'] = np.array([c['tau'] for c in rows], dtype=np.float64)
        A[nm + '.U_mm'] = np.array([c['U'] for c in rows], dtype=np.float64)
        A[nm + '.rate'] = np.array([c['rate'] for c in rows], dtype=np.float64)
    # ---- P_diff
    A['pdiff.mean'] = pd['std_mean']
    A['pdiff.sd'] = pd['std_sd']
    A['pdiff.const_mask'] = pd['std_mask'].astype(np.int8)
    A['pdiff.seed'] = i8(pd['seed'])
    A['pdiff.init_seed'] = i8(pd['init_seed'])
    A['pdiff.n_updates'] = i8(pd['n_updates'])
    for k, v in pd['state'].items():
        A['pdiff.state.' + k] = v
    return A


INTERPRETATION = {
    'units': 'U, SE, b in mm; trajectories, medians, V, corrections in m; tau in the score unit of its arm (N6: |<rhat,V>|, '
             'm^2-scale inner product of 60-vectors; S: predicted gain, mm)',
    'frames': 'every (30,2) array: output frames +0.1 .. +3.0 s, (x, y), predictor output frame, C order',
    'cmed': 'final table C[empty set]: P10 cuts (numpy linear deciles of v0 on the support), stratum = searchsorted(cuts, '
            'v0, right); P3 cuts 0.5 / 5 m/s (equality enters the higher tier); *_occupied 0 marks an empty layer whose '
            'median row is NaN; lookup: P10 median, P3 median on a P10 miss',
    'ridge': 'Xs = (X - mu) / safe_sd, columns with keep = 0 set to 0; rhat = ybar + Xs @ beta reshaped (30, 2); F0 order '
             'in identity.f0_columns',
    'n6': 'layer = P10 stratum under cmed.p10_cuts; layer_occupied 0: no axis (abstain); p = <rhat, V[layer]>; act iff '
          'layer occupied, p finite and nonzero and |p| > tau (strict); correction (kappa * b_mm / 1000) * sign(p) * V '
          'subtracted from the C-med prediction',
    's': 'prior lam * rhat, cl243_core.dhat on the window\'s legal swaps, first maximum in ledger order; act iff finite and '
         '> tau; add Y_swap - Y0 to the C-med prediction',
    'cg': 'CG(F0) uses cg.* with kappa=0. For p = lam * rhat, subtract p from C-med on replaceable windows '
          'iff 1000 * mean_t(norm(p_t)) is finite and strictly greater than tau in mm. Otherwise keep C-med.',
    'cg_s': 'Same correction and gate using s.* directly, including the S ridge, lam and tau. No refit.',
    'grid': 'original 1-based grid number within its (alpha, param) setting; row = 0-based position in the candidate table',
    'n6_1se': 'defined = 1: se_mm, tau, grid, row hold the record; defined = 0 (undefined): reason 1 = insufficient '
              'represented dev days (m<2), se_mm and tau NaN = null, grid and row -1 = null; no selected rate is stored',
    'm1_m2': 'references to the selected N6 row (grid, row, tau); no independent threshold or refit',
    'candidates': 'cand_n6: 420 rows (alpha outer, kappa inner, grid 1..12), cand_s and cand_cg: 480 rows each (alpha outer, lambda inner); '
                  'param = kappa or lambda; U_mm pooled zero-extended day-equal utility, rate all-evaluation day-equal rate',
    'pdiff': 'LayerNorm(20) -> Linear(20,64) -> SiLU -> Linear(64,32) -> SiLU -> Linear(32,1) (net.0, net.1, net.3, net.5); '
             'input standardized with mean / sd (const_mask columns: divisor 1, then 0), clipped to [-10, 10], FP32; '
             'output x 100 = mm; state after update 3000',
    'nulls': 'NaN in a float null slot and -1 in an integer null slot mean null only where stated above',
}


# ================================================================================================ serialization
def serialize(arrays, identity):
    keys = sorted(arrays)
    blob = bytearray()
    index = []
    for k in keys:
        a = np.ascontiguousarray(arrays[k])
        if a.dtype.byteorder == '>':
            raise SealError('byte order')
        index.append({'key': k, 'dtype': a.dtype.str, 'shape': list(a.shape), 'offset': len(blob), 'nbytes': a.nbytes})
        blob += a.tobytes()
    meta = {'schema': 'cl449-handoff-v1', 'arrays': index, 'blob_sha256': hashlib.sha256(bytes(blob)).hexdigest(),
            'byte_order': 'little', 'identity': identity, 'interpretation': INTERPRETATION}
    mb = canonical(meta).encode('ascii')
    if len(mb) > META_BYTES:
        raise SealError('metadata too long')
    mb = mb + b' ' * (META_BYTES - len(mb))
    return MAGIC + struct.pack('<Q', META_BYTES) + mb + bytes(blob)


def parse(data):
    if data[:8] != MAGIC:
        raise SealError('magic')
    (ml,) = struct.unpack('<Q', data[8:16])
    meta = json.loads(data[16:16 + ml].decode('ascii'))
    blob = data[16 + ml:]
    if hashlib.sha256(blob).hexdigest() != meta['blob_sha256']:
        raise SealError('blob digest')
    out = {}
    for e in meta['arrays']:
        a = np.frombuffer(blob, dtype=np.dtype(e['dtype']), count=int(np.prod(e['shape'], dtype=np.int64)),
                          offset=e['offset']).reshape(e['shape'])
        out[e['key']] = a
    if sum(e['nbytes'] for e in meta['arrays']) != len(blob):
        raise SealError('blob length')
    return meta, out


# ================================================================================================ read-back check
def _same(a, b):
    a = np.ascontiguousarray(a); b = np.ascontiguousarray(b)
    return a.dtype == b.dtype and a.shape == b.shape and a.tobytes() == b.tobytes()


def _fbits(x):
    return np.float64(x).tobytes()


def verify(data, arrays, identity, res, pd):
    """In-process check of the exact serialized bytes against the private selection rows and fit values (spec 3)."""
    meta, got = parse(data)
    if meta['identity'] != json.loads(canonical(identity)) or meta['interpretation'] != INTERPRETATION:
        raise SealError('metadata')
    if sorted(got) != sorted(arrays):
        raise SealError('keys')
    for k in arrays:
        if not _same(got[k], arrays[k]):
            raise SealError('array ' + k)
    fin = res['final']
    # selected rows of the private pooled tables: numeric tau (incl. +-inf) and original index, number for number
    for nm, ch, rows, tab in (('n6', res['chN'], res['rowsN'], 'cand_n6'), ('s', res['chS'], res['rowsS'], 'cand_s'),
                               ('cg', res['chCG'], res['rowsCG'], 'cand_cg')):
        row = rows[ch['row']]
        if row is not ch:
            raise SealError(nm + ' row identity')
        if got[nm + '.tau'][0].tobytes() != _fbits(ch['tau']) or int(got[nm + '.grid'][0]) != ch['grid'] \
                or int(got[nm + '.row'][0]) != ch['row']:
            raise SealError(nm + ' tau / index')
        j = ch['row']
        if got[tab + '.tau'][j].tobytes() != _fbits(ch['tau']) or int(got[tab + '.grid'][j]) != ch['grid'] \
                or got[tab + '.alpha'][j].tobytes() != _fbits(ch['alpha']):
            raise SealError(nm + ' table row')
        if got[nm + '.alpha'][0].tobytes() != _fbits(ch['alpha']):
            raise SealError(nm + ' alpha binding')
        rg = fin['ridge_' + nm.upper()]
        for f, v in (('mu', rg.mu), ('safe_sd', rg.sd), ('ybar', rg.ybar), ('beta', rg.beta)):
            if not _same(got[nm + '.' + f], np.asarray(v, dtype=np.float64)):
                raise SealError(nm + ' ridge ' + f)
        if not _same(got[nm + '.keep'], np.asarray(rg.keep, dtype=np.int8)):
            raise SealError(nm + ' keep')
        par = 'p' if nm == 'n6' else 'lam'
        for j2, c in enumerate(rows):
            if got[tab + '.tau'][j2].tobytes() != _fbits(c['tau']) or got[tab + '.U_mm'][j2].tobytes() != _fbits(c['U']) \
                    or got[tab + '.rate'][j2].tobytes() != _fbits(c['rate']) or int(got[tab + '.grid'][j2]) != c['grid'] \
                    or got[tab + '.alpha'][j2].tobytes() != _fbits(c['alpha']) \
                    or got[tab + '.param'][j2].tobytes() != _fbits(c[par]):
                raise SealError(tab + ' row')
    if got['n6.kappa'][0].tobytes() != _fbits(res['chN']['p']) or got['s.lam'][0].tobytes() != _fbits(res['chS']['lam']) \
            or got['cg.lam'][0].tobytes() != _fbits(res['chCG']['lam']) or got['cg.kappa'][0] != 0.0:
        raise SealError('kappa / lambda')
    for nm in ('m1', 'm2'):
        if int(got[nm + '.ref_n6_grid'][0]) != res['chN']['grid'] or int(got[nm + '.ref_n6_row'][0]) != res['chN']['row'] \
                or got[nm + '.ref_n6_tau'][0].tobytes() != _fbits(res['chN']['tau']):
            raise SealError(nm + ' inheritance')
    one = res['n6_1se']
    if int(got['n6_1se.m'][0]) != one['m']:
        raise SealError('1se m')
    if one['defined']:
        r1 = res['rowsN'][one['row']]
        bad = (int(got['n6_1se.defined'][0]) != 1 or got['n6_1se.se_mm'][0].tobytes() != _fbits(one['SE'])
               or got['n6_1se.tau'][0].tobytes() != _fbits(one['tau']) or int(got['n6_1se.grid'][0]) != one['grid']
               or int(got['n6_1se.row'][0]) != one['row'] or int(got['n6_1se.reason'][0]) != 0
               or _fbits(r1['tau']) != _fbits(one['tau']) or r1['grid'] != one['grid']
               or r1['alpha'] != res['chN']['alpha'] or r1['p'] != res['chN']['p'])
        if bad:
            raise SealError('1se defined record')
    else:
        if int(got['n6_1se.defined'][0]) != 0 or int(got['n6_1se.reason'][0]) != 1 \
                or not np.isnan(got['n6_1se.se_mm'][0]) or not np.isnan(got['n6_1se.tau'][0]) \
                or int(got['n6_1se.grid'][0]) != NULL_INT or int(got['n6_1se.row'][0]) != NULL_INT:
            raise SealError('1se undefined record')
    for k, v in pd['state'].items():
        if not _same(got['pdiff.state.' + k], v):
            raise SealError('pdiff state')
    if not (_same(got['pdiff.mean'], pd['std_mean']) and _same(got['pdiff.sd'], pd['std_sd'])
            and _same(got['pdiff.const_mask'], pd['std_mask'].astype(np.int8))):
        raise SealError('pdiff standardizer')
    if int(got['pdiff.n_updates'][0]) != 3000 or int(got['pdiff.seed'][0]) != pd['seed']:
        raise SealError('pdiff spec')
    return hashlib.sha256(data).hexdigest()


# ================================================================================================ files
def fsync_dir(path):
    """Best effort: a write-only (0300) directory cannot be opened for fsync; file data is fsynced before naming."""
    try:
        fd = os.open(path, os.O_RDONLY)
    except PermissionError:
        return
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def write_file(path, data, hooks=None):
    with open(path, 'wb') as f:
        if hooks and hooks.get('partial_write'):
            f.write(data[:len(data) // 2])
            f.flush()
            os.fsync(f.fileno())
            hooks['partial_write']()
        f.write(data)
        f.flush()
        os.fsync(f.fileno())


def read_file(path):
    with open(path, 'rb') as f:
        return f.read()


def write_fd(fd, data, hooks=None):
    """Write all bytes to an (unnamed) descriptor; the partial-write fixture dies after half of them."""
    view = memoryview(data)
    if hooks and hooks.get('partial_write'):
        half = view[:len(data) // 2]
        while half:
            n = os.write(fd, half)
            half = half[n:]
        os.fsync(fd)
        hooks['partial_write']()
        view = view[len(data) // 2:]
    while view:
        n = os.write(fd, view)
        view = view[n:]
    os.fsync(fd)


def read_fd(fd, size):
    """Read the descriptor back from offset 0 (the bytes that will be linked)."""
    out = bytearray()
    while len(out) < size:
        chunk = os.pread(fd, size - len(out), len(out))
        if not chunk:
            break
        out += chunk
    return bytes(out)
