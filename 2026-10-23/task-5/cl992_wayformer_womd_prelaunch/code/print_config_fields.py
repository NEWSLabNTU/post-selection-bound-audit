#!/usr/bin/env python3
"""Print named fields of one cl94-run-config-v2 file, each value shortened, with the field's note when the file carries one.

usage: print_config_fields.py CONFIG.json FIELD [FIELD ...]
Reads one file; writes nothing."""
import hashlib
import json
import sys


def short(value, width=420):
    text = json.dumps(value, sort_keys=True, ensure_ascii=False)
    return text if len(text) <= width else text[:width] + '...(%d chars)' % len(text)


def main(path, names):
    with open(path, 'rb') as handle:
        raw = handle.read()
    doc = json.loads(raw.decode('utf-8'))
    print('FILE %s sha256=%s' % (path, hashlib.sha256(raw).hexdigest()))
    fields = doc.get('fields') or {}
    for name in names:
        entry = fields.get(name)
        if not isinstance(entry, dict):
            print('FIELD %s <absent>' % name)
            continue
        print('FIELD %s = %s' % (name, short(entry.get('value'))))
        extra = {k: v for k, v in entry.items() if k != 'value'}
        if extra:
            print('    meta %s' % short(extra, 300))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2:])
