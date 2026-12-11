"""CL968 supplement 08 item 2: delete the files one heldout extraction wrote, by their exact list, after every reader of
that batch of databases has finished. Written for the post-7b heldout production; in supplement 08 it runs only on a
synthetic directory on the local machine (never on a server).
usage: python3 -I -B cl968_delete_extracted.py --list LIST --root ROOT --zip-dir ZIPDIR --map-dir MAPDIR
                                               --readers-done RECEIPT [--protect DIR]... [--check-only] [--out-json OUT]
  LIST          the extraction log's exact file list: one absolute path per line; empty lines and lines starting with
                '#' are skipped; nothing else is accepted (no glob characters * ? [ ], no directories, no duplicates)
  ROOT          the database extraction directory itself; every listed path must resolve inside it
  ZIPDIR        the package directory; counted and sized at start and end, never touched
  MAPDIR        the shared map directory; protected
  RECEIPT       regular JSON file from the step where the batch's database readers have all finished; its list_sha256
                must equal the SHA-256 of the exact LIST bytes
  --protect     further protected directories; cl968_rehearsal/ and cl968_h5rehearsal/ under the account home are
                always protected (PROTECT_ALWAYS below), whatever is passed
  --check-only  run every check, delete nothing
Refusals (exit 3 = receipt, 4 = list or path check, 6 = protected directory layout): the whole batch is left as it is.
For each listed path, before anything is deleted:
  the path is absolute and normalised (no '.', '..', '//' components); os.path.realpath of it (links followed) lies
  strictly inside realpath(ROOT); lstat says regular file (a link is refused, even one pointing inside ROOT); it is not
  inside any protected directory (ZIPDIR, MAPDIR, the --protect dirs, PROTECT_ALWAYS; each compared by realpath).
ROOT itself must not be, contain or lie inside a protected directory.
Package guard: before and after, the entries under ZIPDIR (walked without following links) with type and size are
recorded; any difference -> exit 5 after the deletions already done are reported (the files themselves are untouched by
this script; a difference means something else changed them).
Deletion: one os.unlink per listed path, in list order, after lstat is checked again for that path; no directory is
removed, no pattern is expanded.
Output: counts and reason codes with list line numbers only (listed paths hold recording names); no path is printed.
--out-json (must not exist; not inside ROOT or a protected dir) gets the same counts and the list's sha256.
"""
import argparse, hashlib, json, os, stat, sys

PROTECT_ALWAYS = ('/home/thsxw/cl968_rehearsal', '/home/thsxw/cl968_h5rehearsal',
                  '/mnt/disk1/thsxw/unitraj_av2_v1/cl968_rehearsal')
GLOB = set('*?[]')


def inside(p, d):
    """p strictly below d (both realpaths)."""
    return p != d and os.path.commonpath([p, d]) == d


def overlap(a, b):
    return a == b or inside(a, b) or inside(b, a)


