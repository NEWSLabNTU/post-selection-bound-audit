"""Version 40 from version 39 (kept): supplement 06 and the first reviewer's findings. Programs only; tests: make40t.py."""
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
NAMES = (('staged_r9', 'staged_r10'), ('endpoint39', 'endpoint40'), ('check_records39', 'check_records40'), ('check_extra39', 'check_extra40'),
         ('mtr_sink39', 'mtr_sink40'), ('make_shapes39', 'make_shapes40'), ('SHAPES39', 'SHAPES40'), ('drive39', 'drive40'), ('check_code39', 'check_code40'),
         *[('run_%s39' % x, 'run_%s40' % x) for x in ('endpoint', 'finish', 'joint', 'missing', 'records', 'refuse', 'seed')], ('records/r9', 'records/r10'))
text = {}


def new(name):
    t = (F / name).read_text('utf-8')
    for a, b in NAMES:
        t = t.replace(a, b)
        name = name.replace(a, b)
    text[name] = t
    return name


def sub(name, a, b, n=1):
    assert text[name].count(a) == n, (name, text[name].count(a), a[:100])
    text[name] = text[name].replace(a, b)


def save():
    for k, t in text.items():
        (F / k).write_text(t, 'utf-8', newline='\n')
    print(sorted(text))


# ------------------------------------------------------------------ endpoint40
s = new('endpoint39.py')
sub(s, '''Supersedes endpoint36.py (kept): each seed's record holds the digest of
the ordered window list its rows came from, and passing seeds with different lists give no pooled band. The numbers are the
same.''', '''Supersedes endpoint39.py and endpoint36.py (kept). Each seed's record
holds the digest of the ordered window list its rows came from; passing seeds that do not all have the list of the joint step
give no pooled value, neither point nor band. The numbers are the same.''')
sub(s, 'their ordered window lists must be the same. If they are not, the points stay, there is no band and the reason is given.',
    'their ordered window lists must be the same. If they are not, there is no pooled point and no band, and the reason is given\n'
    '(amendment 02 r5, 1.2: a mismatch blocks the aggregate). The values of each seed stay.')
sub(s, '''def pooled(docs, passers, n, band):
    """Points by pool(), bands from the replicate means of the passing seeds, which share each draw and one window list."""
    out = pool({s: docs[s]['cells'] for s in passers}, passers, n)
    if n > C.SUPPRESS_AT and not band:
        for c in out.values():
            c['ci95'] = None
    elif n > C.SUPPRESS_AT:
''', '''def pooled(docs, passers, n):
    """Points by pool(), bands from the replicate means of the passing seeds, which share each draw and one window list."""
    out = pool({s: docs[s]['cells'] for s in passers}, passers, n)
    if n > C.SUPPRESS_AT:
''')
sub(s, '''def together(docs, passers):
    """In the later joint process.''', '''def together(docs, ids, passers):
    """In the later joint process. ids: its ordered window list.''')
sub(s, '''            need(len({have[s]['windows'] for s in passers}) == 1, 'one number of windows')
            same = len({have[s]['order_sha256'] for s in passers}) == 1
            out['pooled'] = pooled(have, passers, have[passers[0]]['windows'], same)
            if not same:
                out.update(status='failed', failure=dict(stage='joint', category='window_lists_differ'),
                           reason='the ordered window lists of the passing seeds differ: points only, no pooled band')
''', '''            if {(have[s]['windows'], have[s]['order_sha256']) for s in passers} == {(len(ids), C.ids_digest(ids))}:
                out['pooled'] = pooled(have, passers, len(ids))
            else:
                out.update(status='failed', failure=dict(stage='joint', category='window_lists_differ'), reason='the passing '
                           'seeds and the joint step do not have one ordered window list: no pooled point and no pooled band')
''')

# ------------------------------------------------------------------ mtr_sink40: text only
s = new('mtr_sink39.py')
sub(s, 'Supersedes mtr_sink34.py (this text only)', 'Supersedes mtr_sink39.py and mtr_sink34.py (this text only)')

