"""Removes the test folders that the MTR WOMD (241) session left in its own scratch folder on C:, the entries of 10 MB (10,000,000 bytes) and more of
LEFT_MTR-WOMD-241_20261224_r2.md. Written 2026-12-24. NOT TO BE RUN before it has been read and the owner has answered; then once.

  delete_c.py check                                    looks at everything, removes nothing, writes nothing; under a minute
  delete_c.py delete <SHA-256 of this file> <file that holds the owner's word, which must be the one character for "delete", nothing else>

It takes some minutes and prints a line for each entry; it must be started without a time limit, and nothing else of the session may work in the folder meanwhile.

What it holds to
  1  Every path stands below, letter by letter. No pattern is expanded. A path must be written exactly as Windows resolves it, lie inside BASE, be no link itself and have none above it.
  2  Links (junctions and symbolic links) are never followed. In a folder that goes, the link itself is removed. A link that leads out of BASE anywhere on its way stops everything
     before anything is removed; one that turns up later stops the rest.
  3  The number of files, folders and links and the bytes of every entry must be what was counted when this file was written; otherwise it stops. Each entry is counted once more right
     before its turn: if something was written into it meanwhile, that entry stays whole and is named, and the next one follows. What is written into it
     even later stays as well and is named.
  4  The copies on D: of what is worth keeping are read first and compared with their manifest; otherwise it stops.
  5  Before and after: the entries that are there, everything in BASE that is not in the list, by path, size and time, and the free space of C:. What is not in the list is not touched; if
     something of it is gone afterwards, that is said by name. New or changed files there are named as well; they are the work of others.
  6  Once: the receipt is created exclusively before the first removal; if it is there, the script refuses. If the run dies in the middle, the receipt names the entry it was in, and what
     is left is for the owner to decide.
  7  Something in use is tried again for some seconds; if it is still in use it stays, is named, and the rest goes.
The folders it counts are those below the entries and the entries themselves.
Exit 0 all well; 1 stopped, nothing removed; 2 begun, but something is left or not as it should be: see the receipt."""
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
RECEIPT = r'D:\nothing\RECEIPT.jsonl'
WORD = '\u5220'
PATIENCE = 60      # seconds in all to wait for things in use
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


def aim(p):
    """What the text of a link names, whether that is there or not."""
    t = os.readlink(long(p))
    s = short(t)
    need(s[1:3] == ':\\' or s == t and not t.startswith('\\'), 'a link that leads to a volume or a share: %s -> %s' % (short(p), t))
    return os.path.normpath(s if s[1:3] == ':\\' else os.path.join(os.path.dirname(short(p)), s))


def leads(p):
    """Every place on the way of a link: what it names, what each further link on that path names, and the end; also when the end is not there any more."""
    out = [aim(p)]
    while len(out) < 64:
        at, step = out[-1][:3], None
        for x in out[-1][3:].split('\\'):
            at = os.path.join(at, x)
            if not os.path.lexists(long(at)):
                break
            if kind(at)[0] == 'link':
                step = at
                break
        if step is None:
            return out + [short(os.path.realpath(long(p)))]
        out.append(os.path.normpath(os.path.join(aim(step), out[-1][len(step) + 1:])))
    raise Stop('a chain of links without an end: ' + short(p))


def still(folder):
    """Right before anything in a folder goes: the folder is still the one of this path, no part of it was turned into a link since."""
    need(same(os.path.realpath(long(folder))) == same(folder), 'the folder leads to another place now: ' + short(folder))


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
    """Everything below an entry, no link followed: files, folders, links, bytes, files with several names, all paths. A link that leads out of BASE stops."""
    files = folders = links = size = 0
    names, known = {}, {same(p)}
    todo = [long(p)] if kind(p)[0] == 'dir' else []
    if not todo:
        s = kind(p)[1]
        if s.st_nlink > 1:
            names[(s.st_dev, s.st_ino)] = [s.st_nlink, 1, p]
        return 1, 0, 0, s.st_size, names, known
    while todo:
        with os.scandir(todo.pop()) as it:
            for e in it:
                k, s = kind(e.path)
                known.add(same(e.path))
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
    return files, folders, links, size, names, known


def rest():
    """Everything of BASE that is not in the list: path -> kind, size and time of a file."""
    out, listed, todo = {}, {same(x[0]) for x in ENTRIES}, [long(BASE)]
    while todo:
        try:
            with os.scandir(todo.pop()) as it:
                here = [e.path for e in it if same(e.path) not in listed]
        except FileNotFoundError:                        # gone since its parent was listed: somebody else's work
            continue
        for q in here:
            try:
                k, s = kind(q)
            except FileNotFoundError:
                continue
            out[short(q)] = '%s %s %s' % (k, s.st_size, s.st_mtime_ns) if k == 'file' else k
            if k == 'dir':
                todo.append(q)
    return out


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
        *got, more, _ = look(p)
        need(got == want, 'changed since the list was written: %s, counted %s, now %s' % (p, want, got))
        total = [a + b for a, b in zip(total, got)]
        for k, (links, here, path) in more.items():
            names.setdefault(k, [links, 0, path])[1] += here
    out = [x for x in names.values() if x[0] != x[1]]
    need(not out, 'a file has a second name outside of the list, %d of them: %s' % (len(out), out[0][2] if out else ''))
    return dict(entries=len(ENTRIES), files=total[0], folders=total[1] + sum(kind(x[0])[0] == 'dir' for x in ENTRIES), links=total[2], bytes=total[3], copies_on_D=n, second_names=len(names)), {k: x[0] for k, x in names.items()}


def state():
    others = rest()
    return dict(at=time.strftime('%Y-%m-%d %H:%M:%S'), entries_there=sum(os.path.lexists(long(x[0])) for x in ENTRIES), not_in_the_list=len(others), free_on_the_drive=shutil.disk_usage(BASE).free), others