def zip_state(d):
    out = {}
    for top, dirs, files in os.walk(d, followlinks=False):
        for n in dirs + files:
            p = os.path.join(top, n)
            st = os.lstat(p)
            kind = 'f' if stat.S_ISREG(st.st_mode) else 'l' if stat.S_ISLNK(st.st_mode) else 'd' if stat.S_ISDIR(st.st_mode) else 'o'
            out[os.path.relpath(p, d)] = (kind, st.st_size if kind == 'f' else 0)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    for a in ('--list', '--root', '--zip-dir', '--map-dir', '--readers-done'):
        ap.add_argument(a, required=True)
    ap.add_argument('--protect', action='append', default=[])
    ap.add_argument('--check-only', action='store_true')
    ap.add_argument('--out-json')
    A = ap.parse_args(argv)
    res = {'schema': 'cl965-delete-extracted-v2', 'check_only': A.check_only}

    def finish(code, verdict):
        res['exit'] = code
        res['verdict'] = verdict
        print('DELETE VERDICT: %s (exit %d)' % (verdict, code))
        if A.out_json:
            with open(A.out_json, 'x', encoding='utf-8') as f:
                json.dump(res, f, indent=1, sort_keys=True)
        return code

    # receipt
    try:
        st = os.lstat(A.readers_done)
        ok = stat.S_ISREG(st.st_mode) and st.st_size > 0
    except OSError:
        ok = False
    print('readers-done receipt present: %s' % ok)
    if not ok:
        return finish(3, 'REFUSED: readers-done receipt missing')
    try:
        with open(A.readers_done, encoding='utf-8') as f:
            receipt = json.load(f)
        expected = receipt['list_sha256']
    except (OSError, ValueError, TypeError, KeyError):
        return finish(3, 'REFUSED: readers-done receipt has no valid list digest')
    with open(A.list, 'rb') as f:
        raw = f.read()
    res['list_sha256'] = hashlib.sha256(raw).hexdigest()
    if expected != res['list_sha256']:
        return finish(3, 'REFUSED: readers-done receipt is for a different list')
    # protected layout
    root = os.path.realpath(A.root)
    prot = [os.path.realpath(p) for p in [A.zip_dir, A.map_dir] + A.protect + list(PROTECT_ALWAYS)]
    if A.out_json:
        oj = os.path.realpath(A.out_json)
        if inside(oj, root) or any(inside(oj, p) or oj == p for p in prot):
            return finish(6, 'REFUSED: --out-json inside ROOT or a protected dir')
    bad_layout = sum(1 for p in prot if overlap(root, p))
    print('protected dirs %d; overlapping ROOT %d' % (len(prot), bad_layout))
    if not os.path.isdir(root) or bad_layout:
        return finish(6, 'REFUSED: ROOT missing or overlapping a protected dir')
    # list
    lines = raw.decode('utf-8').split('\n')
    if lines and lines[-1] == '':
        lines = lines[:-1]
    reasons, entries, seen = {}, [], set()
    for i, line in enumerate(lines, 1):
        if not line.strip() or line.startswith('#'):
            continue
        why = None
        if line != line.strip():
            why = 'surrounding blanks'
        elif GLOB & set(line):
            why = 'glob character'
        elif not os.path.isabs(line) or os.path.normpath(line) != line or '//' in line:
            why = 'not absolute and normalised'
        elif line in seen:
            why = 'duplicate'
        else:
            rp = os.path.realpath(line)
            try:
                lst = os.lstat(line)
            except OSError:
                lst = None
            if not inside(rp, root):
                why = 'outside ROOT after links'
            elif any(inside(rp, p) or rp == p for p in prot):
                why = 'inside a protected dir'
            elif lst is None:
                why = 'missing'
            elif stat.S_ISLNK(lst.st_mode):
                why = 'symbolic link'
            elif not stat.S_ISREG(lst.st_mode):
                why = 'not a regular file'
        seen.add(line)
        if why:
            reasons.setdefault(why, []).append(i)
        else:
            entries.append(line)
    res['listed'] = len(entries) + sum(len(v) for v in reasons.values())
    res['refused_by_reason'] = {k: len(v) for k, v in sorted(reasons.items())}
    res['refused_line_numbers_first20'] = {k: v[:20] for k, v in sorted(reasons.items())}
    print('listed paths %d; accepted %d; refused %d' % (res['listed'], len(entries), res['listed'] - len(entries)))
    for k, v in sorted(reasons.items()):
        print('  refused (%s): %d, list lines %s' % (k, len(v), v[:20]))
    if reasons or not entries:
        return finish(4, 'REFUSED: whole batch left in place' if reasons else 'REFUSED: empty list')
    # package guard, start
    z0 = zip_state(A.zip_dir)
    res['zip_entries_start'] = len(z0)
    res['zip_bytes_start'] = sum(s for _, s in z0.values())
    print('package dir at start: entries %d, bytes %d' % (len(z0), res['zip_bytes_start']))
    deleted = 0
    if not A.check_only:
        for p in entries:
            lst = os.lstat(p)
            if not stat.S_ISREG(lst.st_mode) or not inside(os.path.realpath(p), root):
                res['stopped_at_entry'] = deleted + 1
                print('STOP: an entry changed type or place between check and deletion')
                break
            os.unlink(p)
            deleted += 1
    res['deleted'] = deleted
    print('deleted %d of %d' % (deleted, len(entries)))
    z1 = zip_state(A.zip_dir)
    res['zip_entries_end'] = len(z1)
    res['zip_bytes_end'] = sum(s for _, s in z1.values())
    changed = sorted(k for k in set(z0) | set(z1) if z0.get(k) != z1.get(k))
    res['zip_entries_changed'] = len(changed)
    print('package dir at end: entries %d, bytes %d; entries changed %d' % (len(z1), res['zip_bytes_end'], len(changed)))
    if changed:
        return finish(5, 'ERROR: package dir changed during the run')
    if 'stopped_at_entry' in res:
        return finish(7, 'ERROR: stopped before the end of the list')
    return finish(0, 'CHECKED, nothing deleted' if A.check_only else 'DELETED')


if __name__ == '__main__':
    sys.exit(main())
