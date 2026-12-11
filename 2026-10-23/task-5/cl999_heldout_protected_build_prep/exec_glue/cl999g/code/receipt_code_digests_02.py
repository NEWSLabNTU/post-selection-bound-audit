"""CL999G supplement 02 section 1, version 02: print only the code-digest fields of build receipt JSON files.

Supersedes receipt_code_digests_01.py (179ed0db, kept): v01 did not treat keys naming 'entry' as code, so the driver
field entry_sha256 (run_cl133_b1.py, see the held-out writer identity in exec_build/cl999d/records/
w2_241_walk_console.txt) was skipped and reported NOT FOUND (record #6506).  The pass rule is unchanged: both bound
digests must be among the code-digest fields.

Usage: receipt_code_digests_02.py RECEIPT.json [RECEIPT2.json ...]

A 64-hex string value is printed only when it is a code digest:
  - its own JSON path names code (writer, driver, entry, code, script, provenance_base, '.py'), or
  - a sibling string value in the same object ends in '.py' (a {path, sha256} record), or
  - its key ends in '.py' (a {name.py: sha256} mapping).
Nothing else is printed.  Then, for the top-level writer-identity fields, each value is compared with the value the
held-out protected build (CL999C) recorded for the same field.
"""
import json
import re
import sys

HEX64 = re.compile(r'^[0-9a-f]{64}$')
CODE_WORDS = ('writer', 'driver', 'entry', 'code', 'script', 'provenance_base', '.py')
BOUND = {
    '651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7': 'writer base_dataset_provenance_cl133.py',
    '00180434764001f3ff3276c906fb19a6e44f01db6a77dc25bec3e82a4d7757d0': 'driver run_cl133_b1.py',
}
HELDOUT_IDENTITY = {
    'cl61_entry_sha256': 'e7f999e01b81b05f3f9ed730a1b226de112078fe29493c7157bdab6b36f23e0f',
    'entry_sha256': '00180434764001f3ff3276c906fb19a6e44f01db6a77dc25bec3e82a4d7757d0',
    'provenance_base_sha256': '651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7',
    'writer_sha256': '74afc0e0ab19a556c31a64ed2f104ad7385ad2f24884650aa6542d7e48779e9c',
}


def is_code_path(path):
    low = '/'.join(str(p) for p in path).lower()
    return any(w in low for w in CODE_WORDS)


def walk(node, path, out):
    if isinstance(node, dict):
        py_names = [v for v in node.values() if isinstance(v, str) and v.endswith('.py')]
        for key, value in node.items():
            here = path + [key]
            if isinstance(value, str) and HEX64.match(value):
                if is_code_path(here) or py_names or str(key).endswith('.py'):
                    out.append(('/'.join(str(p) for p in here), value, py_names))
            else:
                walk(value, here, out)
    elif isinstance(node, list):
        for i, value in enumerate(node):
            here = path + [i]
            if isinstance(value, str) and HEX64.match(value):
                if is_code_path(here):
                    out.append(('/'.join(str(p) for p in here), value, []))
            else:
                walk(value, here, out)


def main(argv):
    if len(argv) < 2:
        print('usage: receipt_code_digests_02.py RECEIPT.json [...]')
        return 3
    all_found = []
    for name in argv[1:]:
        print('== %s' % name)
        try:
            with open(name, 'rb') as handle:
                data = json.loads(handle.read().decode('utf-8'))
        except (OSError, ValueError) as exc:
            print('not readable as JSON: %s' % type(exc).__name__)
            continue
        found = []
        walk(data, [], found)
        for jpath, value, py_names in found:
            names = (' (sibling .py: %s)' % ', '.join(py_names)) if py_names else ''
            print('code digest %s = %s%s' % (jpath, value, names))
        print('code digests in this file: %d' % len(found))
        if isinstance(data, dict):
            for field, held in HELDOUT_IDENTITY.items():
                if field in data:
                    state = 'SAME as held-out build' if data[field] == held else 'DIFFERENT from held-out build'
                    print('identity field %s: %s' % (field, state))
                else:
                    print('identity field %s: absent at top level' % field)
        all_found.extend(value for _, value, _ in found)
    for value, label in BOUND.items():
        print('bound %s %s: %s' % (label, value[:8], 'FOUND' if value in all_found else 'NOT FOUND'))
    others = sorted(set(v for v in all_found if v not in BOUND))
    print('other code digests: %d' % len(others))
    ok = all(v in all_found for v in BOUND)
    print('RECEIPT CODE DIGESTS %s' % ('SAME' if ok else 'DIFFERENT OR INCOMPLETE'))
    return 0 if ok else 2


if __name__ == '__main__':
    sys.exit(main(sys.argv))
