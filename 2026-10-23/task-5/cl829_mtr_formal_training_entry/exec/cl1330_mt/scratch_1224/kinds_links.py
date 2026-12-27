"""Kinds of special entries in my scratch folder: symlinks, junctions, other reparse points, hard links, read-only files, long paths. Reads names and attributes only."""
import os, stat
from collections import Counter
S = 'C:\\Users\\12254\\AppData\\Local\\Temp\\claude\\s\\424216203035\\scratchpad'
c, ex, todo = Counter(), {}, ['\\\\?\\' + S]
while todo:
    for e in os.scandir(todo.pop()):
        s = e.stat(follow_symlinks=False)
        k = 'symlink' if e.is_symlink() else 'junction' if e.is_junction() else 'other reparse %x' % s.st_reparse_tag if s.st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT else 'dir' if e.is_dir(follow_symlinks=False) else 'file'
        c[k] += 1
        if k not in ('dir', 'file'): ex.setdefault(k, []).append((e.path, os.readlink(e.path), 'dir' if os.path.isdir(e.path) else 'file' if os.path.isfile(e.path) else 'dangling'))
        if k == 'dir': todo.append(e.path)
        if s.st_file_attributes & stat.FILE_ATTRIBUTE_READONLY: c[k + ' read-only'] += 1
        if len(e.path) - 4 > 259: c['path longer than 259'] += 1
        if k == 'file' and os.stat(e.path, follow_symlinks=False).st_nlink > 1: c['hard-linked'] += 1
print(dict(c))
for k, v in ex.items(): print(k, len(v), Counter(x[2] for x in v), v[0], 'relative targets', sum(not os.path.isabs(x[1].replace('\\\\?\\', '')) for x in v))
