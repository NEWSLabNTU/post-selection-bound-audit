"""Removes the test folders that the MTR WOMD (241) session left in its own scratch folder on C:, the entries of 10 MB and more of LEFT_MTR-WOMD-241_20261224_r2.md.
Written 2026-12-24. NOT TO BE RUN before the owner has read it and has said so; then once.

  delete_c.py check                                    looks at everything, removes nothing, writes nothing
  delete_c.py delete <SHA-256 of this file> <file with the owner's words>

What it holds to
  1  Every path stands below, letter by letter. No pattern is expanded. A path must be written exactly as Windows resolves it, lie inside BASE, be no link itself and have none above it.
  2  Links (junctions and symbolic links) are never followed. In a folder that goes, the link itself is removed. A link that leads out of BASE stops everything before anything is removed.
  3  The number of files, folders and links and the bytes of every entry must be what was counted when this file was written; otherwise something was changed since, and it stops.
  4  The copies on D: of what is worth keeping are read first and compared with their manifest; otherwise it stops.
  5  Before and after: the entries that are there, the files in BASE inside and outside of the entries, the free space of C:. What is not in the list must be the same afterwards.
  6  Once: the receipt is created exclusively before the first removal; if it is there, the script refuses.
Exit 0 all well; 1 stopped, nothing removed; 2 removed, but something is left or not as it should be: see the receipt."""
import json
import os
import shutil
import stat
import sys
import time
from hashlib import sha256
from pathlib import Path

BASE = r'D:\nothing'
KEPT = r'D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt\from_c_1224'      # the folder with the copies on D: and its MANIFEST.tsv
KEPT_SHA = '3335e8d389c225f60b6791860e11615608a511443b93dd967088961fe20f4916'
RECEIPT = r'D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt\c_drive\DELETE_RECEIPT.jsonl'
# path, files, folders below it, links, bytes
ENTRIES = [
    (r'D:\nothing\here', 0, 0, 0, 0),
]


class Stop(Exception):
    pass


def need(ok, why):
    if not ok:
        raise Stop(why)


def long(p):
    """The same path in the form that takes more than 260 letters and that Windows does not rewrite."""
    return p if p.startswith('\\\\?\\') else '\\\\?\\' + p


def short(p):
    return p[4:] if p.startswith('\\\\?\\') else p


def same(p):
    return os.path.normcase(short(p))


def inside(p, base):
    p, base = same(p), same(base)
    return p != base and p.startswith(base + '\\')


def kind(p):
    """dir, file or link, by the entry itself. Anything else that Windows would lead elsewhere stops."""
    s = os.lstat(long(p))
    if s.st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT:
        need(s.st_reparse_tag in (stat.IO_REPARSE_TAG_SYMLINK, stat.IO_REPARSE_TAG_MOUNT_POINT), 'a reparse point of another kind: ' + short(p))
        return 'link', s
    if stat.S_ISDIR(s.st_mode):
        return 'dir', s
    need(stat.S_ISREG(s.st_mode), 'neither folder nor file: ' + short(p))
    return 'file', s


def leads(p):
    """Where a link leads, by its own text and at the end of the chain."""
    t = short(os.readlink(long(p)))
    if not os.path.isabs(t):
        t = os.path.join(os.path.dirname(short(p)), t)
    return os.path.normpath(t), short(os.path.realpath(long(p)))


def written(p):
    """The path itself, before anything below it is looked at."""
    need(os.path.isabs(p) and p[1:3] == ':\\' and '/' not in p and not set(p[2:]) & set('*?<>|":'), 'not a plain absolute path: ' + p)
    need(os.path.normpath(p) == p and not any(x in ('', '.', '..') or x != x.rstrip(' .') for x in p.split('\\')[1:]), 'not in its normal form: ' + p)
    need(os.path.lexists(long(p)), 'not there: ' + p)
    q = p
    while len(q) > 3:
        need(kind(q)[0] != 'link', 'a link in the path: ' + q)
        q = os.path.dirname(q)
    need(same(os.path.realpath(p)) == same(p), 'resolves to another place: ' + p)


def look(p):
    """Everything below an entry, no link followed: files, folders, links, bytes. A link that leads out of BASE stops."""
    files = folders = links = size = 0
    names = {}
    todo = [long(p)] if kind(p)[0] == 'dir' else []
    if not todo:
        return 1, 0, 0, kind(p)[1].st_size, names
    while todo:
        with os.scandir(todo.pop()) as it:
            for e in it:
                k, s = kind(e.path)
                if k == 'link':
                    for t in leads(e.path):
                        need(inside(t, BASE), 'a link that leads out: %s -> %s' % (short(e.path), t))
                    links += 1
                elif k == 'dir':
                    folders += 1
                    todo.append(e.path)
                else:
                    files += 1
                    size += s.st_size
                    if s.st_nlink > 1:
                        x = names.setdefault((s.st_dev, s.st_ino), [s.st_nlink, 0, short(e.path)])
                        x[1] += 1
    return files, folders, links, size, names


def rest():
    """The files of BASE that are not in the list, as one digest of path, size and time: this must not change."""
    out, listed, todo = [], {same(x[0]) for x in ENTRIES}, [long(BASE)]
    while todo:
        with os.scandir(todo.pop()) as it:
            for e in it:
                if same(e.path) in listed:
                    continue
                k, s = kind(e.path)
                if k == 'dir':
                    todo.append(e.path)
                out.append('%s\t%s\t%s\t%s' % (short(e.path), k, s.st_size if k == 'file' else '-', s.st_mtime_ns if k == 'file' else '-'))
    return len(out), sha256('\n'.join(sorted(out)).encode('utf-8', 'surrogatepass')).hexdigest()