# ------------------------------------------------------------------ staged_r10
s = new('staged_r9.py')
sub(s, 'Supersedes staged_r8.py back to', 'Supersedes staged_r9.py back to')
sub(s, '''  C_product     the C series the paired step needs
''', '''  F_acted       supplement 06: per arm and window whether the arm acted, as the registered fit decided it when it scored,
                and whether the window has an input to replace; private, not opened by the joint step
  C_product     the C series the paired step needs
''')
sub(s, '''is missing under new names and computes a failed analysis again; if the parent also hands over the decoded inputs of F
and C opened once more, which hold no label, the collection is repeated too. Each window of a second pass must give the
three losses of every input of the first one bit for bit (a digest per window stays in memory), so another ledger is
refused, also one that differs in a single input; and the draws must be the registered ones.''',
    '''is missing under new names and computes a failed analysis again; if the parent also hands over the decoded inputs of F
and C opened once more, which hold no label, the collection is repeated too. Each window of a second pass must give bit
for bit what the first one gave (a digest per window stays in memory): the three losses and the retained raw IDs of every
input, and for F the past track. Another ledger is refused, also one that differs in a single input; and the draws must be
the registered ones.''')
sub(s, 'What finish() cannot complete stays named, and the parent waits for a person.',
    'A gain of zero does not say whether an arm acted; F_acted does, and it can be written later without another read.\n'
    'What finish() cannot complete stays named, and the parent waits for a person.')
sub(s, 'import fields31, projection39, profile39, endpoint40', 'import fields31, projection39, profile39, endpoint40')
sub(s, '''class Journal:
''', '''def mark(m,a,losses,past):
    """Digest of one window as a pass saw it: the losses and the retained raw IDs of every input; past: also the track that item
    12b starts from. It stands beside the read: if it cannot be formed there is none, and a second pass is refused."""
    try:
        d=sha256(losses.tobytes()+np.asarray(a.k,dtype='<i8').tobytes())
        if past:
            d.update(np.array(m.history['s0_obj_trajs'][0,:,:2],dtype=float).tobytes())
            d.update(np.array(m.history['s0_obj_trajs_mask'][0],dtype=bool).tobytes())
        return d.digest()
    except Exception:
        return None

class Journal:
''')
sub(s, '''        self.seen=[]                                                       # one digest per window, in memory only
''', '''        self.seen,self.past=[],formal is None                              # one digest per window, in memory only
''')
sub(s, 'self.seen.append(sha256(l.tobytes()).digest())', 'self.seen.append(mark(m,a,l,self.past))')
sub(s, '''def repeat(h,stream,first,row):
    """Decoded inputs once more, in the registered order, with the truth that stayed in memory. first: per window the digest
    of ADE, weighted ADE and minADE of every input in the first pass. The same, or this is not the ledger that was read."""
''', '''def repeat(h,stream,first,row,past):
    """Decoded inputs once more, in the registered order, with the truth that stayed in memory. first: per window the mark()
    of the first pass. The same, or this is not the ledger that was read."""
''')
sub(s, '''        need(sha256(np.column_stack((b.J,b.weighted,b.minimum)).tobytes()).digest()==first[i])
''', '''        need(first[i] is not None and mark(m,a,np.column_stack((b.J,b.weighted,b.minimum)),past)==first[i])
''')
sub(s, "repeat(h,again,h.seen['F'],lambda i,m,a,y:rows.add(m,a,y,h.speeds[i]))", "repeat(h,again,h.seen['F'],lambda i,m,a,y:rows.add(m,a,y,h.speeds[i]),True)")
sub(s, "repeat(h,certificate,h.seen['C'],lambda i,m,a,y:c.add(a,y,i))", "repeat(h,certificate,h.seen['C'],lambda i,m,a,y:c.add(a,y,i),False)")
sub(s, '''def certificate_record(out):
''', '''def acted_record(out,z):
    """The decisions the registered fit took when it scored, copied and never worked out from a gain: an arm that acted without
    changing the error counts as acted. Not acting has two kinds, kept apart: no input to replace, and one that was not used."""
    head=dict(source=out.receipts['F'],index=out.index,gate=fields31.gate(out.product.gate))
    if not out.product.gate['pass']:
        return head,{}
    acted=z.fit.acted
    can=np.array([any(t[0]==2 for t in native.menu(slots,outs)) for _,slots,outs,_ in z.fixed_menu])
    need(set(acted)==set(z.fit.totals)-{'baseline'} and np.array_equal(can,acted['C|F0']))
    need(all(v.dtype==bool and v.shape==can.shape and not (v&~can).any() for v in acted.values()))
    head.update(order_sha256=projection39.C.ids_digest([k for k,*_ in z.fixed_menu]),
                counts={k:dict(acted=int(v.sum()),abstained=int((can&~v).sum()),not_replaceable=int((~can).sum())) for k,v in acted.items()},
                arms='1 = the arm acted, 0 = it did not; replaceable: 1 = the window has an input to replace; taken from fit.acted')
    return head,dict({k:acted[k] for k in acted},replaceable=can)

def certificate_record(out):
''')
sub(s, "for arm in ('F_product','F_statistics')+THREE+", "for arm in ('F_product','F_statistics','F_acted')+THREE+")
sub(s, '''('F_statistics',lambda:statistics_record(out,h.z)),
''', '''('F_statistics',lambda:statistics_record(out,h.z)),
                      ('F_acted',lambda:acted_record(out,h.z)),
''')
sub(s, '''    keep(out,private,'F_statistics',lambda:statistics_record(out,z))
''', '''    keep(out,private,'F_statistics',lambda:statistics_record(out,z))
    keep(out,private,'F_acted',lambda:acted_record(out,z))
''')
sub(s, "return endpoint40.together({s:parts[s].endpoint for s in three.SEEDS},passers)", "return endpoint40.together({s:parts[s].endpoint for s in three.SEEDS},ids,passers)")

