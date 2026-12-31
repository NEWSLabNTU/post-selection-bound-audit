"""DenseTNT P12 F0-29, DT2 six-worker software overlay only.

Replaces the single-call assumption in dense_f029_bind.py for this particular
multi-file release. No loader, data input, installer, process or runtime grant.
The single-CPU supervisor's behaviour and all original access rules are preserved.
A bound overlay cannot authorize running this candidate.
"""
from hashlib import sha256
from pathlib import PurePosixPath
import json

BASE = '083737f5c53df34dc06403efc97be9167caea2da98228ea11c593e26f9508162'
DT2 = '195a81b14dd35c30ebfa2f89c315dc493b375718ae857b3191b1a84b8aacca44'
ROLES = dict(link='link_n.py', measure='measured_next.py', job='job29r2.py',
             consumer='f029.py', reader='dense_m.py')
LOCAL = ('basis.json', 'meter_r3.py', 'batch_n.py', 'launch_dense.py')


def sha(data):
    if type(data) is not bytes:
        raise TypeError('software bytes')
    return sha256(data).hexdigest()


def entries(buf, pin):
    if sha(buf) != pin:
        raise ValueError('manifest')
    lines = buf.decode('ascii').splitlines()
    if pin == DT2 and lines.pop(0) != 'path\tbytes\tsha256':
        raise ValueError('header')
    result = {}
    for line in lines:
        path, n, h = line.split('\t')
        if path in result:
            raise ValueError('duplicate')
        result[path] = (int(n), h)
    return result


def verify(table, files):
    if files.keys() != table.keys():
        raise ValueError('coverage')
    for p, b in files.items():
        if (len(b), sha(b)) != table[p]:
            raise ValueError('source ' + p)


def replace_hash(data, before, after):
    a, b = sha(before).encode('ascii'), sha(after).encode('ascii')
    if a == b or data.count(a) != 1:
        raise ValueError('pin occurrence')
    return data.replace(a, b, 1)


def bind(base_tsv, original, dt2_tsv, candidate):
    """Input maps use full logical names, including both distinct R9 trees.
    Return all program bytes and a native, headerless SOFTWARE.tsv.
    Do not use a filename-only merge, or change any existing deployment.
    """
    old = entries(base_tsv, BASE)
    new = entries(dt2_tsv, DT2)
    verify(old, original)
    verify(new, candidate)
    if (len(old), len(new), len(old.keys() & new.keys())) != (56, 18, 13):
        raise ValueError('delta')
    names = {}
    for key in (*LOCAL, *ROLES.values()):
        (names[key],) = [p for p in old if PurePosixPath(p).name == key]
    if any(names[k] in new for k in LOCAL):
        raise ValueError('local scope')
    updated = dict(original)
    updated.update(candidate)
    b = original[names['basis.json']]
    old_refs = json.loads(b)
    expected = dict(old_refs)
    for role, key in ROLES.items():
        p = names[key]
        if p not in new or old_refs[role] != [p, old[p][1]]:
            raise ValueError('role ' + role)
        b = replace_hash(b, original[p], candidate[p])
        expected[role] = [p, new[p][1]]
    if json.loads(b) != expected:
        raise ValueError('basis')
    updated[names['basis.json']] = b
    for name, dependencies in (('meter_r3.py', ('basis.json',)),
                               ('batch_n.py', ('meter_r3.py',)),
                               ('launch_dense.py', LOCAL[:3])):
        blob = original[names[name]]
        for key in dependencies:
            p = names[key]
            blob = replace_hash(blob, original[p], updated[p])
        updated[names[name]] = blob
    changed = {p for p in old if original[p] != updated[p]}
    if changed != (old.keys() & new.keys()) | {names[k] for k in LOCAL}:
        raise ValueError('coverage of changes')
    table = ''.join(f'{p}\t{len(updated[p])}\t{sha(updated[p])}\n'
                    for p in sorted(updated)).encode('ascii')
    return updated, table