def kept():
    """What was copied to D:, read once more and compared."""
    m = Path(KEPT) / 'MANIFEST.tsv'
    b = m.read_bytes()
    need(sha256(b).hexdigest() == KEPT_SHA, 'the manifest of the copies on D: is another one')
    n = 0
    for x in b.decode('utf-8').splitlines()[1:]:
        h, _, _, p, _, equal = x.split('\t')
        with open(long(str(Path(KEPT) / p)), 'rb') as f:
            need(equal == 'yes' and sha256(f.read()).hexdigest() == h, 'a copy on D: is not what the manifest says: ' + p)
        n += 1
    return n


def check():
    need(same(os.path.realpath(BASE)) == same(BASE), 'BASE resolves to another place')
    written(BASE)
    seen = [same(x[0]) for x in ENTRIES]
    need(len(set(seen)) == len(seen) and ENTRIES, 'a path stands twice, or none')
    for p, *_ in ENTRIES:
        need(inside(p, BASE), 'not inside BASE: ' + p)
        written(p)
        need(not any(inside(p, q[0]) for q in ENTRIES), 'inside another entry: ' + p)
    n, total, names = kept(), [0, 0, 0, 0], {}
    for p, *want in ENTRIES:
        *got, more = look(p)
        need(got == want, 'changed since the list was written: %s, counted %s, now %s' % (p, want, got))
        total = [a + b for a, b in zip(total, got)]
        for k, (links, here, path) in more.items():
            names.setdefault(k, [links, 0, path])[1] += here
    out = [x for x in names.values() if x[0] != x[1]]
    need(not out, 'a file has a second name outside of the list, %d of them: %s' % (len(out), out[0][2] if out else ''))
    return dict(entries=len(ENTRIES), files=total[0], folders=total[1] + sum(kind(x[0])[0] == 'dir' for x in ENTRIES), links=total[2], bytes=total[3], copies_on_D=n, second_names=len(names))


def state():
    n, h = rest()
    return dict(at=time.strftime('%Y-%m-%d %H:%M:%S'), entries_there=sum(os.path.lexists(long(x[0])) for x in ENTRIES), not_in_the_list=n, digest_of_these=h, free_on_the_drive=shutil.disk_usage(BASE).free)


def remove(p, log):
    """One entry, from the bottom up. Each thing is looked at once more right before it goes."""
    k, s = kind(p)
    if k == 'link':
        for t in leads(p):
            need(inside(t, BASE), 'a link that leads out: %s -> %s' % (short(p), t))
        (os.rmdir if s.st_file_attributes & stat.FILE_ATTRIBUTE_DIRECTORY else os.unlink)(long(p))      # the link, not what it leads to
        log['links'] += 1
        return
    if k == 'dir':
        with os.scandir(long(p)) as it:
            below = [e.path for e in it]
        for q in below:
            remove(q, log)
    try:
        if s.st_file_attributes & stat.FILE_ATTRIBUTE_READONLY:
            os.chmod(long(p), stat.S_IWRITE)
        (os.rmdir if k == 'dir' else os.unlink)(long(p))
        log['folders' if k == 'dir' else 'files'] += 1
    except OSError as e:                                 # in use, or its folder is not empty because of that: it stays and is named
        log['left'].append('%s: %s' % (short(p), type(e).__name__))


def main(argv):
    try:
        need(argv in (['check'],) or len(argv) == 3 and argv[0] == 'delete', 'usage')
        if argv[0] == 'delete':
            me = sha256(Path(__file__).read_bytes()).hexdigest()
            need(argv[1] == me, 'this file is not the one that was approved: it is ' + me)
            words = Path(argv[2]).read_text('utf-8').strip()
            need(words, 'no words of the owner')
            need(not os.path.lexists(RECEIPT), 'it has been run before: ' + RECEIPT)
        found = check()
        before = state()
    except (Stop, OSError, ValueError) as e:
        print('STOPPED, nothing removed:', e)
        return 1
    print('looked at', json.dumps(found))
    print('before', json.dumps(before))
    if argv[0] == 'check':
        print('check only, nothing removed')
        return 0
    log = dict(files=0, folders=0, links=0, left=[], stopped=None)
    with open(RECEIPT, 'x', encoding='utf-8', newline='\n') as f:
        def note(**x):
            f.write(json.dumps(x, ensure_ascii=False) + '\n')
            f.flush()
            os.fsync(f.fileno())
        note(script=argv[1], owner=words, looked_at=found, before=before)
        try:
            for p, *_ in ENTRIES:
                written(p)
                remove(p, log)
                note(entry=p, gone=not os.path.lexists(long(p)))
        except (Stop, OSError) as e:
            log['stopped'] = str(e)
        after = state()
        well = not log['stopped'] and not log['left'] and after['entries_there'] == 0 and all(log[k] == found[k] for k in ('files', 'folders', 'links')) \
            and (after['not_in_the_list'], after['digest_of_these']) == (before['not_in_the_list'], before['digest_of_these'])
        note(removed=log, after=after, well=well)
    print('after', json.dumps(after))
    print('removed', json.dumps(dict(log, left=len(log['left']))), 'all well' if well else 'NOT ALL WELL, see the receipt')
    return 0 if well else 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
