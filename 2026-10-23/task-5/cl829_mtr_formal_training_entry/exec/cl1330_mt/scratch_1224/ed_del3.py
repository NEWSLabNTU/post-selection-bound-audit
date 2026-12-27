from pathlib import Path
p=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/c_drive/template_delete.py'); t=p.read_text('utf-8')
a=t.index('"""Removes the test folders'); b=t.index('import json\n')
t=t[:a]+'''"""Removes the test folders that the MTR WOMD (241) session left in its own scratch folder on C:, the entries of 10 MB (10,000,000 bytes) and more of
LEFT_MTR-WOMD-241_20261224_r2.md. Written 2026-12-24. NOT TO BE RUN before it has been read and the owner has answered; then once.

  delete_c.py check                                    looks at everything, removes nothing, writes nothing; under a minute
  delete_c.py delete <SHA-256 of this file> <file that holds the owner's word, which must be the one character for "delete", nothing else>

It takes some minutes and prints a line for each entry; it must be started without a time limit, and nothing else of the session may work in the folder meanwhile.

What it holds to
  1  Every path stands below, letter by letter. No pattern is expanded. A path must be written exactly as Windows resolves it, lie inside BASE, be no link itself and have none above it.
  2  Links (junctions and symbolic links) are never followed. In a folder that goes, the link itself is removed. A link that leads out of BASE anywhere on its way stops everything
     before anything is removed; one that turns up later stops the rest.
  3  The number of files, folders and links and the bytes of every entry must be what was counted when this file was written; otherwise it stops. Each entry is counted once more right
     before its turn: if something was written into it meanwhile, that entry stays whole and is named, and the next one follows.
  4  The copies on D: of what is worth keeping are read first and compared with their manifest; otherwise it stops.
  5  Before and after: the entries that are there, everything in BASE that is not in the list, by path, size and time, and the free space of C:. What is not in the list is not touched; if
     something of it is gone afterwards, that is said by name. New or changed files there are named as well; they are the work of others.
  6  Once: the receipt is created exclusively before the first removal; if it is there, the script refuses. If the run dies in the middle, the receipt names the entry it was in, and what
     is left is for the owner to decide.
  7  Something in use is tried again for some seconds; if it is still in use it stays, is named, and the rest goes.
The folders it counts are those below the entries and the entries themselves.
Exit 0 all well; 1 stopped, nothing removed; 2 begun, but something is left or not as it should be: see the receipt."""
'''+t[b:]
a=t.index('def rest():'); b=t.index('def kept():')
t=t[:a]+'''def rest():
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


'''+t[b:]
a=t.index('def state():'); b=t.index("if __name__ == '__main__':")
t=t[:a]+'''def state():
    others = rest()
    return dict(at=time.strftime('%Y-%m-%d %H:%M:%S'), entries_there=sum(os.path.lexists(long(x[0])) for x in ENTRIES), not_in_the_list=len(others), free_on_the_drive=shutil.disk_usage(BASE).free), others


def tried(do, p, log):
    """True when it is done. In use: once more after a moment, some times, all in all not more than PATIENCE; then it stays and is named."""
    while True:
        try:
            return do(p) or True
        except FileNotFoundError as e:                   # somebody else took it away
            log['left'].append('%s: %s' % (short(p), type(e).__name__))
            return False
        except OSError as e:
            if type(e) is not PermissionError or log['waited'] >= PATIENCE or log['here'] >= 10:
                log['left'].append('%s: %s' % (short(p), type(e).__name__))
                log['here'] = 0
                return False
            log['waited'] += .5
            log['here'] += 1
            time.sleep(.5)


def remove(p, log, names):
    """One entry, from the bottom up. Each thing is looked at once more right before it goes. names: how many names a file with several still has. True when it is gone."""
    seen = []
    if not tried(lambda q: seen.append(kind(q)), p, log):
        return False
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
            return False
        if not all([remove(q, log, names) for q in below]):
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
        return False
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
    log, well = dict(files=0, folders=0, links=0, left=[], stopped=None, waited=0, here=0), False
    with open(RECEIPT, 'x', encoding='utf-8', newline='\\n') as f:
        def note(**x):
            f.write(json.dumps(x, ensure_ascii=False) + '\\n')
            f.flush()
            os.fsync(f.fileno())
        note(script=me, owner=words, looked_at=found, before=before)
        try:
            for i, (p, *want) in enumerate(ENTRIES, 1):
                note(begins=p, at=time.strftime('%H:%M:%S'))
                written(p)
                got = list(look(p)[:4])
                if got == want:
                    gone = remove(p, log, names)
                else:
                    gone = False
                    log['left'].append('%s: not begun, counted %s, now %s' % (p, want, got))
                note(entry=p, gone=gone and not os.path.lexists(long(p)))
                print('%d of %d %s %s' % (i, len(ENTRIES), 'gone' if gone else 'NOT GONE', p), flush=True)
        except (Stop, OSError, KeyboardInterrupt) as e:
            log['stopped'] = '%s: %s' % (type(e).__name__, e)
        try:
            after, now = state()
            lost = sorted(x for x in others if x not in now)
            new = sorted(x for x in now if now[x] != others.get(x))
            well = not log['stopped'] and not log['left'] and after['entries_there'] == 0 and not lost and all(log[k] == found[k] for k in ('files', 'folders', 'links'))
            note(removed={k: v for k, v in log.items() if k != 'here'}, after=after, not_in_the_list_and_gone=lost, not_in_the_list_new_or_changed=new, well=well)
            print('after', json.dumps(after))
        except (Stop, OSError) as e:
            note(removed={k: v for k, v in log.items() if k != 'here'}, after=None, why='%s: %s' % (type(e).__name__, e), free_on_the_drive=shutil.disk_usage(BASE).free, well=False)
            print('the look afterwards failed:', e)
    print('removed', json.dumps({k: log[k] for k in ('files', 'folders', 'links', 'stopped')}), 'left', len(log['left']), 'all well' if well else 'NOT ALL WELL, see the receipt')
    return 0 if well else 2


'''+t[b:]
t=t.replace("RECEIPT = r'@RECEIPT@'\n","RECEIPT = r'@RECEIPT@'\nWORD = '\\u5220'\nPATIENCE = 60      # seconds in all to wait for things in use\n")
p.write_text(t,'utf-8',newline='\n')
