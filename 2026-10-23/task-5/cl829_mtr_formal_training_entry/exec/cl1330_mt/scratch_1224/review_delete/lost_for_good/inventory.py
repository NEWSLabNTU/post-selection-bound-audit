"""Lists (names, sizes, times; no contents) every file of the scratch folder on C: and of the task folder on D:. Links not followed."""
import os, re, sys, stat, time
HERE = os.path.dirname(os.path.abspath(__file__))
R = r'D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt'
C = r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad'
def walk(base, out):
    n = 0
    todo = ['\\\\?\\' + base]
    with open(out, 'w', encoding='utf-8', errors='surrogatepass', newline='\n') as f:
        while todo:
            d = todo.pop()
            try:
                it = list(os.scandir(d))
            except OSError as e:
                print('cannot list', d, e); continue
            for e in it:
                s = e.stat(follow_symlinks=False)
                if s.st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT:
                    
                    try: t = os.readlink(e.path)
                    except (OSError, ValueError) as x: t = "?? tag %x" % s.st_reparse_tag
                    f.write("%s\tLINK\t%s\t%s\n" % (e.path[4:], s.st_mtime, t)); continue
                if e.is_dir(follow_symlinks=False):
                    todo.append(e.path); continue
                f.write('%s\t%d\t%.0f\t%.0f\n' % (e.path[4:], s.st_size, s.st_mtime, s.st_ctime)); n += 1
    print(out, n)
t = time.time()
walk(C, os.path.join(HERE, 'inv_c.tsv'))
print(time.time() - t)
walk(R, os.path.join(HERE, 'inv_d.tsv'))
print(time.time() - t)
