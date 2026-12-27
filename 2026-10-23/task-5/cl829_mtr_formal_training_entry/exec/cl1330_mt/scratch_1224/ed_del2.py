from pathlib import Path
D=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/c_drive')
def ch(n,*pairs):
    p=D/n; t=p.read_text('utf-8')
    for a,b in pairs:
        assert t.count(a)==1,(n,t.count(a),a[:70]); t=t.replace(a,b)
    p.write_text(t,'utf-8',newline='\n')
ch('template_delete.py',
('''def leads(p):
    """Where a link leads, by its own text and at the end of the chain."""
    t = short(os.readlink(long(p)))
    if not os.path.isabs(t):
        t = os.path.join(os.path.dirname(short(p)), t)
    return os.path.normpath(t), short(os.path.realpath(long(p)))
''','''def aim(p):
    """What the text of a link names, whether that is there or not."""
    t = os.readlink(long(p))
    s = short(t)
    need(s[1:3] == ':\\\\' or s == t and not t.startswith('\\\\'), 'a link that leads to a volume or a share: %s -> %s' % (short(p), t))
    return os.path.normpath(s if s[1:3] == ':\\\\' else os.path.join(os.path.dirname(short(p)), s))


def leads(p):
    """Every place on the way of a link: what it names, what each further link on that path names, and the end; also when the end is not there any more."""
    out = [aim(p)]
    while len(out) < 64:
        at, step = out[-1][:3], None
        for x in out[-1][3:].split('\\\\'):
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
'''),
("    if not todo:\n        return 1, 0, 0, kind(p)[1].st_size, names\n","    if not todo:\n        s = kind(p)[1]\n        if s.st_nlink > 1:\n            names[(s.st_dev, s.st_ino)] = [s.st_nlink, 1, p]\n        return 1, 0, 0, s.st_size, names\n"),
("copies_on_D=n, second_names=len(names))\n","copies_on_D=n, second_names=len(names)), {k: x[0] for k, x in names.items()}\n"),
('def remove(p, log):\n    """One entry, from the bottom up. Each thing is looked at once more right before it goes."""\n    k, s = kind(p)\n','''def remove(p, log, names):
    """One entry, from the bottom up. Each thing is looked at once more right before it goes. names: how many names a file with several still has."""
    k, s = kind(p)
    still(os.path.dirname(p))
'''),
('''        (os.rmdir if s.st_file_attributes & stat.FILE_ATTRIBUTE_DIRECTORY else os.unlink)(long(p))      # the link, not what it leads to
        log['links'] += 1
        return
''',''),
("            remove(q, log)\n    try:\n        if s.st_file","            remove(q, log, names)\n        still(p)\n    if k == 'file':\n        key = (s.st_dev, s.st_ino)\n        need(s.st_nlink == names.get(key, 1), 'a file got another name since it was looked at: ' + short(p))\n    try:\n        if k != 'link' and s.st_file"),
('''        (os.rmdir if k == 'dir' else os.unlink)(long(p))
        log['folders' if k == 'dir' else 'files'] += 1
''','''        (os.rmdir if s.st_file_attributes & stat.FILE_ATTRIBUTE_DIRECTORY else os.unlink)(long(p))      # of a link the link itself, not what it leads to
        log[{'dir': 'folders', 'file': 'files', 'link': 'links'}[k]] += 1
        if k == 'file' and key in names:
            names[key] -= 1
'''),
("        found = check()\n","        found, names = check()\n"),
("                remove(p, log)\n","                remove(p, log, names)\n"))
