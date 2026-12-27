"""Fourth look (18:25): a process that died while C was read, or between a record sealed by finish() and the next state, left a seed that
could not be closed although its F records were whole. close() now makes the missing state from the sealed files; parent41 lets such a
seed go to close. The process that holds the labels is not changed. A seed still at work without its parent is now called that
and no longer attempt_consumed. Usage: edit23.py <folder with code/ and rehearsal/>"""
import sys
from pathlib import Path

R = Path(sys.argv[1]) / 'code'


def change(name, *pairs):
    p = R / name
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:80])
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')
    print('changed', name)


change('seed41.py',
 ("""the process dies between the two, 'close' makes the hand-over from the sealed records and the last state: no label, no ledger and no
reader is touched. Where the acceptance refuses there, a person's 'accept' is orders/ORDER_<seed>_close.json, hold = the digest of that
state. A seed that a person ended after its records were asked about can be closed the same way.
""", """the process dies before HANDED, 'close' makes the hand-over from the sealed records and the last state: no label, no ledger and no reader
is touched. Where records were sealed after the last state, or there is none (death while C was read), close first writes the next STATE
from the files themselves; F and F_product must be among them. Where something is open there, or the acceptance refuses, a person's
'accept' is orders/ORDER_<seed>_close.json, hold = the digest of that state. A seed that a person ended can be closed the same way.
"""),
 ("from store41 import Refused, Sink, digest, fresh, need, put, read_json, sha, wire", "from store41 import Refused, Sink, digest, fresh, named, need, opened, put, read_json, sha, wire"),
 ('''def close(rel, seed):
    """The process of the read is gone and its records are there. Nothing is computed; an acceptance that refuses is left to a person."""
    r = c.Run(rel)
    states = sorted(r.admin.glob('STATE_%d_*.json' % seed), key=lambda p: int(p.stem.split('_')[2]))
    need(states, 'nothing_to_close')
    x = read_json(states[-1])
    need(x['release'] == rel.sha and x['seed'] == seed and r.path('ACCESS', seed).exists() and not r.path('HANDED', seed).exists(), 'nothing_to_close')
    rc, judged = acceptance(r, seed, x['folders']), 'none'
    if rc not in (0, 3) or x['open']:
''', '''def told(r, seed):
    """The lines both disks carry about sealed and failed records. A line cut off by the death or by a full disk is passed over."""
    for a in (r.admin, r.spare):
        p = a and a / ('STORE_%d.jsonl' % seed)
        for line in p.read_bytes().split(b'\\n') if p and p.exists() else ():
            try:
                yield json.loads(line)
            except ValueError:
                pass


def last_state(r, seed):
    """(state, number). The last one on disk if it names every sealed record; otherwise the next one, made from the files: the store gives
    a file its own name only after it was read back whole, and its digest must be the one of its line. A file without a line is named."""
    states = sorted(r.admin.glob('STATE_%d_*.json' % seed), key=lambda p: int(p.stem.split('_')[2]))
    x = read_json(states[-1]) if states else None
    number = lambda f: int(f.name.split('_')[1])
    homes = [b for b in (r.records(seed), r.records(seed, True) if r.spare else None) if b and b.is_dir()]
    stages = sorted((f for f in r.records(seed).glob('stage_*')), key=number, reverse=True)
    later = sorted((f for b in homes for f in b.glob('finish_*')), key=number)          # made only after the last stage had returned
    logged, failed = {}, {}
    for e in told(r, seed):
        if e['event'] == 'sealed':
            logged.setdefault(e['arm'], set()).add(e['sha256'])
        else:
            failed[e['arm']] = e['kind']
    for i, where in enumerate(stages):
        folders, at = [where] + (later if i == 0 else []), {}
        for p in (p for f in folders for p in sorted(f.iterdir()) if named(p.name)):
            need(p.name not in at, 'records_changed')
            at[p.name] = p
        if 'F' in at and staged.kept(at, 'F_product'):
            break
    else:
        raise Refused('nothing_to_close')
    data = {}
    for arm, p in at.items():
        with opened(p) as f:
            data[arm] = f.read()
    got = {arm: sha(b) for arm, b in data.items()}
    need(all(h in logged.get(arm, {h}) for arm, h in got.items()), 'records_changed')
    if x:
        need(x['handed']['receipts'].items() <= got.items(), 'records_changed')
        if x['handed']['receipts'] == got:
            return x, number_of(states[-1])
    head = lambda arm: json.loads(data[staged.kept(got, arm)].partition(b'\\n')[0])
    due = ('F_product', 'F_statistics', 'F_acted') + staged.THREE + (('C_product', 'C_profile') if 'C' in got else ())
    still = [a for a in due if staged.kept(got, a) is None or a in staged.WHERE and not staged.settled(head(a)['document'])]
    lost = head('F_product')['gate']['pass'] and 'C' not in got
    donors = (head('F_projection')['document'].get('donor_sequence') or {}).get('item12_sha256') if staged.kept(got, 'F_projection') else None
    base = x['handed'] if x else dict(seed=seed, index=read_json(r.path('PRELABEL', seed))['index'], record_error=None, item12=None, unrecorded={},
                                      failure=failed.get('C', 'the_process_ended') if lost else None)
    base = dict(base, receipts=got, item12=base['item12'] or donors,
                unrecorded={a: k for a, k in {**failed, **base['unrecorded']}.items() if named(a) and a != 'C' and a not in got})
    return dict(release=r.rel.sha, seed=seed, handed=base, folders=[str(f) for f in folders], unannotated=x['unannotated'] if x else 'not known',
                open=still + (['C'] if lost and not x and 'C' not in failed else []), unlogged=sorted(set(got) - set(logged)), made='from the sealed files'), None


def close(rel, seed):
    """The process of the read is gone and its records are there. Nothing is computed; an acceptance that refuses is left to a person."""
    r = c.Run(rel)
    need(r.path('ACCESS', seed).exists() and not r.path('HANDED', seed).exists(), 'nothing_to_close')
    x, k = last_state(r, seed)
    need(x['release'] == rel.sha and x['seed'] == seed, 'nothing_to_close')
    if k is None:
        c.whole(r.path('STATE', seed, 1 + max([number_of(p) for p in r.admin.glob('STATE_%d_*.json' % seed)], default=0)), wire(x))
    rc, judged = acceptance(r, seed, x['folders']), 'none'
    if rc not in (0, 3) or x['open'] or x.get('unlogged'):
'''),
 ("def told(r, seed):\n", "def number_of(state):\n    return int(state.stem.split('_')[2])\n\n\ndef told(r, seed):\n"),
 ("    states = sorted(r.admin.glob('STATE_%d_*.json' % seed), key=lambda p: int(p.stem.split('_')[2]))\n    x = read_json(states[-1]) if states else None\n", "    states = sorted(r.admin.glob('STATE_%d_*.json' % seed), key=number_of)\n    x = read_json(states[-1]) if states else None\n"),
 ("rc=rc, open=x['open'], hold=hold, order=order.name)", "rc=rc, open=x['open'], unlogged=x.get('unlogged', []), hold=hold, order=order.name)"),
 ("""    c.whole(r.path('HANDED', seed), wire(dict(x, acceptance=rc, judged=judged, closed='from the sealed records, after the process of the read had died')))
""", """    try:
        c.whole(r.path('HANDED', seed), wire(dict(x, acceptance=rc, judged=judged, closed='from the sealed records, after the process of the read had died')))
    except OSError:
        if not r.path('HANDED', seed).exists():          # in place, only the folder could not be synced: done
            raise
"""))
change('parent41.py',
 ("import POSIX, fresh, need, private, put,", "import POSIX, fresh, named, need, private, put,"),
 ('''if its process died
          after all its records were sealed, it is only closed: the acceptance is run on them and the hand-over is written
''', '''if its process died
          after F and F_product were sealed, it is only closed: the acceptance is run on what is sealed and the hand-over is written;
          what is missing, C too, is left to a person. 'seed_is_running': its process is still at work, nothing is lost; wait for its
          hand-over and give the line again
'''),
 ("    need(not begun or any(r.admin.glob('STATE_%s_*.json' % name)), 'attempt_consumed')\n",
  "    if begun:                                            # its process outlives this one: it is waited for, never started beside itself\n"
  "        c.lock(r.admin / ('ALIVE_' + name), 'seed_is_running').close()\n"
  "    need(not begun or any(r.admin.glob('STATE_%s_*.json' % name)) or any(named(p.name) for b in ({False, bool(r.spare)}) for p in r.records(int(name), b).glob('*/F_product*')), 'attempt_consumed')\n"))
change('../rehearsal/run41.py',
 ("check('parent dead, seed computing: not started again', (rc, said[-1]['category'], len(list(admin.glob('START_20261006*')))), (10, 'attempt_consumed', 1))",
  "check('parent dead, seed computing: not started again', (rc, said[-1]['category'], len(list(admin.glob('START_20261006*')))), (10, 'seed_is_running', 1))"))
