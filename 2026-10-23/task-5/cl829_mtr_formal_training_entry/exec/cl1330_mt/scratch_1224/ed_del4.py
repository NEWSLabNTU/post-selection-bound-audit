from pathlib import Path
D=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/c_drive')
def ch(n,*pairs):
    p=D/n; t=p.read_text('utf-8')
    for a,b in pairs:
        assert t.count(a)==1,(n,t.count(a),a[:70]); t=t.replace(a,b)
    p.write_text(t,'utf-8',newline='\n')
ch('template_delete.py',
("""                got = list(look(p)[:4])
                if got == want:
                    gone = remove(p, log, names)
                else:
                    gone = False
""","""                got = []
                if not tried(lambda q: got.extend(look(q)[:4]), p, log):
                    gone = False
                elif got == want:
                    gone = remove(p, log, names)
                else:
                    gone = False
"""),
("if type(e) is not PermissionError or log","if e.winerror not in (5, 32, 145) or log"),
('    """True when it is done. In use: once more','    """True when it is done. In use, or a folder whose last file is still on its way out: once more'),
("            log['left'].append('%s: %s' % (short(p), type(e).__name__))\n            return False\n        except OSError as e:","            log['left'].append('%s: %s' % (short(p), type(e).__name__))\n            log['here'] = 0\n            return False\n        except OSError as e:"),
)
ch('try_delete.py',
("(2, ['to_stays: PermissionError', 'one: OSError'], False, False, True, None)","(2, ['to_stays: PermissionError'], False, False, True, None)"),
("        raise PermissionError(13, 'made up')\n","        raise PermissionError(13, 'made up', str(p), 5)\n"),
("(2, ['a.txt: PermissionError', 'one: OSError'], True, False, True)","(2, ['a.txt: PermissionError'], True, False, True)"),
("    m.BASE, m.KEPT, m.KEPT_SHA, m.RECEIPT =","    m.PATIENCE = 3\n    m.BASE, m.KEPT, m.KEPT_SHA, m.RECEIPT ="),
("stops('without the word delete'","""stops('words of the owner that say no', lambda x: None, 'another one', lambda x: ('delete', SHA, str(x.kept / 'NO')) if not put(x.kept / 'NO', '先不删。'.encode()) else ())
stops('only a byte order mark', lambda x: None, 'another one', lambda x: ('delete', SHA, str(x.kept / 'MARK')) if not put(x.kept / 'MARK', b'\\xef\\xbb\\xbf\\r\\n') else ())
stops('without the word delete'"""),
("'no words', lambda x: ('delete', SHA, str(x.kept / 'EMPTY'))","'another one', lambda x: ('delete', SHA, str(x.kept / 'EMPTY'))"),
("print('script', SHA)\n","""

def receipt(x):
    return [json.loads(b) for b in (x.w / 'RECEIPT.jsonl').read_text('utf-8').splitlines()]


def after_look(x, do):
    look = x.m.check

    def check():
        r = look()
        do()
        return r
    x.m.check = check


import subprocess
import threading
import time
HOLD = HOME / 'hold.py'
HOLD.write_text('''import ctypes, sys, time
from ctypes import wintypes as w
f = ctypes.WinDLL('kernel32', use_last_error=True).CreateFileW
f.restype, f.argtypes = w.HANDLE, [w.LPCWSTR, w.DWORD, w.DWORD, w.LPVOID, w.DWORD, w.DWORD, w.HANDLE]
h = f(sys.argv[1], 0x80000000, 0, None, 3, 0x02000000, None)      # shares nothing
print('held' if h != w.HANDLE(-1).value else 'NOT HELD', flush=True)
time.sleep(float(sys.argv[2]))
''', 'utf-8')


def held(p, seconds):
    q = subprocess.Popen([sys.executable, '-B', str(HOLD), str(p), str(seconds)], stdout=subprocess.PIPE, text=True)
    assert q.stdout.readline().strip() == 'held'
    return q


for what, at in (('a file', 'w/one/deep/b.bin'), ('a folder', 'w/one/deep')):
    x = world()
    after_look(x, lambda: held(x.base / at, 1.5))
    rc, said = run(x)
    say(what + ' that is in use for a moment after the look goes a little later', (rc, os.path.lexists(x.base / 'w/one'), receipt(x)[-1]['removed']['waited'] > 0), (0, False, True))
x = world()
q = held(x.base / 'w/one/deep', 8)
a = tree(x.out)
rc, said = run(x)
say('a folder in use before the look: stops, nothing removed', (rc, 'STOPPED' in said[-1], (x.base / 'w/two').exists(), (x.w / 'RECEIPT.jsonl').exists()), (1, True, True, False))
q.wait()
x = world()
after_look(x, lambda: put(x.base / 'w/two/new_result.txt', b'new'))
rc, said = run(x)
r = receipt(x)[-1]
say('something written into an entry after the look: this entry stays whole and is named, the others go', (rc, (x.base / 'w/two/new_result.txt').read_bytes(), (x.base / 'w/two/read_only.txt').exists(), (x.base / 'w/one').exists(), (x.base / 'three.dat').exists(), 'not begun' in r['removed']['left'][0], len(r['removed']['left'])),
    (2, b'new', True, False, False, True, 1))
x = world()
after_look(x, lambda: during(x, 'deep\\\\\\\\b.bin', lambda: os.unlink(x.base / 'w/one/a.txt')) or setattr(x, 'on', True))
rc, said = run(x)
say('a file that somebody else takes away in the middle is named, the rest goes', (rc, [z.split('\\\\\\\\')[-1] for z in receipt(x)[-1]['removed']['left']], (x.base / 'w/two').exists(), (x.base / 'three.dat').exists()), (2, ['a.txt: FileNotFoundError'], False, False))
x = world()
during(x, 'w\\\\\\\\two', lambda: (put(x.base / 'w/log.txt', b'log'), put(x.base / 'w/stays2.txt', b'changed')))
rc, said = run(x)
r = receipt(x)[-1]
say('others write beside the entries meanwhile: well, and named', (rc, r['well'], [z.split('\\\\\\\\')[-1] for z in r['not_in_the_list_new_or_changed']], r['not_in_the_list_and_gone']), (0, True, ['log.txt', 'stays2.txt'], []))
x = world()
during(x, 'w\\\\\\\\two', lambda: os.unlink(x.base / 'w/stays2.txt'))
rc, said = run(x)
r = receipt(x)[-1]
say('something beside the entries is gone afterwards: not well, and named', (rc, r['well'], [z.split('\\\\\\\\')[-1] for z in r['not_in_the_list_and_gone']]), (2, False, ['stays2.txt']))
x = world()
n_state, st = [0], x.m.state


def state():
    n_state[0] += 1
    if n_state[0] == 2:
        raise OSError(13, 'made up')
    return st()


x.m.state = state
rc, said = run(x)
r = receipt(x)[-1]
say('the look afterwards fails: 2, and the receipt has the free space', (rc, r['after'], r['well'], type(r['free_on_the_drive']) is int, r['removed']['files']), (2, None, False, True, 8))
x = world()
rc, said = run(x, 'delete', SHA.upper(), str(x.w / 'words.txt'))
say('the digest in capitals', rc, 0)
x = world()
(x.w / 'words.txt').write_bytes(b'\\\\xef\\\\xbb\\\\xbf' + '删'.encode() + b'\\\\r\\\\n')
rc, said = run(x)
say('the word with a byte order mark and a line end, as PowerShell writes it', rc, 0)

x = world()                                              # Ctrl+C in the second entry
def stop_here():
    raise KeyboardInterrupt
during(x, 'w\\\\\\\\two\\\\\\\\read_only.txt', stop_here)
rc, said = run(x)
r = receipt(x)
say('Ctrl+C in the second entry: the receipt is closed and names it', (rc, r[-1]['removed']['stopped'][:17], [z['begins'].split('\\\\\\\\')[-1] for z in r if 'begins' in z], [z['gone'] for z in r if 'entry' in z], r[-1]['after']['entries_there'], (x.base / 'three.dat').exists()), (2, 'KeyboardInterrupt', ['one', 'two'], [True], 2, True))
rc, said = run(x)
say('and a second call is refused', (rc, 'run before' in said[-1], (x.base / 'three.dat').exists()), (1, True, True))
print('script', SHA)
""".replace('\\\\\\\\','\\\\').replace("b'\\\\xef\\\\xbb\\\\xbf'","b'\\xef\\xbb\\xbf'").replace("b'\\\\r\\\\n'","b'\\r\\n'")))
