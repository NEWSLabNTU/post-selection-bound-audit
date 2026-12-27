"""Toy for findings 19 and 14, made-up files only. seed41.last_state(), the function close() chooses with, over a folder that holds two generations.
Generation 1: F and its records, no C; STATE_01 names it and carries unannotated 7, unresolved 5. Generation 2 as each case says; no STATE of its own.
Usage: toy19_two_generations.py <new folder>"""
import sys
from pathlib import Path
from types import SimpleNamespace as NS

CODE = Path(__file__).resolve().parents[4] / 'first_read_final' / 'code'
sys.path[:0] = [str(CODE)]
import common41 as c
import seed41
import staged_r11 as staged
import store41
from store41 import wire

W, S, INDEX = Path(sys.argv[1]).resolve(), 20261006, 'cd' * 32
W.mkdir()
F = ('F_product', 'F_statistics', 'F_acted', 'F_decision') + staged.THREE


def generation(r, k, C=(), other=(), lacking=()):
    folder = r.records(S) / ('stage_%02d' % k)
    folder.mkdir(mode=0o700)
    log, got = c.line(r.admin / ('STORE_%d.jsonl' % S)), {}

    def seal(arm, head, tail=b''):
        got[arm] = store41.put(folder / arm, wire(dict(head, arm=arm)) + tail)
        log(dict(event='sealed', arm=arm, sha256=got[arm], bytes=1))
    seal('F', dict(seed=S), b'moved' if 'F' in other else b'same')
    for a in F:
        if a not in lacking:
            seal(a, dict(source=got['F'], gate={'pass': True}, document=dict(status='complete')), b'moved' if a in other else b'same')
    if 'C' in C:
        seal('C', dict(formal=got['F']))
        for a in C[1:]:
            seal(a, dict(source=got['C'], formal=got['F'], document=dict(status='complete')))
    return folder, got


def case(name, state=True, **second):
    root = W / name
    for p in (root, *(root / x for x in ('admin', 'orders', 'joint', 'records_%d' % S))):
        p.mkdir(mode=0o700)
    rel = NS(doc=dict(root=str(root), spare_root='none', run=name, poll_seconds=.01), sha='ab' * 32, mode='made-up')
    r = c.Run(rel)
    store41.put(r.path('PRELABEL', S), wire(dict(index=INDEX)))
    one, got = generation(r, 1)
    if state:
        store41.put(r.path('STATE', S, 1), wire(dict(release=rel.sha, seed=S, folders=[str(one)], unannotated=7, unresolved=5, open=['C'], differs=[], handed=dict(
            seed=S, index=INDEX, receipts=got, failure='OSError', record_error=None, unrecorded={}, item12=None))))
    generation(r, 2, **second)
    x, k = seed41.last_state(r, S)
    print('%-46s chosen %s | open %s | differs %s | STATE used as it is: %s | unannotated %s, unresolved %s | failure %s' % (
        name, [Path(f).name for f in x['folders']], x['open'], x['differs'], k is not None, x['unannotated'], x['unresolved'], x['handed']['failure']))
    a = staged.kept(x['handed']['receipts'], 'C_product')
    if a:
        folder = Path(x['folders'][0])
        head = seed41.json.loads((folder / a).read_bytes().split(b'\n')[0])
        print('%-46s C_product names F %s and C %s of the chosen folder' % ('', head['formal'] == store41.sha((folder / 'F').read_bytes()), head['source'] == store41.sha((folder / 'C').read_bytes())))


ALL = ('C', 'C_product', 'C_profile')
case('second_whole_same_F', C=ALL)
case('second_whole_same_F_no_STATE_at_all', state=False, C=ALL)
case('second_dies_in_C')
case('second_dies_behind_the_journal_of_C', C=('C',))
case('second_dies_before_its_C_profile', C=('C', 'C_product'))
case('second_dies_before_F_endpoint', lacking=('F_endpoint',))
case('second_whole_other_F_statistics', C=ALL, other=('F_statistics',))
case('second_whole_without_F_decision', C=ALL, lacking=('F_decision',))
case('second_whole_other_F_no_STATE_at_all', state=False, C=ALL, other=('F', 'F_product'))
