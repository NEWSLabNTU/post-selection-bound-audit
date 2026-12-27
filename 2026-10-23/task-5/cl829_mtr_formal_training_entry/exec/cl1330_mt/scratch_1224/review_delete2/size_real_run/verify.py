"""My own count against the script's. verify.py <world> before: walks BASE and compares with the ledger. verify.py <world> after: what must stay is there, unchanged, nothing else is there, and every number of the receipt."""
import json
import os
import sys
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
W, when = HERE / sys.argv[1], sys.argv[2]
led = json.loads((W / 'ledger.json').read_text('utf-8'))
B, L = str(W / 'scratch'), lambda p: '\\\\?\\' + p


def walk(p):
    r, todo = {}, [p]
    while todo:
        a = todo.pop()
        for x in os.listdir(L(a)):
            q = a + '\\' + x
            r[q] = 'link' if os.path.isjunction(L(q)) or os.path.islink(L(q)) else 'dir' if os.path.isdir(L(q)) else os.path.getsize(L(q))
            if r[q] == 'dir':
                todo.append(q)
    return r


bad = 0


def say(name, got, want):
    global bad
    bad += got != want
    print('ok  ' if got == want else 'FAIL', name, '| observed', got, '| expected', want)


def stays():
    say('stay: files with their digest, time and attributes', sum(sha256(open(L(p), 'rb').read()).hexdigest() == h and os.lstat(L(p)).st_mtime_ns == t and os.lstat(L(p)).st_file_attributes == a for p, (n, h, t, a) in led['stays_files'].items() if os.path.lexists(L(p))), len(led['stays_files']))
    say('stay: folders', sum(os.path.isdir(L(p)) and not os.path.isjunction(L(p)) for p in led['stays_dirs']), len(led['stays_dirs']))
    say('stay: links with their aim', [os.readlink(p).replace('\\\\?\\', '') for p, _ in led['stays_links']], [t for _, t in led['stays_links']])
    say('outside', (W / 'outside/precious.txt').read_bytes(), b'must stay')


E = led['entries']
if when == 'before':
    wrong = 0
    for p, *want in E:
        r = walk(p)
        got = [sum(type(v) is int for v in r.values()), sum(v == 'dir' for v in r.values()), sum(v == 'link' for v in r.values()), sum(v for v in r.values() if type(v) is int)]
        wrong += got != want
    say('entries whose walk differs from the ledger', wrong, 0)
    stays()
else:
    stays()
    left = walk(B)
    say('nothing else is left in BASE', sorted(set(left) - set(led['stays_files']) - set(led['stays_dirs']) - {p for p, _ in led['stays_links']})[:5], [])
    say('entries still there', [p for p, *_ in E if os.path.lexists(L(p))], [])
    r = [json.loads(x) for x in (W / 'RECEIPT.jsonl').read_text('utf-8').splitlines()]
    tot = [sum(x[i] for x in E) for i in (1, 2, 3, 4)]
    a, z = r[0], r[-1]
    others = len(led['stays_files']) + len(led['stays_dirs']) + len(led['stays_links'])
    f = a['looked_at']
    say('receipt, looked at: entries, files, folders with the entries, links, bytes, copies', [f[k] for k in ('entries', 'files', 'folders', 'links', 'bytes', 'copies_on_D')], [len(E), tot[0], tot[1] + len(E), tot[2], tot[3], 3])
    say('receipt, removed: files, folders, links', [z['removed'][k] for k in ('files', 'folders', 'links')], [tot[0], tot[1] + len(E), tot[2]])
    say('receipt, entries before and after', [a['before']['entries_there'], z['after']['entries_there']], [len(E), 0])
    say('receipt, not in the list, before and after', [a['before']['not_in_the_list'], z['after']['not_in_the_list']], [others, others])
    say('receipt, begins and entry lines in order', [[x['begins'] for x in r if 'begins' in x] == [x[0] for x in E], [x['entry'] for x in r if x.get('gone')] == [x[0] for x in E]], [True, True])
    say('receipt, left, vanished, stopped, gone, new, well', [z['removed']['left'], z['removed']['vanished'], z['removed']['stopped'], z['not_in_the_list_and_gone'], z['not_in_the_list_new_or_changed'], z['well']], [[], [], None, [], [], True])
    print('waited', z['removed']['waited'], '| second names', f['second_names'], '| free space more by', z['after']['free_on_the_drive'] - a['before']['free_on_the_drive'], '| bytes of the list', tot[3])
print('wrong', bad)
sys.exit(bool(bad))
