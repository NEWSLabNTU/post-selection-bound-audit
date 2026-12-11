"""CL968 supplement 06: snapshot of a directory tree at every depth (read-only on ROOT; writes only OUT).
usage: python -I -B s06_treesnap.py ROOT OUT [--sha]
One line per entry, sorted by relative path, tab-separated (ROOT itself is '.'):
  D <rel> <mtime_ns> <ctime_ns>                      directory
  F <rel> <size> <mtime_ns> <ctime_ns> <sha256 or -> regular file (sha256 only with --sha)
  L <rel> <link target> <mtime_ns> <ctime_ns>        symlink (not followed)
  O <rel> <mode> <mtime_ns> <ctime_ns>               anything else
lstat only; symlinks are never followed; no directory is entered twice. Stops (exit 2) if OUT exists.
Prints one summary line: counts and total file bytes; never an entry name.
"""
import hashlib, os, stat, sys

root, out = sys.argv[1], sys.argv[2]
want_sha = '--sha' in sys.argv[3:]
if os.path.lexists(out):
    print('STOP: output exists'); sys.exit(2)


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


lines, nd, nf, nl, no, nb = [], 0, 0, 0, 0, 0
for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
    rel_dir = os.path.relpath(dirpath, root)
    st = os.lstat(dirpath)
    lines.append('D\t%s\t%d\t%d' % (rel_dir, st.st_mtime_ns, st.st_ctime_ns))
    nd += 1
    for n in list(dirnames):
        p = os.path.join(dirpath, n)
        s = os.lstat(p)
        if stat.S_ISLNK(s.st_mode):
            lines.append('L\t%s\t%s\t%d\t%d' % (os.path.relpath(p, root), os.readlink(p), s.st_mtime_ns, s.st_ctime_ns))
            nl += 1
            dirnames.remove(n)
    for n in filenames:
        p = os.path.join(dirpath, n)
        s = os.lstat(p)
        rel = os.path.relpath(p, root)
        if stat.S_ISLNK(s.st_mode):
            lines.append('L\t%s\t%s\t%d\t%d' % (rel, os.readlink(p), s.st_mtime_ns, s.st_ctime_ns))
            nl += 1
        elif stat.S_ISREG(s.st_mode):
            lines.append('F\t%s\t%d\t%d\t%d\t%s' % (rel, s.st_size, s.st_mtime_ns, s.st_ctime_ns, sha(p) if want_sha else '-'))
            nf += 1
            nb += s.st_size
        else:
            lines.append('O\t%s\t%o\t%d\t%d' % (rel, s.st_mode, s.st_mtime_ns, s.st_ctime_ns))
            no += 1
lines.sort(key=lambda l: (l.split('\t')[1], l.split('\t')[0]))
with open(out, 'w', encoding='utf-8', newline='\n') as f:
    f.write(''.join(l + '\n' for l in lines))
print('snapshot: dirs %d, files %d, symlinks %d, other %d, file bytes %d, sha256 %s'
      % (nd, nf, nl, no, nb, 'yes' if want_sha else 'no'))
