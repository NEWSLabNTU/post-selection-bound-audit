"""CL436 supplement 12: dev33 against dev32, scalar by scalar, for stored S1 documents. Imports no reader.

A document may differ from dev32's only at the paths listed before any run (t33_leaves, t33_boundary_leaves: value null
under dev33) and at the three binding digests that follow from the rebuild. The old value at each such path is part of the
listing. A path that is listed and does not differ is a failure too.
"""
import json

import tlib as L

R2 = 'governing/projection_sign/SPEC_WOMD_READER_v0_3_AMENDMENT_01_r2_projection_sign.md'
R3 = 'governing/projection_sign/SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md'
ADAPTERS = ('womdr/projection_sign.py', 'womdr/projection_sign_joint.py')


def flat(v, path=()):
    """{path: JSON text of the scalar}; the text keeps 0, 0.0, -0.0, false and null apart, and floats to the bit."""
    out = {}

    def walk(x, p):
        if isinstance(x, dict) and x:
            for k in x:
                walk(x[k], p + (k,))
        elif isinstance(x, list) and x:
            for i, item in enumerate(x):
                walk(item, p + ('[%d]' % i,))
        else:
            key = '/'.join(p)
            if key in out:
                raise ValueError('path not unique: ' + key)
            out[key] = json.dumps(x)
    walk(v, tuple(path))
    return out


def binding_changes(d32, d33):
    """{path: (dev32's digest, dev33's digest)}, from the two packages' own files."""
    def pair(a, b):
        return json.dumps(L.sha_file('%s/%s' % (d32, a))), json.dumps(L.sha_file('%s/%s' % (d33, b)))
    out = {'bindings/reader_spec_amendment_sha256': pair(R2, R3)}
    for rel in ADAPTERS:
        out['bindings/adapter_sha256/' + rel] = pair(rel, rel)
    return out


def delta(old_doc, new_doc, listed, changes):
    """(scalars compared, issues)."""
    old, new = flat(old_doc), flat(new_doc)
    want = {path: (value, 'null') for path, value in listed}
    for path, pair in changes.items():
        if path in old:
            want[path] = pair
    issues = ['path only in one document: %s' % p for p in sorted(set(old) ^ set(new))]
    issues += ['listed path absent: %s' % p for p in sorted(set(want) - set(old))]
    for p in sorted(set(old) & set(new)):
        got = (old[p], new[p])
        if p in want:
            if got != want[p]:
                issues.append('listed %s: %r, expected %r' % (p, got, want[p]))
        elif got[0] != got[1]:
            issues.append('not listed %s: %r' % (p, got))
    return len(set(old) | set(new)), issues


def edited(doc, listed):
    """A copy of `doc` with null at every listed path: for controls on stored documents."""
    out = json.loads(json.dumps(doc))
    for path, _ in listed:
        parts, node = path.split('/'), out
        while True:
            for j in range(1, len(parts) + 1):            # keys of `suppressed` and of the bindings contain a slash
                key = '/'.join(parts[:j])
                if isinstance(node, list):
                    key = int(key[1:-1])
                    break
                if key in node:
                    break
            else:
                raise ValueError('path ' + path)
            parts = parts[j:]
            if not parts:
                node[key] = None
                break
            node = node[key]
    return out
