#!/usr/bin/env python3
"""CL447 supplement 11 step 2: equivalence check of one batch built on 142 against the product built on 243.

Frozen before the run (SHA in the report).  Never edited after a run; a change needs a new file name.

VERDICT = IDENTICAL only if every one of these holds (no tolerance of any kind):
  R  reference identity: the 243 product's 0.h5, file_list.pkl, provenance.jsonl re-hash to the PASS receipt's SHAs;
  F1 file_list.pkl: same keys in the same order; every value field equal (arrays: dtype, shape, bytes);
  P1 provenance.jsonl: same bytes;
  S1 full_sample.json and identities.json: same bytes;
  H1 0.h5: same group set and same iteration order; file_list keys == H5 groups on both sides;
  H2 every group: same dataset key set, same group attributes (and same file attributes);
  H3 every dataset of every group: same dtype (including string kind), same shape, same attributes, same raw element bytes.
NOT compared: whole-file SHA of 0.h5, HDF5 layout / chunking / object addresses, native.log, receipts, timings.
DESCRIPTIVE ONLY (never changes the verdict): for each differing dataset name the number of records, elements, NaN-position
differences, max |a-b|, max ULP distance, and how many differing records hold the same rows along axis 0 in another order;
for provenance, how many records have the same slot set in another order.

argv: <reference product> <candidate product> <reference receipt> <output.json>
exit: 0 IDENTICAL, 1 DIFFERENT, 2 error (no verdict)
"""
import collections
import hashlib
import json
import pickle
import sys
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def canon(value):
    """A type-tagged byte string: equal iff type/dtype, shape and element bytes are equal."""
    if isinstance(value, bytes):
        return b'B' + value
    if isinstance(value, str):
        return b'U' + value.encode('utf-8')
    if isinstance(value, dict):
        return b'D' + b''.join(_framed(canon(k)) + _framed(canon(v)) for k, v in value.items())
    if isinstance(value, (list, tuple)):
        return type(value).__name__.encode() + b''.join(_framed(canon(v)) for v in value)
    if value is None or type(value) in (bool, int):
        return type(value).__name__.encode() + repr(value).encode()
    if type(value) is float:
        return b'F' + np.float64(value).tobytes()
    a = np.asarray(value)
    head = b'A' + a.dtype.str.encode() + repr(a.shape).encode() + b'|'
    if a.dtype.kind == 'O':
        if a.ndim == 0:
            return head + canon(a.item())
        return head + b''.join(_framed(canon(v)) for v in a.ravel().tolist())
    return head + a.tobytes()


def _framed(b):
    return len(b).to_bytes(8, 'little') + b


def attrs_of(obj):
    return canon({k: obj.attrs[k] for k in sorted(obj.attrs)})


def type_of(ds, h5py):
    s = h5py.check_string_dtype(ds.dtype)
    return (ds.dtype.str, None if s is None else (s.encoding, s.length), str(h5py.check_vlen_dtype(ds.dtype)))


def ulp_distance(a, b):
    width = {2: np.uint16, 4: np.uint32, 8: np.uint64}[a.dtype.itemsize]
    top = width(1 << (8 * a.dtype.itemsize - 1))

    def ordered(x):
        # monotone in the float value, unsigned: negatives below `top`, non-negatives from `top` up (both zeros = top)
        u = np.frombuffer(x.tobytes(), width)
        magnitude = u & ~top
        return np.where((u & top) != 0, top - magnitude, top + magnitude)
    p, q = ordered(a), ordered(b)
    return int((np.maximum(p, q) - np.minimum(p, q)).max())


def describe(a, b, stat):
    """Size of one differing array; descriptive only."""
    a, b = np.asarray(a), np.asarray(b)
    if a.shape != b.shape or a.dtype != b.dtype or a.dtype.kind not in 'biufc' or a.size == 0:
        return
    width = a.dtype.itemsize
    ra = np.frombuffer(a.tobytes(), np.uint8).reshape(-1, width)
    rb = np.frombuffer(b.tobytes(), np.uint8).reshape(-1, width)
    idx = np.nonzero((ra != rb).any(axis=1))[0]
    stat['elements_differ'] += int(idx.size)
    stat['elements_in_differing_records'] += int(a.size)
    xa, xb = a.ravel()[idx], b.ravel()[idx]
    if a.dtype.kind == 'f':
        na, nb = np.isnan(xa), np.isnan(xb)
        stat['nan_position_differs'] += int((na != nb).sum())
        ok = np.isfinite(xa) & np.isfinite(xb)
        xa, xb = xa[ok], xb[ok]
        if xa.size:
            stat['max_ulp'] = max(stat['max_ulp'], ulp_distance(xa, xb))
    if xa.size and a.dtype.kind in 'iuf':
        stat['max_abs_diff'] = max(stat['max_abs_diff'], float(np.abs(xa.astype(np.float64) - xb.astype(np.float64)).max()))
    if a.ndim >= 1 and a.shape[0] > 1:
        if sorted(r.tobytes() for r in a) == sorted(r.tobytes() for r in b):
            stat['records_same_rows_other_order'] += 1


