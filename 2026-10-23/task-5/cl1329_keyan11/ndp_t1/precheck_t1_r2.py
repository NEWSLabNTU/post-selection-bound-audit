"""Pre-issue check of a deployed NDPNet T1 code tree (research 11, 2026-12-22).  Standard library only; read-only;
prints names, sizes and digests, never file content.  Supplement SUPP_FIRST_READ_FIELDS_WOMD_20261222.md section A2,
first row: the tree actually deployed must hold the addendum 3c21d155...; without it this check must stop; and every
file the joint step opens is listed and its digest checked, not only that one.

usage: python3 -I -B precheck_t1_r2.py <code root> <FILES.json sha256>
Checks, in order, stopping at the end with exit 1 if anything failed:
  1. FILES.json has the given digest;
  2. every FILES.json entry is a regular file (no link) with its digest; files on disk not listed are named;
  3. the projection stage's own list (projection_bindings.DOCS/CORE/ADAPTER, read as literals, not imported): the
     code files (CORE, ADAPTER) and the addendum must be present with the bound digest; the addendum line is printed
     on its own.  Version r2: the other three DOCS (freeze record, implementation spec, reader amendment) are bound by
     digest only; the code never opens them (only wording() opens a document, the addendum) and the p01 package does
     not hold them, so they are listed as INFO, not required (v1 stopped on them on the good PC tree);
  4. JOINT_OPENED below (files the PC walk saw main.joint open, relative to the code root): each present, listed in
     FILES.json and matching.
Output lines: OK|STOP <check> <path> [detail]; last line RESULT: PASS|STOP <n>.
"""
import ast, hashlib, json, os, sys
from pathlib import Path

DEV35 = 'tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/'
ADDENDUM = DEV35 + 'governing/projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md'
ADDENDUM_SHA = '3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b'
# Version r2: the files the PC walk saw main.joint open (walk_t1_r5q on pcl04, walk_r5q_good01.json, audit hook).
JOINT_OPENED = (
    'tree/cl436_womd_reader_implementation/k31_cl1027/cl1114_h/projection/projected.py',
    ADDENDUM,
    DEV35 + 'frozen/cl485_core.py',
    DEV35 + 'frozen/cl474_core.py',
    DEV35 + 'cl298/cl240_core.py',
)


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def main(root, files_sha):
    root = Path(root)
    stops = []

    def say(ok, check, path, detail=''):
        print(('OK  ' if ok else 'STOP'), check, path, detail)
        if not ok:
            stops.append((check, path))

    fj = root / 'FILES.json'
    say(fj.is_file() and sha(fj) == files_sha, 'files_json', 'FILES.json')
    files = json.loads(fj.read_bytes()) if fj.is_file() else {}
    for rel, h in sorted(files.items()):
        p = root / rel
        good = p.is_file() and not p.is_symlink() and sha(p) == h
        if not good:
            say(False, 'inventory', rel, 'missing' if not p.exists() else 'digest or type')
    on_disk = {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
    for rel in sorted(on_disk - set(files) - {'FILES.json'}):
        say(False, 'unlisted', rel)
    print('OK  ' if not stops else 'INFO', 'inventory', '%d listed, %d on disk' % (len(files), len(on_disk)))
    pb = root / DEV35 / 'womdr/projection_bindings.py'
    bound = {}
    if pb.is_file():
        for node in ast.parse(pb.read_bytes()).body:
            if isinstance(node, ast.Assign) and node.targets[0].id in ('DOCS', 'CORE', 'ADAPTER'):
                v = ast.literal_eval(node.value)
                for item in v.values() if node.targets[0].id == 'DOCS' else v.items():
                    path, h = item
                    bound[DEV35 + path] = h
    say(len(bound) == 9 and bound.get(ADDENDUM) == ADDENDUM_SHA, 'projection_list', 'projection_bindings.py',
        '%d bound files' % len(bound))
    for rel, h in sorted(bound.items()):
        p = root / rel
        if '/governing/' in rel and rel != ADDENDUM:
            print('INFO', 'projection_doc_bound_only', rel, 'present' if p.is_file() else 'not packaged (never opened)')
            continue
        say(p.is_file() and sha(p) == h, 'projection_file', rel, 'missing' if not p.exists() else '')
    p = root / ADDENDUM
    say(p.is_file() and sha(p) == ADDENDUM_SHA, 'ADDENDUM', ADDENDUM, 'present, 3c21d155' if p.is_file() else 'ABSENT')
    for rel in JOINT_OPENED:
        p = root / rel
        say(p.is_file() and rel in files and sha(p) == files[rel], 'joint_opened', rel,
            'missing' if not p.exists() else ('not in FILES.json' if rel not in files else ''))
    print('RESULT:', 'PASS' if not stops else 'STOP %d' % len(stops))
    return 0 if not stops else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[2]))
