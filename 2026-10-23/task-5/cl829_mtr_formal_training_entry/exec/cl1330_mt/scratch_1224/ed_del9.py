from pathlib import Path
D=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/c_drive')
p=D/'template_delete.py'; t=p.read_text('utf-8')
def ch(*pairs):
    global t
    for a,b in pairs:
        assert t.count(a)==1,(t.count(a),a[:80]); t=t.replace(a,b)
ch(("     before its turn: if something was written into it meanwhile, that entry stays whole and is named, and the next one follows. What is written into it\n     even later stays as well and is named.\n",
    "     before its turn and compared with the first look by path, size and time: if something changed in it meanwhile, that entry stays whole and is named, and the next one follows.\n     What is written into it even later, a new file or an old one, stays as well and is named.\n"),
   ("LEFT_MTR-WOMD-241_20261224_r2.md. Written 2026-12-24. NOT TO BE RUN before it has been read and the owner has answered; then once.","LEFT_MTR-WOMD-241_20261224_r2.md. Written 2026-12-24. NOT TO BE RUN before the delivery of this round is out, this file has been read and the owner has answered; then once."),
   ('''class Stop(Exception):
    pass
''','''class Stop(Exception):
    pass


class Changed(Exception):
    """One thing is not what it was at the count. It stays; the rest goes on."""


def tell(*x):
    """A line on the screen. If nobody reads it any more, the run does not end for that; the receipt has everything."""
    try:
        print(*x, flush=True)
    except (OSError, ValueError):
        pass
'''),
   ('''def look(p):
    """Everything below an entry, no link followed: files, folders, links, bytes, files with several names, all paths. A link that leads out of BASE stops."""
    files = folders = links = size = 0
    names, known = {}, {same(p)}
''','''def mark(k, s):
    """What a thing must still be when it is its turn: a file with the same size and time, a folder, a link."""
    return '%s %d %d' % (k, s.st_size, s.st_mtime_ns) if k == 'file' else k


def look(p):
    """Everything below an entry, no link followed: files, folders, links, bytes, files with several names, all paths with their marks. A link that leads out of BASE stops."""
    files = folders = links = size = 0
    names, known = {}, {same(p): mark(*kind(p))}
'''),
   ("                known.add(same(e.path))\n","                known[same(e.path)] = mark(k, s)\n"),
   ('''def rest():
''','''def whole(known):
    return sha256('\\n'.join('%s %s' % x for x in sorted(known.items())).encode('utf-8', 'surrogatepass')).hexdigest()


def rest():
'''),
   ("            out[short(q)] = '%s %s %s' % (k, s.st_size, s.st_mtime_ns) if k == 'file' else k\n","            out[short(q)] = mark(k, s)\n"),
   ("    n, total, names = kept(), [0, 0, 0, 0], {}\n","    n, total, names, marks = kept(), [0, 0, 0, 0], {}, []\n"),
   ("        *got, more, _ = look(p)\n","        *got, more, known = look(p)\n        marks.append(whole(known))\n"),
   ("second_names=len(names)), {k: x[0] for k, x in names.items()}","second_names=len(names)), {k: x[0] for k, x in names.items()}, marks"),
)
a=t.index("def tried(do, p, log):"); b=t.index("def main(argv):")
t=t[:a]+'''def tried(do, p, log):
    """True when it is done. In use, or a folder whose last file is still on its way out: once more after a moment, ten times at most, all in all not more than PATIENCE;
    then it stays and is named. do() looks at everything anew each time."""
    for turn in range(11):
        try:
            do(p)
            return True
        except Changed:
            log['left'].append('%s: written after the count' % short(p))
            return False
        except OSError as e:
            if not os.path.lexists(long(p)):             # somebody else took it away
                log['vanished'].append(short(p))
                return False
            if turn == 10 or log['waited'] >= PATIENCE or e.winerror not in (2, 3, 5, 32, 145):
                log['left'].append('%s: %s' % (short(p), type(e).__name__))
                return False
            log['waited'] += .5
            time.sleep(.5)


def remove(p, log, names, known):
    """One entry, from the bottom up. Each thing is looked at once more right before it goes. names: how many names a file with several still has;
    known: what was there at the count right before, anything else stays. True when it is gone."""
    def seen(q):
        still(os.path.dirname(q))
        k, s = kind(q)
        if known.get(same(q)) != mark(k, s):
            raise Changed
        return k, s

    def names_in(q):
        below[:] = []
        if seen(q)[0] == 'dir':
            with os.scandir(long(q)) as it:
                below[:] = [e.path for e in it]

    def go(q):
        k, s = seen(q)
        if k == 'link':
            for x in leads(q):
                need(inside(x, BASE), 'a link that leads out: %s -> %s' % (short(q), x))
        key = (s.st_dev, s.st_ino)
        need(k != 'file' or s.st_nlink <= names.get(key, 1), 'a file got another name since it was looked at: ' + short(q))
        if k != 'link' and s.st_file_attributes & stat.FILE_ATTRIBUTE_READONLY:
            os.chmod(long(q), stat.S_IWRITE)
        (os.rmdir if s.st_file_attributes & stat.FILE_ATTRIBUTE_DIRECTORY else os.unlink)(long(q))      # of a link the link itself, not what it leads to
        log[{'dir': 'folders', 'file': 'files', 'link': 'links'}[k]] += 1
        if k == 'file' and key in names:
            names[key] -= 1
    below = []
    if known.get(same(p)) in ('dir', None) and not tried(names_in, p, log):
        return not os.path.lexists(long(p))
    if not all([remove(q, log, names, known) for q in below]):
        return False                                     # it is not empty: it stays, for what is named already
    return tried(go, p, log) or not os.path.lexists(long(p))


'''+t[b:]
a=t.index("        found, names = check()"); 
t=t[:a]+'''        found, names, marks = check()
        before, others = state()
    except BaseException as e:
        tell('STOPPED, nothing removed: %s: %s' % (type(e).__name__, e))
        return 1
    tell('looked at', json.dumps(found))
    tell('before', json.dumps(before))
    if argv[0] == 'check':
        tell('check only, nothing removed')
        return 0
    log = dict(files=0, folders=0, links=0, left=[], vanished=[], stopped=None, waited=0)
    try:
        f = open(RECEIPT, 'xb')
    except OSError as e:
        tell('STOPPED, nothing removed: no receipt: %s' % e)
        return 1

    def note(**x):
        f.write((json.dumps(x, ensure_ascii=False) + '\\n').encode('utf-8', 'backslashreplace'))
        f.flush()
        os.fsync(f.fileno())
    try:
        note(script=me, owner=words, looked_at=found, before=before)
        for i, ((p, *want), was) in enumerate(zip(ENTRIES, marks), 1):
            note(begins=p, at=time.strftime('%H:%M:%S'))
            got, gone = [], False
            if tried(lambda q: got.__setitem__(slice(None), (written(q), *look(q))[1:]), p, log):
                if got[:4] == want and whole(got[5]) == was:
                    gone = remove(p, log, names, got[5])
                else:
                    log['left'].append('%s: not begun, counted %s, now %s%s' % (p, want, got[:4], '' if got[:4] != want else ', but something in it is another size or time'))
            gone = gone and not os.path.lexists(long(p))
            note(entry=p, gone=gone)
            tell('%d of %d %s %s' % (i, len(ENTRIES), 'gone' if gone else 'NOT GONE', p))
    except BaseException as e:                           # whatever it is, the receipt gets its end
        log['stopped'] = '%s: %s' % (type(e).__name__, e)
    end = dict(removed=log, after=None, well=False)
    for _ in range(5):                                   # something beside the list may be in use for a moment
        try:
            after, now = state()
            lost, new = sorted(x for x in others if x not in now), sorted(x for x in now if now[x] != others.get(x))
            well = not log['stopped'] and not log['left'] and not log['vanished'] and after['entries_there'] == 0 and not lost and all(log[k] == found[k] for k in ('files', 'folders', 'links'))
            end = dict(removed=log, after=after, not_in_the_list_and_gone=lost, not_in_the_list_new_or_changed=new, well=well)
            break
        except BaseException as e:
            end.update(why='the look afterwards failed: %s: %s' % (type(e).__name__, e), free_on_the_drive=shutil.disk_usage(BASE).free)
            time.sleep(1)
    try:
        note(**end)
        f.close()
    except BaseException as e:
        end['well'] = False
        tell('the receipt could not be closed: %s: %s' % (type(e).__name__, e))
    tell('after', json.dumps(end['after']), end.get('why', '') if end['after'] is None else '')
    tell('removed', json.dumps({k: log[k] for k in ('files', 'folders', 'links', 'stopped')}), 'left', len(log['left']), 'taken by others', len(log['vanished']), 'all well' if end['well'] else 'NOT ALL WELL, see the receipt')
    return 0 if end['well'] else 2


if __name__ == '__main__':
    os._exit(main(sys.argv[1:]))                         # every line is flushed already; a reader that is gone does not change the exit code
'''
p.write_text(t,'utf-8',newline='\n')
