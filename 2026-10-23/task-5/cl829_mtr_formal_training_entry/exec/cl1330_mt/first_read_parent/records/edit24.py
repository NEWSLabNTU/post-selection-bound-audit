"""Fifth look (18:47): the hand-over after a death. A record beside F_product that is damaged or gone no longer closes the way for good: it
keeps its digest, is named in 'changed' and a person is asked, as the live process does. A spare disk that is not there is said. C
that died with the process stays open when a later state is made. A hand-over the joint step could not open is refused before HANDED.
Records are hashed in pieces. The process that holds the labels is not changed. Usage: edit24.py <folder with code/>"""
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
 ("import time\n", "import time\nfrom hashlib import sha256\nfrom pathlib import Path\n"),
 ("""from the files themselves; F and F_product must be among them. Where something is open there, or the acceptance refuses, a person's
'accept' is""", """from the files themselves; F_product must be among them, whole. Where something is open there, or damaged, or without its log line, or
the acceptance refuses, a person's 'accept' is"""),
 ("""def last_state(r, seed):
    \"\"\"(state, number). The last one on disk if it names every sealed record; otherwise the next one, made from the files: the store gives
    a file its own name only after it was read back whole, and its digest must be the one of its line. A file without a line is named.\"\"\"
""", """def first_line(p):
    \"\"\"(header line, digest) of one sealed record; nothing larger than 1 MB is held. (None, None) if it cannot be read.\"\"\"
    try:
        with opened(p) as f:
            line = f.readline()
            d = sha256(line)
            for b in iter(lambda: f.read(1 << 20), b''):
                d.update(b)
        return line, d.hexdigest()
    except (OSError, Refused):
        return None, None


def last_state(r, seed):
    \"\"\"(state, number). The last one on disk if it still tells what is there; otherwise the next one, made from the files: the store gives a
    file its own name only after it was read back whole. A record keeps the digest the last state or its log line gave it: a file that does
    not have it, or is gone, is named in 'changed'. A file without a line is named in 'unlogged'. Only F_product has to be whole.\"\"\"
"""),
 ("""    homes = [b for b in (r.records(seed), r.records(seed, True) if r.spare else None) if b and b.is_dir()]
""", """    homes = [b for b in (r.records(seed), r.records(seed, True) if r.spare else None) if b and b.is_dir()]
    away = bool(r.spare) and len(homes) < 2              # its folder was made there before the labels were opened
"""),
 ("            logged.setdefault(e['arm'], set()).add(e['sha256'])\n", "            logged.setdefault(e['arm'], []).append(e['sha256'])\n"),
 ("""        if 'F' in at and staged.kept(at, 'F_product'):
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
""", """        if staged.kept(at, 'F_product'):
            break
    else:
        raise Refused('spare_disk_absent' if away else 'nothing_to_close')
    seen = {arm: first_line(p) for arm, p in at.items()}
    got, changed = dict(x['handed']['receipts']) if x else {}, []
    for arm, (_, h) in seen.items():
        pins = [got[arm]] if arm in got else logged.get(arm, [h])
        if h is None or h not in pins:
            changed.append(arm)
            h = pins[-1]
        if h:
            got[arm] = h
    changed = sorted(changed + [arm for arm in got if arm not in seen])
    need(staged.kept(got, 'F_product') not in changed, 'records_changed')

    def head(arm):                                       # None: not there, or not as it was sealed
        a = staged.kept(got, arm)
        return None if a is None or a in changed else json.loads(seen[a][0])
    due = ('F_product', 'F_statistics', 'F_acted') + staged.THREE + (('C_product', 'C_profile') if 'C' in got else ())
    still = [a for a in due if staged.kept(got, a) is None or a in staged.WHERE and head(a) and not staged.settled(head(a)['document'])]
    lost = head('F_product')['gate']['pass'] and 'C' not in got
    spare = 'absent' if away and (still or changed or lost) else 'there or not needed'
    if x and x['handed']['receipts'] == got and x.get('changed', []) == changed and x.get('spare', 'there or not needed') == spare:
        return x, number_of(states[-1])
    donors = ((head('F_projection') or dict(document={}))['document'].get('donor_sequence') or {}).get('item12_sha256')
    ended = None if not lost or staged.kept(got, 'C_product') else failed.get('C', 'the_process_ended')
    base = x['handed'] if x else dict(seed=seed, index=read_json(r.path('PRELABEL', seed))['index'], record_error=None, item12=None, unrecorded={}, failure=ended)
    base = dict(base, receipts=got, item12=base['item12'] or donors, failure=ended if base['failure'] == 'the_process_ended' else base['failure'],
"""),
 ("""                open=still + (['C'] if lost and not x and 'C' not in failed else []), unlogged=sorted(set(got) - set(logged)), made='from the sealed files'), None
""", """                open=still + (['C'] if lost and (not x or 'C' in x['open']) and 'C' not in failed else []), changed=changed, spare=spare,
                unlogged=sorted(set(seen) - set(logged)), made='from the sealed files; failed tries only as far as the logs name them'), None


def opens(x):
    \"\"\"What the joint step will do with this hand-over, tried before it is final: it opens no journal and no label.\"\"\"
    def read(arm):
        p, = [Path(f) / arm for f in x['folders'] if (Path(f) / arm).exists()]
        return p.read_bytes()
    try:
        staged.restore(x['handed'], read, x['handed']['index'])
    except Exception as e:
        c.say(step='seed', seed=x['seed'], state='the joint step could not open this hand-over', **c.fault(e))
        raise Refused('joint_step_would_refuse') from None
"""),
 ("""    if rc not in (0, 3) or x['open'] or x.get('unlogged'):
""", """    asks = {a: x[a] for a in ('open', 'changed', 'unlogged') if x.get(a)}
    if rc not in (0, 3) or asks:
"""),
 ("""state='a person may let it through', rc=rc, open=x['open'], unlogged=x.get('unlogged', []), hold=hold, order=order.name)
""", """state='the spare disk is not there: put it back and give the line again; only if it is lost, a person may let it through' if x.get('spare') == 'absent' else 'a person may let it through', rc=rc, **asks, hold=hold, order=order.name)
"""),
 ("""        judged = sha(wire(o))
    try:
        c.whole(r.path('HANDED', seed), wire(dict(x, acceptance=rc""", """        judged = sha(wire(o))
    opens(x)
    try:
        c.whole(r.path('HANDED', seed), wire(dict(x, acceptance=rc"""),
)
change('parent41.py',
 ("for p in r.records(int(name), b).glob('*/F_product*')), 'attempt_consumed')\n",
  "for p in r.records(int(name), b).glob('*/F_product*')),\n         'spare_disk_absent' if r.spare and not r.records(int(name), True).is_dir() else 'attempt_consumed')\n"),
)