# ------------------------------------------------------------------ check_records40
s = new('check_records39.py')
sub(s, 'Supersedes check_records38.py (kept)', 'Supersedes check_records39.py (kept)')
sub(s, '''    F_projection  intervals = the registered function''', '''    F_acted       a flag of 0 or 1 per arm and window; the S flags = the inputs S chose, their counts = those the reader took;
                  an arm that did not act has the gain of C-eval bit for bit; M1 acts where N6 does; C-train wherever there is an input to
                  replace, no arm elsewhere; no action where the threshold of the fold is infinite; N6-1se and N6 are nested as their
                  thresholds are; windows without an input to replace = those of the F journal; on C, S and N6 differ from
                  C-eval only where they acted
    F_projection  intervals = the registered function''')
sub(s, "ARMS = ('C', 'CG',", "INF = float('inf')\nARMS = ('C', 'CG',")
sub(s, "              F_statistics=['baseline'] + [a + '|F0' for a in ARMS] + ['N6-1se', 'M1', 'M2', 'S_choice'])\n",
    "              F_statistics=['baseline'] + [a + '|F0' for a in ARMS] + ['N6-1se', 'M1', 'M2', 'S_choice'],\n"
    "              F_acted=[a + '|F0' for a in ARMS] + ['N6-1se', 'M1', 'M2', 'replaceable'])\n")
sub(s, "            F_statistics=({'gate', 'table', 'choices', 'unit', 'arms'}, {'gate', 'table'}),", "            F_statistics=({'gate', 'table', 'choices', 'unit', 'arms'}, {'gate', 'table'}),\n"
    "            F_acted=({'gate', 'order_sha256', 'counts', 'arms'}, {'gate'}),")
sub(s, '''selected = lambda v, f:''', '''def acted(h, v, s, p, ids, f, bad, held):
    """The decisions against everything else the seed has sealed. s, p: F_statistics and F_product, or None."""
    who = 'F_acted: '
    if any(x is not None and x[0]['gate'] != h['gate'] for x in (s, p)):
        bad.append(who + 'another gate than F_product or F_statistics')
    if not h['gate']['pass']:
        return
    window_list(who, h, ids, bad)
    if not all(np.isin(x, (0, 1)).all() for x in v.values()):
        bad.append(who + 'a flag that is neither 0 nor 1')
        return
    on = {k: x == 1 for k, x in v.items()}
    can = on.pop('replaceable')
    if not np.array_equal(can, [r['rows'] > 1 + r['order_rows'] for r, _ in f]):
        bad.append(who + 'windows with an input to replace are not those of the F journal')
    if set(h['counts']) != set(on):
        bad.append(who + 'counts of every arm')
        return
    for k, x in on.items():
        if h['counts'][k] != dict(acted=int(x.sum()), abstained=int((can & ~x).sum()), not_replaceable=int((~can).sum())):
            bad.append(who + k + ': its counts are not those of its flags')
        if (x & ~can).any():
            bad.append(who + k + ' acts without an input to replace')
    if not np.array_equal(on['C|F0'], can) or not np.array_equal(on['M1'], on['N6|F0']):
        bad.append(who + 'C-train acts wherever it can, M1 where N6 does')
    if p is not None:
        c = p[0]['native27']
        if h['counts']['S|F0'] != dict(acted=c['acted'], abstained=c['abstain_nonempty'], not_replaceable=c['empty_swap']):
            bad.append(who + 'S|F0: its counts are not those of the native totals')
    if s is None:
        return
    t, fold = s[1], np.array([features.scenario_fold(x) for x in ids])
    if not np.array_equal(on['S|F0'], t['S_choice'] >= 0):
        bad.append(who + 'S|F0 and the inputs S chose are not the same decisions')
    bad += [who + k + ' has a gain of its own in a window where it is said not to have acted' for k, x in on.items() if (t[k] != t['baseline'])[~x].any()]
    tau = {k: {r['outer_fold']: fields31.back(r['chosen'])['tau'] for r in x} for k, x in s[0]['choices'].items() if k != 'C|F0'}
    bad += [who + '%s acts in fold %d, whose threshold is infinite' % (k, a) for k, x in tau.items() for a, y in x.items() if y == INF and on[k][fold == a].any()]
    one, six = on['N6-1se'], on['N6|F0']
    for a in range(5):
        x, y, at = tau['N6-1se'][a], tau['N6|F0'][a], fold == a
        if x >= y and (one & ~six)[at].any() or x <= y and (six & ~one)[at].any():
            bad.append(who + 'N6-1se and N6 in fold %d do not follow their thresholds' % a)
    if (one & ~six).any():
        held.append(who + 'N6-1se acts in %d windows where N6 does not: its loss on C cannot be put together there' % (one & ~six).sum())


selected = lambda v, f:''')
sub(s, "for arm in ('F_product', 'F_statistics', 'F_projection', 'F_profile', 'F_endpoint'):\n            self.open(",
    "for arm in ('F_product', 'F_statistics', 'F_acted', 'F_projection', 'F_profile', 'F_endpoint'):\n            self.open(")