def compare_file_list(ref, cand):
    out = {'reference': len(ref), 'candidate': len(cand), 'same_key_set': set(ref) == set(cand),
           'same_key_order': list(ref) == list(cand)}
    differ = collections.Counter()
    records = 0
    for k in ref:
        if k not in cand or canon(ref[k]) == canon(cand[k]):
            continue
        records += 1
        a, b = ref[k], cand[k]
        for field in set(a) | set(b):
            if field not in a or field not in b or canon(a[field]) != canon(b[field]):
                differ[field] += 1
    out.update(records_differ=records, fields_differ=dict(differ))
    out['ok'] = out['same_key_set'] and out['same_key_order'] and not records
    return out


def compare_provenance(ref_path, cand_path):
    ra, rb = ref_path.read_bytes(), cand_path.read_bytes()
    out = {'same_bytes': ra == rb}
    la, lb = [json.loads(x) for x in ra.splitlines()], [json.loads(x) for x in rb.splitlines()]
    out.update(reference_lines=len(la), candidate_lines=len(lb), same_group_order=[x['group_name'] for x in la] == [x['group_name'] for x in lb])
    by = {x['group_name']: x for x in lb}
    n = collections.Counter()
    for x in la:
        y = by.get(x['group_name'])
        if y is None or x == y:
            continue
        n['records_differ'] += 1
        for f in x:
            if x[f] != y.get(f):
                n['field:' + f] += 1
        sa, sb = x['slot_object_ids'], y['slot_object_ids']
        if sa != sb:
            if sorted(map(str, sa)) == sorted(map(str, sb)):
                n['slots_same_set_other_order'] += 1
            else:
                n['slots_other_set'] += 1
    out['descriptive'] = dict(n)
    out['ok'] = out['same_bytes']
    return out


def compare_h5(ref_path, cand_path, ref_list, cand_list):
    import h5py
    new_stat = lambda: {'records_compared': 0, 'records_identical': 0, 'records_differ': 0, 'dtype_differs': 0,
                        'shape_differs': 0, 'attrs_differ': 0, 'value_differs': 0, 'elements_differ': 0,
                        'elements_in_differing_records': 0, 'nan_position_differs': 0, 'max_abs_diff': 0.0, 'max_ulp': 0,
                        'records_same_rows_other_order': 0, 'first_differing_records': [], 'types_reference': [],
                        'types_candidate': []}
    per = collections.defaultdict(new_stat)
    structure = collections.Counter()
    first_structure = []
    with h5py.File(ref_path, 'r') as fa, h5py.File(cand_path, 'r') as fb:
        ka, kb = list(fa.keys()), list(fb.keys())
        sa, sb = set(ka), set(kb)
        out = {'groups_reference': len(ka), 'groups_candidate': len(kb), 'same_group_set': sa == sb,
               'same_group_order': ka == kb, 'file_list_equals_groups_reference': set(ref_list) == sa,
               'file_list_equals_groups_candidate': set(cand_list) == sb, 'same_file_attrs': attrs_of(fa) == attrs_of(fb),
               'only_reference': sorted(sa - sb)[:20], 'only_candidate': sorted(sb - sa)[:20]}
        common = sa & sb
        visit = [g for g in ref_list if g in common] + sorted(common - set(ref_list))
        arrays = records_differ = 0
        for g in visit:
            ga, gb = fa[g], fb[g]
            keys_a, keys_b = set(ga.keys()), set(gb.keys())
            any_diff = False
            if keys_a != keys_b:
                structure['dataset_key_set_differs'] += 1
                any_diff = True
                if len(first_structure) < 20:
                    first_structure.append([g, sorted(keys_a ^ keys_b)])
            if attrs_of(ga) != attrs_of(gb):
                structure['group_attrs_differ'] += 1
                any_diff = True
            for k in sorted(keys_a & keys_b):
                da, db = ga[k], gb[k]
                st = per[k]
                st['records_compared'] += 1
                arrays += 1
                ta, tb = [list(map(str, type_of(da, h5py))), list(da.shape)], [list(map(str, type_of(db, h5py))), list(db.shape)]
                for name, t in (('types_reference', ta), ('types_candidate', tb)):
                    if t not in st[name] and len(st[name]) < 10:
                        st[name].append(t)
                bad = False
                if ta[0] != tb[0]:
                    st['dtype_differs'] += 1
                    bad = True
                if ta[1] != tb[1]:
                    st['shape_differs'] += 1
                    bad = True
                if attrs_of(da) != attrs_of(db):
                    st['attrs_differ'] += 1
                    bad = True
                va, vb = da[()], db[()]
                if canon(va) != canon(vb):
                    st['value_differs'] += 1
                    bad = True
                    describe(va, vb, st)
                st['records_differ' if bad else 'records_identical'] += 1
                if bad:
                    any_diff = True
                    if len(st['first_differing_records']) < 5:
                        st['first_differing_records'].append(g)
            records_differ += any_diff
    out.update(groups_compared=len(visit), arrays_compared=arrays, records_with_any_difference=records_differ,
               structure=dict(structure), first_structure_differences=first_structure,
               per_dataset={k: per[k] for k in sorted(per)},
               datasets_differ=sorted(k for k in per if per[k]['records_differ']))
    out['ok'] = bool(out['same_group_set'] and out['same_group_order'] and out['file_list_equals_groups_reference']
                     and out['file_list_equals_groups_candidate'] and out['same_file_attrs'] and len(visit) > 0
                     and records_differ == 0)
    return out


