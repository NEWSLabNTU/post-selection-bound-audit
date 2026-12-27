from pathlib import Path
p=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/c_drive/try_delete.py'); t=p.read_text('utf-8')
def ch(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:60]); t=t.replace(a,b)
ch("def itself_a_link(x):\n","""def link_chain_gone(x):
    link_chain(x)
    os.rename(x.out / 'sub', x.out / 'sub_renamed')
    _winapi.CreateJunction(str(x.out / 'sub_renamed'), str(x.base / 'w/one/deep/second'))
    os.rmdir(x.base / 'w/one/deep/second')
    _winapi.CreateJunction(str(x.base / 'stays/leads_out/sub_renamed'), str(x.base / 'w/one/deep/through'))
    os.rmdir(x.base / 'w/one/deep/first_inside')
    os.rename(x.out / 'sub_renamed', x.out / 'sub')          # what is left: a link to BASE/stays/leads_out/sub_renamed, whose end is not there
    again(x)


def link_out_and_in(x):
    _winapi.CreateJunction(str(x.base / 'stays'), str(x.out / 'back'))
    _winapi.CreateJunction(str(x.out / 'back'), str(x.base / 'w/one/deep/out_and_in'))
    again(x)


def link_ring(x):
    for a, b in (('ring_a', 'ring_b'), ('ring_b', 'ring_a')):
        os.makedirs(x.base / 'w/one/deep' / b, exist_ok=True)
        _winapi.CreateJunction(str(x.base / 'w/one/deep' / b), str(x.base / 'w/one/deep' / (a + '_')))
    for a in ('ring_a', 'ring_b'):
        os.rmdir(x.base / 'w/one/deep' / a)
        os.rename(x.base / 'w/one/deep' / (a + '_'), x.base / 'w/one/deep' / a)
    again(x)


def itself_a_link(x):
""")
ch("stops('an entry that is a link to the outside'","""stops('a link that leads through a link to the outside, where its end is gone', link_chain_gone, 'leads out')
stops('a link that leads out and back in again', link_out_and_in, 'leads out')
stops('two links that lead to each other', link_ring, 'without an end')
stops('an entry that is a link to the outside'""")
ch("stops('a copy on D: that is damaged'","""stops('an entry that is one file with a second name outside', lambda x: os.link(x.base / 'three.dat', x.out / 'three.dat'), 'second name outside')
stops('a copy on D: that is damaged'""")
ch("# a file in use: it stays","""# somebody works in the folder while it goes: a folder is moved away and a link put in its place, and a file gets a second name outside
def during(x, at, do):
    f = x.m.kind

    def kind(p):
        r = f(p)
        if x.m.short(p).endswith(at) and not x.did and x.on:
            x.did = True
            do()
        return r
    x.did, x.on, look = False, False, x.m.check

    def check():
        r = look()
        x.on = True
        return r
    x.m.check, x.m.kind = check, kind


def swap(x):
    os.rename(x.base / 'w/one', x.out / 'one_moved')
    _winapi.CreateJunction(str(x.out / 'one_moved'), str(x.base / 'w/one'))


x = world()
during(x, 'w\\\\one\\\\deep\\\\b.bin', lambda: swap(x))
rc, said = run(x)
r = [json.loads(b) for b in (x.w / 'RECEIPT.jsonl').read_text('utf-8').splitlines()]
say('a folder moved out while it goes, a link in its place: stopped, what was moved out is there', (rc, x.did, 'leads to another place' in r[-1]['removed']['stopped'], (x.out / 'one_moved/deep/b.bin').exists(), (x.out / 'precious.txt').exists(), (x.base / 'three.dat').exists()), (2, True, True, True, True, True))
x = world()
during(x, 'w\\\\two', lambda: os.link(x.base / 'w/two/read_only.txt', x.out / 'third_name.txt'))
rc, said = run(x)
r = [json.loads(b) for b in (x.w / 'RECEIPT.jsonl').read_text('utf-8').splitlines()]
say('a read-only file gets a name outside while the rest goes: stopped, it is still read-only', (rc, x.did, 'got another name' in r[-1]['removed']['stopped'], bool(os.stat(x.out / 'third_name.txt').st_file_attributes & stat.FILE_ATTRIBUTE_READONLY)), (2, True, True, True))

# a link that cannot be removed: it stays and is named, the rest goes
x = world()
out, real = tree(x.out), os.rmdir


def refuse(p, *a, **k):
    if str(p).endswith('to_stays'):
        raise PermissionError(13, 'made up')
    return real(p, *a, **k)


os.rmdir = refuse
rc, said = run(x)
os.rmdir = real
r = [json.loads(b) for b in (x.w / 'RECEIPT.jsonl').read_text('utf-8').splitlines()]
say('a link that cannot be removed stays and is named, the rest goes', (rc, [z.split('\\\\')[-1] for z in r[-1]['removed']['left']], (x.base / 'w/two').exists(), (x.base / 'three.dat').exists(), tree(x.out) == out, r[-1]['removed']['stopped']), (2, ['to_stays: PermissionError', 'one: OSError'], False, False, True, None))

# a file in use: it stays""")
p.write_text(t,'utf-8',newline='\n')