sub(s, "        self.ask(bad, 'F_profile', lambda: profile('F',", "        self.ask(bad, 'F_acted', lambda: acted(*self.got['F_acted'], s, p, self.ids, self.rows, bad, held))\n        self.ask(bad, 'F_profile', lambda: profile('F',")
sub(s, '''        if 'F_statistics' in self.got:
            self.ask(bad, 'F_statistics', beside)
''', '''
        def decisions():
            v, x = self.got['F_acted'][1], np.array([r['fixed'] for r, _ in c])                        # C-eval, N6, S, S0, C-train
            if (x[:, 1] != x[:, 0])[v['N6|F0'] == 0].any() or (x[:, 2] != x[:, 0])[v['S|F0'] == 0].any():
                bad.append('C: N6 or S differs from C-eval in a window where F_acted says it did not act')
        if 'F_statistics' in self.got:
            self.ask(bad, 'F_statistics', beside)
        self.ask(bad, 'F_acted', decisions)
''')
sub(s, 'import endpoint40 as P4\nimport fields31\n', 'import endpoint40 as P4\nimport fields31\nfrom fit29 import features\n')

# ------------------------------------------------------------------ check_extra40
s = new('check_extra39.py')
sub(s, 'Supersedes check_extra38.py (kept)', 'Supersedes check_extra39.py (kept)')
sub(s, '''beside them, and for every passing seed whose C journal is sealed its C status and its table of C against F.''',
    '''beside them, and for every passing seed whose C journal is sealed its C status and its table of C against F. In the same way the
stored members are asked whether they hold a list longer than any registered one (a value or a flag per window, the replicate
means) or the name of a window, and whether what is not computed is named as absent, never as a number. The folder holds these
eight files and no other.''')
sub(s, '''    m = Memory()
''', '''    m = Memory()
    m.files[''] = names                                              # the window list, for contents()
''')
sub(s, '''def due_of_C(''', '''LONGEST = 5                                                          # the pooled fields; the registered ones have 2 or 3 entries
ABSENT = ('fixed6', 'replace', 'magnitude_motion', 'sign_motion')


def every(x):
    """Each entry of a JSON value with the key it stands under."""
    todo = [('', x)]
    while todo:
        k, x = todo.pop()
        yield k, x
        todo += x.items() if isinstance(x, dict) else [('', v) for v in x] if isinstance(x, list) else []


def contents(kind, d, names):
    """What no member may hold, asked of the stored bytes alone."""
    bad, stated = [], 0
    for k, x in every(d):
        if isinstance(x, list) and len(x) > LONGEST:
            bad.append('a list of %d entries' % len(x))
        if k in names or isinstance(x, str) and x in names:
            bad.append('the name of a window')
        if kind == 'projection' and k == 'absent':
            stated += 1
            if not isinstance(x, dict) or set(x) != set(ABSENT) or not all(isinstance(v, str) and v.startswith('absent:') for v in x.values()):
                bad.append('what is not computed is not named as absent')
        elif kind == 'projection' and k in ABSENT and x is not None and not (isinstance(x, str) and x.startswith('absent:')):
            bad.append(k + ' has a value')
    if kind == 'projection' and not stated:
        bad.append('what is not computed is not named as absent')
    return ['%s: %s' % (N[kind], x) for x in sorted(set(bad))]


def due_of_C(''')
sub(s, '''    want = json.loads(files[N['exit']])
''', '''    want, windows = json.loads(files[N['exit']]), set(files[''])
    bad += [p.name + ': does not belong in this folder' for p in sorted(folder.iterdir()) if p.name not in N.values()]
''')
sub(s, '''                a, h = reported(key, json.loads(have), want['passers'], away)
                bad += a
''', '''                a, h = reported(key, json.loads(have), want['passers'], away)
                bad += a + contents(key, json.loads(have), windows)
''')
if __name__ == '__main__':
    save()