def main(argv):
    ref, cand, receipt_path, out_path = Path(argv[1]), Path(argv[2]), Path(argv[3]), Path(argv[4])
    receipt = json.loads(receipt_path.read_bytes())
    if receipt.get('status') != 'PASS':
        raise ValueError('reference receipt is not PASS')
    result = {'schema': 'cl447-s11-equivalence-v1', 'script_sha256': sha_file(__file__),
              'reference': str(ref), 'candidate': str(cand), 'reference_receipt_sha256': sha_file(receipt_path)}
    expect = {'0.h5': receipt['writer']['h5']['sha256'], 'file_list.pkl': receipt['file_sha256']['file_list.pkl'],
              'provenance.jsonl': receipt['file_sha256']['provenance.jsonl']}
    r = {n: {'expected': s, 'actual': sha_file(ref / n)} for n, s in expect.items()}
    for v in r.values():
        v['ok'] = v['expected'] == v['actual']
    if not all(v['ok'] for v in r.values()):
        raise ValueError('reference product differs from its PASS receipt: %s' % r)
    result['R_reference_identity'] = r
    la = pickle.loads((ref / 'file_list.pkl').read_bytes())
    lb = pickle.loads((cand / 'file_list.pkl').read_bytes())
    result['F1_file_list'] = compare_file_list(la, lb)
    result['P1_provenance'] = compare_provenance(ref / 'provenance.jsonl', cand / 'provenance.jsonl')
    s1 = {n: {'same_bytes': (ref / n).read_bytes() == (cand / n).read_bytes()} for n in ('full_sample.json', 'identities.json')}
    result['S1_sample'] = {'files': s1, 'ok': all(v['same_bytes'] for v in s1.values())}
    result['H_h5'] = compare_h5(ref / '0.h5', cand / '0.h5', la, lb)
    parts = ('F1_file_list', 'P1_provenance', 'S1_sample', 'H_h5')
    result['failed_parts'] = [p for p in parts if not result[p]['ok']]
    result['verdict'] = 'DIFFERENT' if result['failed_parts'] else 'IDENTICAL'
    if sha_file(__file__) != result['script_sha256']:
        raise ValueError('comparison script changed during the run')
    with open(out_path, 'x', encoding='utf-8') as f:
        json.dump(result, f, sort_keys=True, indent=1, default=str)
    print(json.dumps({'verdict': result['verdict'], 'failed_parts': result['failed_parts'],
                      'datasets_differ': result['H_h5']['datasets_differ'],
                      'groups_compared': result['H_h5']['groups_compared'],
                      'arrays_compared': result['H_h5']['arrays_compared']}), flush=True)
    return 0 if result['verdict'] == 'IDENTICAL' else 1


if __name__ == '__main__':
    try:
        raise SystemExit(main(sys.argv))
    except SystemExit:
        raise
    except BaseException as exc:
        print(json.dumps({'verdict': None, 'error': '%s: %s' % (type(exc).__name__, exc)}), flush=True)
        raise SystemExit(2)
