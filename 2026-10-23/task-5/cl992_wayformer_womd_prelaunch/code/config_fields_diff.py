#!/usr/bin/env python3
"""List the fields of cl94-run-config-v2 files side by side.

usage: config_fields_diff.py CONFIG.json [CONFIG.json ...]
Prints each file's SHA-256 and schema, then one line per field name: 'same' when every file holds the same value, 'DIFFERS'
otherwise, followed by a shortened value per file for differing fields.  Reads the named files; writes nothing."""
import hashlib
import json
import sys


def short(value, width=200):
    text = json.dumps(value, sort_keys=True, ensure_ascii=False)
    return text if len(text) <= width else text[:width] + '...(%d chars)' % len(text)


def main(paths):
    docs = []
    for path in paths:
        with open(path, 'rb') as handle:
            raw = handle.read()
        doc = json.loads(raw.decode('utf-8'))
        fields = doc.get('fields') if isinstance(doc.get('fields'), dict) else {}
        values = {k: (v.get('value') if isinstance(v, dict) else v) for k, v in fields.items()}
        print('FILE %s sha256=%s schema=%s fields=%d top_level=%s' % (path, hashlib.sha256(raw).hexdigest(), doc.get('schema'),
                                                                   len(values), sorted(doc)))
        docs.append(values)
    names = sorted(set().union(*(d.keys() for d in docs)))
    for name in names:
        vals = [d.get(name, '<absent>') for d in docs]
        same = all(v == vals[0] for v in vals)
        print('FIELD %-42s %s' % (name, 'same' if same else 'DIFFERS'))
        if not same:
            for index, value in enumerate(vals):
                print('    [%d] %s' % (index, short(value)))


if __name__ == '__main__':
    main(sys.argv[1:])
