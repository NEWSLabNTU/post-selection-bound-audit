"""CL715 s20 (local, read-only): print the key structure of the local copy of report_P7.json (already read and listed in the stage
report, section 8) to plan the three-system step: top-level keys, per-policy keys, and the keys and value types under
mean_of_systems / theta-like entries. Prints key names and types, and for leaf dicts with value/band only the field names.
usage: python -E -s -B s20_p7_structure.py PATH
"""
import hashlib
import json
import sys


def walk(obj, path, depth, out):
    if depth > 5:
        return
    if isinstance(obj, dict):
        keys = list(obj.keys())
        out.append('%s: dict(%d) keys=%s' % (path, len(keys), keys[:25]))
        for k in keys[:25]:
            if k in ('20261006', '20261008'):
                continue  # per-system entries repeat the 20261007 structure
            walk(obj[k], path + '/' + str(k), depth + 1, out)
    elif isinstance(obj, list):
        out.append('%s: list(%d) first=%s' % (path, len(obj), type(obj[0]).__name__ if obj else None))
    else:
        out.append('%s: %s' % (path, type(obj).__name__))


def main():
    p = sys.argv[1]
    raw = open(p, 'rb').read()
    print('sha256', hashlib.sha256(raw).hexdigest(), 'bytes', len(raw))
    d = json.loads(raw.decode('utf-8'))
    out = []
    walk(d, '', 0, out)
    for line in out:
        print(line[:400])


if __name__ == '__main__':
    if sys.stdout.encoding and sys.stdout.encoding.lower() not in ('utf-8', 'utf8'):
        sys.stdout.reconfigure(errors='backslashreplace')
    main()
