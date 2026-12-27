import json, os, sys, time, threading
from pathlib import Path
from lib import *
want = sys.argv[1:]
on = lambda x: not want or x in want
if on('1'):
    w = world('t1_kill', 4, 20, 20)
    p = start(w); wait(lambda: len(lines(w)) >= 2); time.sleep(.05); p.kill()
    end(p, w, '1a TerminateProcess in the second entry')
    end(start(w), w, '1b called again')
    os.rename(w / 'R.jsonl', w / 'R_first.jsonl'); end(start(w), w, '1c called again, receipt set aside')
    w = world('t1_ctrlc', 4, 20, 20)
    end(start(w, env=dict(os.environ, CTRL_C='1')), w, '1d Ctrl+C (KeyboardInterrupt) in the second entry')
if on('2'):   # no hook: a folder beside the list is held without sharing by this process when the state afterwards is taken
    w = world('t2_after', 3, 10, 20)
    p = start(w); wait(lambda: len(lines(w)) >= 2); h = hold(w / 'scratch/rest', 0)
    end(p, w, '2 a folder outside the list cannot be listed after the removal (external handle, no hook)'); free(h)
if on('3'):
    w = world('t3_dir', 3, 10, 20)
    p = start(w); wait(lambda: len(lines(w)) >= 1); h = hold(w / 'scratch/w/e0/d009', 0)
    end(p, w, '3a a subfolder of the first entry held without sharing (external handle)'); free(h)
    w = world('t3_vanish', 3, 1, 1500)
    f, g = w / 'scratch/w/e0/d000/f0000', w / 'scratch/w/e0/d000/f1499'
    p = start(w); wait(lambda: not f.exists()); os.unlink(g)
    end(p, w, '3b a listed file taken away by another process before its turn (no hook)')
if on('4'):
    w = world('t4_held', 3, 2, 3); h = hold(w / 'scratch/w/e1/d000/f0001', 1)
    end(start(w, 'check'), w, '4a check while a file is held')
    p = start(w); threading.Timer(1.5, free, (h,)).start(); end(p, w, '4b delete while a file is held for 1.5 s'); time.sleep(1.6)
    end(start(w), w, '4c again, the holder is gone')
    w = world('t4_pyopen', 1, 1, 2)
    with open(w / 'scratch/w/e0/d000/f0001', 'rb'): end(start(w), w, '4d a plain Python open() for reading')
if on('5'):
    w = world('t5_new', 3, 20, 20)
    p = start(w); wait(lambda: len(lines(w)) >= 1); q = w / 'scratch/w/e2/d000/only_copy_of_a_result.txt'; q.write_text('made during the run'); made = q.exists()
    end(p, w, '5 a new file in the last entry after the look'); print('   was made', made, 'still there', q.exists(), 'named in the receipt', 'only_copy' in ''.join(lines(w)))
if on('6'):
    w = world('t6_log', 3, 20, 20)
    p = start(w); wait(lambda: len(lines(w)) >= 1); (w / 'scratch/rest/log.txt').write_text('x')
    end(p, w, '6a one log written beside the list'); print('   named in the receipt', 'log.txt' in ''.join(lines(w)))
    w = world('t6_lost', 3, 20, 20)
    p = start(w); wait(lambda: len(lines(w)) >= 1); (w / 'scratch/rest/b.txt').write_text('x'); os.unlink(w / 'scratch/rest/a.txt')
    end(p, w, '6b one file made and another one lost beside the list')
if on('7'):
    for n, b in (('no', 'C 盘先不删。'.encode()), ('bom', b'\xef\xbb\xbf\r\n'), ('empty', b'\r\n')):
        w = world('t7_' + n, 1, 1, 2); (w / 'words.txt').write_bytes(b); end(start(w), w, '7 words ' + n)
if on('8'):
    w = world('t8_sha', 1, 1, 2)
    end(start(w, 'delete', SHA.upper(), str(w / 'words.txt')), w, '8a digest in capitals')
    end(start(w), w, '8b then in small letters')
if on('9'):
    import ast
    r = [ast.literal_eval(x.strip().rstrip(',')) for x in (H.parent / 'real_list.txt').read_text('utf-8').splitlines() if x.strip()]
    print('## 9 rows', len(r), 'sums', [sum(x[i] for x in r) for i in range(1, 5)], 'rows that could be a single file (1, 0, 0)', [x[0].rsplit(chr(92), 1)[1] for x in r if x[1:4] == (1, 0, 0)])
    w = world('t9_folders', 3, 4, 2)
    end(start(w, 'check'), w, '9 list says %d folders' % sum(x[2] for x in json.loads((w / 'c.json').read_text('utf-8'))['ENTRIES']))
