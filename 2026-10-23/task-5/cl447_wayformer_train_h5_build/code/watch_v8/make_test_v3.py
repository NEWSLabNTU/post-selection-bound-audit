#!/usr/bin/env python3
"""CL447 watch v8: test_release_v3.py from v2 (kept, with its run t1 and output), written before v3 runs.

Why changed: v2 changed its stand-in copies in place (replace_file, open 'r+b').  Discipline rule 9 allows no overwrite,
also not in a test's own directory.  My error; found after the run.  It is reported.
What changes: a changed stand-in is a new tree, where each changed file is left out of the copy and created once.  The chain
case gets its release record as new files made from T01's real release output.
What is compared: the same 58 cases with the same expected values.  Nothing is compared less.
argv: <v2> <v3 out>
"""
import sys

sys.dont_write_bytecode = True
src, dst = sys.argv[1:3]
s = open(src, encoding='utf-8').read()


def put(old, new):
    global s
    if s.count(old) != 1:
        sys.exit('not exactly once: ' + old[:70])
    s = s.replace(old, new)


put('v2, supersedes test_release_v1.py',
    'v3, from v2 by code/watch_v8/make_test_v3.py: no file is changed in place; same cases and expectations.\n\n'
    'v2, supersedes test_release_v1.py')
put('''def replace_file(p, data):
    """only inside this run's stand-in directories"""
    if not os.path.abspath(p).replace('\\\\', '/').startswith(OUT + '/'):
        sys.exit(4)
    with open(p, 'r+b') as f:
        f.seek(0)
        f.write(data)
        f.truncate()
''', '''def copy_changed(src, dst, changed):
    """a new tree: the changed files (paths under <tree>/b) are left out of the copy and created once"""
    skip = {os.path.normcase(os.path.normpath(os.path.join(src, 'b', rel))) for rel in changed}

    def leave_out(d, names):
        return [n for n in names if os.path.normcase(os.path.normpath(os.path.join(d, n))) in skip]
    shutil.copytree(src, dst, ignore=leave_out)
    for rel, data in changed.items():
        new('%s/b/%s' % (dst, rel), data)
''')
put('''def stubbed(b, stub):
    old = sha(read('%s/%s' % (b, V8)))
    replace_file('%s/%s' % (b, V8), stub)
    if read('%s/%s' % (b, V8)) != stub:
        sys.exit(4)
    for p in ('%s/records/watch_v8/event_%s.txt' % (b, S), '%s/records/watch_v8/event_%s/release.sha256' % (b, S)):
        if os.path.exists(p):
            raw = read(p)
            if raw.count(old.encode()) != 1:
                sys.exit(4)
            replace_file(p, raw.replace(old.encode(), sha(stub).encode()))
''', '''REL_REC, REL_LIST = 'records/watch_v8/event_%s.txt' % S, 'records/watch_v8/event_%s/release.sha256' % S


def stubbed(b, stub):
    """the files that differ when the stub stands in for the released v8"""
    old, changed = sha(read('%s/%s' % (b, V8))).encode(), {V8: stub}
    for rel in (REL_REC, REL_LIST):
        raw = read('%s/%s' % (b, rel))
        if raw.count(old) != 1:
            sys.exit(4)
        changed[rel] = raw.replace(old, sha(stub).encode())
    return changed
''')
put('''    shutil.copytree(src, dst)
    b = dst + '/b'
    rel = ''', '''    b = dst + '/b'
    rel = ''')
put('''    if short == 'S12':
        replace_file('%s/%s' % (b, V8), STUB)
        new(lst, 'a list\\n')
    else:
        stubbed(b, STUB)
''', '''    changed = {V8: STUB, REL_LIST: b'a list\\n'} if short == 'S12' else stubbed(src + '/b', STUB)
''')
put('''        replace_file(rel, read(rel).replace(b'RELEASE READY_TO_START', b'RELEASE STOP substitute'))''',
    '''        changed[REL_REC] = changed[REL_REC].replace(b'RELEASE READY_TO_START', b'RELEASE STOP substitute')''')
put('''        p = '%s/%s' % (b, {'S04': V8, 'S05': DIFF, 'S06': ACK4}[short])
        replace_file(p, read(p) + b'\\n')''',
    '''        p = {'S04': V8, 'S05': DIFF, 'S06': ACK4}[short]
        changed[p] = (changed[p] if p in changed else read('%s/b/%s' % (src, p))) + b'\\n\'''')
put('''        replace_file(lst, b'1' * 64 + read(lst)[64:])''',
    '''        changed[REL_LIST] = b'1' * 64 + changed[REL_LIST][64:]''')
put('''        replace_file(lst, read(lst).replace(b'watch_ack_v4.txt\\n', b'watch_ack_v4.txt.bak\\n'))''',
    '''        changed[REL_LIST] = changed[REL_LIST].replace(b'watch_ack_v4.txt\\n', b'watch_ack_v4.txt.bak\\n')''')
put('''        p = b + '/code/watch_flags_v2.py'
        replace_file(p, read(p) + b'\\n')''',
    '''        p = 'code/watch_flags_v2.py'
        changed[p] = read('%s/b/%s' % (src, p)) + b'\\n\'''')
put('''        replace_file(pins, read(pins) + b'\\n')
    elif short == 'S11':
        new(b + '/records/watch_v8/receipts_substitute.txt', 'RECEIPTS STOP\\n')
''', '''        changed['records/watch_v8/pins.sha256'] = read(src + '/b/records/watch_v8/pins.sha256') + b'\\n'
    elif short == 'S11':
        changed['records/watch_v8/receipts_substitute.txt'] = b'RECEIPTS STOP\\n'
    copy_changed(src, dst, changed)
''')
put('''got, raw = release('C01', b, t5, wout, None)
if got:
    record('C01_chain', ['no release'])
else:
    stubbed(b, b'#!/usr/bin/env bash\\necho STUB_STARTED\\nsleep 25\\nexit 3\\n')
''', '''done = roots['T01'][1]
if not os.path.exists('%s/%s' % (done, V8)):
    record('C01_chain', ['no release'])
else:
    changed = stubbed(done, b'#!/usr/bin/env bash\\necho STUB_STARTED\\nsleep 25\\nexit 3\\n')
    for p in (ACK4, DIFF):
        changed[p] = read('%s/%s' % (done, p))
    was, now = [sha(read(x + '/records/watch_v8/pins.sha256')).encode() for x in (done, b)]
    if changed[REL_REC].count(b'PINS ' + was) != 1:
        sys.exit(4)
    changed[REL_REC] = changed[REL_REC].replace(b'PINS ' + was, b'PINS ' + now)
    for p, data in changed.items():
        new('%s/%s' % (b, p), data)
''')
for gone in ('replace_file(', "'r+b'", '.truncate('):
    if gone in s:
        sys.exit('an in-place write is left: ' + gone)
compile(s, dst, 'exec')
with open(dst, 'x', encoding='utf-8', newline='\n') as f:
    f.write(s)
print('WRITTEN', dst)