def tried(do, p, log):
    """True when it is done. In use, or a folder whose last file is still on its way out: once more after a moment, some times, all in all not more than PATIENCE; then it stays and is named."""
    while True:
        try:
            return do(p) or True
        except FileNotFoundError:                        # somebody else took it away
            log['vanished'].append(short(p))
            log['here'] = 0
            return False
        except OSError as e:
            if e.winerror not in (5, 32, 145) or log['waited'] >= PATIENCE or log['here'] >= 10:
                log['left'].append('%s: %s' % (short(p), type(e).__name__))
                log['here'] = 0
                return False
            log['waited'] += .5
            log['here'] += 1
            time.sleep(.5)


def remove(p, log, names, known):
    """One entry, from the bottom up. Each thing is looked at once more right before it goes. names: how many names a file with several still has;
    known: what was there at the count right before, anything else stays. True when it is gone."""
    if same(p) not in known:
        log['left'].append('%s: written after the count' % short(p))
        return False
    seen = []
    if not tried(lambda q: seen.append(kind(q)), p, log):
        return not os.path.lexists(long(p))
    k, s = seen[0]
    still(os.path.dirname(p))
    if k == 'link':
        for t in leads(p):
            need(inside(t, BASE), 'a link that leads out: %s -> %s' % (short(p), t))
    if k == 'dir':
        below = []

        def names_in(q):
            with os.scandir(long(q)) as it:
                below[:] = [e.path for e in it]
        if not tried(names_in, p, log):
            return not os.path.lexists(long(p))
        if not all([remove(q, log, names, known) for q in below]):
            return False                                 # it is not empty: it stays, for what is named already
        still(p)
    key = (s.st_dev, s.st_ino)
    need(k != 'file' or s.st_nlink == names.get(key, 1), 'a file got another name since it was looked at: ' + short(p))

    def go(q):
        if k != 'link' and s.st_file_attributes & stat.FILE_ATTRIBUTE_READONLY:
            os.chmod(long(q), stat.S_IWRITE)
        (os.rmdir if s.st_file_attributes & stat.FILE_ATTRIBUTE_DIRECTORY else os.unlink)(long(q))      # of a link the link itself, not what it leads to
    log['here'] = 0
    if not tried(go, p, log):
        return not os.path.lexists(long(p))
    log[{'dir': 'folders', 'file': 'files', 'link': 'links'}[k]] += 1
    if k == 'file' and key in names:
        names[key] -= 1
    return True


def main(argv):
    try:
        need(argv in (['check'],) or len(argv) == 3 and argv[0] == 'delete', 'usage')
        if argv[0] == 'delete':
            me = sha256(Path(__file__).read_bytes()).hexdigest()
            need(argv[1].lower() == me, 'this file is not the one that was approved: it is ' + me)
            words = Path(argv[2]).read_text('utf-8-sig').strip()
            need(words == WORD, "the owner's word is another one")
            need(not os.path.lexists(RECEIPT), 'it has been run before: ' + RECEIPT)
        found, names = check()
        before, others = state()
    except (Stop, OSError, ValueError) as e:
        print('STOPPED, nothing removed:', e)
        return 1
    print('looked at', json.dumps(found))
    print('before', json.dumps(before), flush=True)
    if argv[0] == 'check':
        print('check only, nothing removed')
        return 0
    log, well = dict(files=0, folders=0, links=0, left=[], vanished=[], stopped=None, waited=0, here=0), False
    with open(RECEIPT, 'x', encoding='utf-8', newline='\n') as f:
        def note(**x):
            f.write(json.dumps(x, ensure_ascii=False) + '\n')
            f.flush()
            os.fsync(f.fileno())
        note(script=me, owner=words, looked_at=found, before=before)
        try:
            for i, (p, *want) in enumerate(ENTRIES, 1):
                note(begins=p, at=time.strftime('%H:%M:%S'))
                written(p)
                got = []
                if not tried(lambda q: got.extend(look(q)), p, log):
                    gone = False
                elif got[:4] == want:
                    gone = remove(p, log, names, got[5])
                else:
                    gone = False
                    log['left'].append('%s: not begun, counted %s, now %s' % (p, want, got[:4]))
                note(entry=p, gone=gone and not os.path.lexists(long(p)))
                print('%d of %d %s %s' % (i, len(ENTRIES), 'gone' if gone else 'NOT GONE', p), flush=True)
        except (Stop, OSError, KeyboardInterrupt) as e:
            log['stopped'] = '%s: %s' % (type(e).__name__, e)
        try:
            after, now = state()
            lost = sorted(x for x in others if x not in now)
            new = sorted(x for x in now if now[x] != others.get(x))
            well = not log['stopped'] and not log['left'] and not log['vanished'] and after['entries_there'] == 0 and not lost and all(log[k] == found[k] for k in ('files', 'folders', 'links'))
            note(removed={k: v for k, v in log.items() if k != 'here'}, after=after, not_in_the_list_and_gone=lost, not_in_the_list_new_or_changed=new, well=well)
            print('after', json.dumps(after))
        except (Stop, OSError) as e:
            note(removed={k: v for k, v in log.items() if k != 'here'}, after=None, why='%s: %s' % (type(e).__name__, e), free_on_the_drive=shutil.disk_usage(BASE).free, well=False)
            print('the look afterwards failed:', e)
    print('removed', json.dumps({k: log[k] for k in ('files', 'folders', 'links', 'stopped')}), 'left', len(log['left']), 'taken by others', len(log['vanished']), 'all well' if well else 'NOT ALL WELL, see the receipt')
    return 0 if well else 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
