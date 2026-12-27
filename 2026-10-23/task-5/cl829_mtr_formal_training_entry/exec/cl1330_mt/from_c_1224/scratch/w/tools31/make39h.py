"""What the first reviewer of version 38 found in the acceptance program."""
import sys
sys.path.insert(0, str(__import__('pathlib').Path(__file__).parent))
import make39g as G
M = G.M
s = 'check_records39.py'
M.sub(s, '''                gains equal S0 minus the action; C names the input S chose, the same as F_statistics
''', '''                gains equal S0 minus the action; C names the input S chose, the same as F_statistics; the header has the fixed
                words and four digests, a row only names of agents, the counts that follow from them and one number (CV)
''')
M.sub(s, '''    F_projection  intervals = the registered function on the stored replicates; counts and ratios agree; what is not computed
                stands there as absent, never as a number
''', '''                  E, H, Hdel, Hdelall, W, CV and model_minus_CV = those worked out from the F journal
    F_projection  intervals = the registered function on the stored replicates; counts and ratios agree; losses, actions and
                  deletions of both versions = those of the F journal; what is not computed is absent, never a number
''')
M.sub(s, '''    C_product     locked = the five choices in the C journal; transfer = S0 minus the C-train choice
''', '''    C_product     locked = the five choices in the C journal; transfer = S0 minus the C-train choice
Tied to the seed by the header alone, not by value: the other arms of the table, the choices, item 12a, the executed share,
item 12b of F, and which draw each replicate row belongs to.
''')
M.sub(s, "band = lambda x:", "digest = lambda x: isinstance(x, str) and re.fullmatch('[0-9a-f]{64}', x) is not None\nband = lambda x:")
M.sub(s, "            or h['fixed_columns'] != ['C_eval', 'N6', 'S', 'S0', 'C_train'] or b'FDE' in blob[:at]:\n",
 "            or h['fixed_columns'] != ['C_eval', 'N6', 'S', 'S0', 'C_train'] or b'FDE' in blob[:at] \\\n"
 "            or (h['menu'], h['unit'], h['dtype'], h['order_slots']) != ('fit29.native.menu(slots,outs)', 'mm', '<f8', '1..m') \\\n"
 "            or not all(map(digest, (h['source'], h['order'], h['index']))) or not (h['formal'] is None if name == 'F' else digest(h['formal'])):\n")
M.sub(s, 'def journal(blob, bad, name):\n', '''def described(r, name):
    """Kind and size of every entry of a row: nothing but names of agents, counts that follow from them, and one CV loss."""
    there = [x for x in r['slots'] if x is not None]
    m, k = len(there) - 1, len(r['outs'])
    return (all(isinstance(x, str) for x in [r['sid'], *there, *r['outs']]) and type(r['ix']) is int and len(r['slots']) == 32
            and (r['order_rows'], r['rows']) == (m, 1 + m + m * k) and (r['cv_mm'] is None or number(r['cv_mm']))
            and (r['selected'] is None and r['fixed'] is None if name == 'F' else
                 type(r['selected']) is int and 0 <= r['selected'] < r['rows'] and all(map(number, r['fixed']))))


def journal(blob, bad, name):
''')
M.sub(s, "        rows.append((r, x))\n        at = end", "        if not described(r, name):\n            bad.append('%s: entries of the row of window %d' % (name, len(rows)))\n        rows.append((r, x))\n        at = end")
M.sub(s, "        at = end + x.nbytes + o.nbytes\n    return h, rows\n", "        at = end + x.nbytes + o.nbytes\n    if any(len({r[k] for r, _ in rows}) != len(rows) for k in ('sid', 'ix')):\n        bad.append(name + ': a window twice')\n    return h, rows\n")
# projection: counts from the journal, and a pooled correlation of constant values
M.sub(s, 'def projection(d, ids, seed, bad, held):\n', '''def counted(f):
    """Losses and actions over 1 mm, minADE then Top-1, and the number of deletions: from the F journal."""
    x = np.concatenate([x[1:1 + r['order_rows']] for r, x in f])
    return [int(v) for k in (5, 3) for v in ((x[:, k] < -1).sum(), (abs(x[:, k]) > 1).sum())] + [len(x)]


def projection(d, ids, f, seed, bad, held):
''')
M.sub(s, "        elif blank(v) and k in hidden:\n            held.append(who + k)\n", "        elif blank(v) and (k in hidden or re.fullmatch('companion/[^/]+/[^/]+/pooled', k)):          # or: all values equal\n            held.append(who + k)\n")
M.sub(s, "    if p['windows'] != n:\n", '''    small = lambda have, want: have == want or have is None                 # None: held back, checked above
    a, b, last = p['primary'], p['variants']['top1'], d['raw_id']['deletions']
    if not all(map(small, (a['losses'], a['actions'], b['losses'], b['actions'], last), counted(f))):
        bad.append(who + 'losses, actions or deletions are not those of the F journal')
    if p['windows'] != n:
''')
M.sub(s, "projection(doc('F_projection'), self.ids, self.seed,", "projection(doc('F_projection'), self.ids, self.rows, self.seed,")
# table from the journal
M.sub(s, 'def statistics(h, v, p, f, n, bad, held):\n', '''def totals(f):
    """Seven rows of the table worked out from the F journal, mm."""
    best = lambda v: max(0., float(v.max())) if len(v) else 0.
    m = [r['order_rows'] for r, _ in f]
    drop, swap = [x[1:1 + k, 3] for (_, x), k in zip(f, m)], [x[1 + k:, 3] for (_, x), k in zip(f, m)]
    cv = np.array([np.nan if r['cv_mm'] is None else r['cv_mm'] for r, _ in f], dtype=float)
    e = np.array([x[0, 0] for _, x in f])
    out = dict(E=e, H=[best(b) for b in swap], Hdel=[best(a) if len(b) else 0. for a, b in zip(drop, swap)], Hdelall=[best(a) for a in drop],
               W=[best(-b) for b in swap], CV=cv, model_minus_CV=e - cv)
    return {k: (int(np.isfinite(x).sum()), float(np.nanmean(x)) if np.isfinite(x).any() else None) for k, x in out.items()}


def statistics(h, v, p, f, n, bad, held):
''')
M.sub(s, "    if p is not None and h['gate'] != p[0]['gate']:\n", '''    for k, (size, mean) in totals(f).items():
        if t and (t[k]['n'] != size or size > 4 and abs(t[k]['mean'] - mean) > 1e-9):
            bad.append(who + k + ' is not that of the F journal')
    if p is not None and h['gate'] != p[0]['gate']:
''')
# the gate when F_product cannot be read; a C that ran to its end without anything beside it
M.sub(s, '''        first = latest(self.folders, 'F_product')
        passed = self.passed = bool(first and json.loads(first.partition(b'\\n')[0])['gate']['pass'])
''', '''        first = latest(self.folders, 'F_product') or latest(self.folders, 'F_statistics')
        passed = self.passed = bool(first and json.loads(first.partition(b'\\n')[0])['gate']['pass'])
''')
M.sub(s, "            return 'not there', ['its journal ends after %d of %d windows' % (len(c), self.n)]\n", '''            return 'not there', ['its journal ends after %d of %d windows' % (len(c), self.n)]
        if not there:
            return 'refused', ['C: every window is there, and nothing beside it. Look at receipts and unfinished(): without a receipt of C its '
                               'stream failed at the end and C is not there, F stands; with one, finish() can still write the two records']
''')
M.sub('make_shapes39.py', "out |= {'F_projection\\tdocument/raw_id/", '''out |= {'F_product\\texecuted/absent\\ttext ' + x for x in ('independent W1', 'independent W2', 'independent W4', 'executed N6 share')}     # executed29.py
out |= {'F_projection\\tdocument/raw_id/''')
# the tests
s = 'run_records39.py'
M.sub(s, "for arm in ['F_product', 'F_statistics', 'F_projection', 'F_profile', 'F_endpoint'] + ['C_product', 'C_profile'] * passed:\n    variant('one array", '''def rows(change, first=None):
    """Every row descriptor of a journal changed, and its header by first."""
    def inner(blob):
        line, _, rest = blob.partition(b'\\n')
        h = json.loads(line)
        if first:
            first(h)
        out = [wire(h)]
        while rest:
            line, _, rest = rest.partition(b'\\n')
            r = json.loads(line)
            size = 48 * r['rows'] + 16 * r['order_rows']
            change(r)
            out += [wire(r), rest[:size]]
            rest = rest[size:]
        return b''.join(out)
    return inner


same, ROWS = lambda r: None, [1.] * d.n
d.check('the rows taken apart and put together again are the same bytes', rows(same)((folder / 'F').read_bytes()) == (folder / 'F').read_bytes(), True)
for name, change in (('CV loss is a list with the FDE', lambda r: r.update(cv_mm=[r['cv_mm'], 5.5])), ('CV loss is a text', lambda r: r.update(cv_mm='5.5')),
                     ('superset index holds the FDE', lambda r: r.update(ix=5.5)), ('an FDE added to the slots', lambda r: r['slots'].append(5.5)),
                     ('outside list holds the future', lambda r: r.update(outs=[[1., 2.]] * 30)), ('chosen input holds the FDE', lambda r: r.update(selected=5.5)),
                     ('fixed column holds the FDE', lambda r: r.update(fixed=[5.5] * 5)), ('one window name for all', lambda r: r.update(sid='same')),
                     ('one superset index for all', lambda r: r.update(ix=0))):
    variant('F rows: ' + name, 'F', rows(change))
for name, change in (('menu', ROWS), ('source', ROWS), ('order', ROWS), ('index', 'x'), ('unit', 'm'), ('dtype', '<f4'), ('formal', 'f' * 64)):
    variant('F header: another ' + name, 'F', rows(same, lambda h: h.update({name: change})))
if passed:
    for name, change in (('CV loss is a list with the FDE', lambda r: r.update(cv_mm=dict(FDE=5.5))), ('an FDE added to the outside list', lambda r: r['outs'].append(5.5)),
                         ('chosen input holds the FDE', lambda r: r.update(selected=5.5)), ('no fixed columns', lambda r: r.update(fixed=[None] * 5))):
        variant('C rows: ' + name, 'C', rows(change))
for arm in ['F_product', 'F_statistics', 'F_projection', 'F_profile', 'F_endpoint'] + ['C_product', 'C_profile'] * passed:
    variant('one array''')
M.sub(s, "ROWS = [1.] * d.n\n", "")
M.sub(s, "    f = out / name\n", "    f = out / name.replace(':', '')\n")
M.sub(s, "variant('gate of F_statistics turned round',", '''for k in ('H', 'Hdel', 'Hdelall', 'W', 'CV', 'model_minus_CV'):
    variant('%s of the table moved by 1e-6 mm' % k, 'F_statistics', head(lambda x: x['table'][k].update(mean=x['table'][k]['mean'] + 1e-6)))
variant('gate of F_statistics turned round',''')
M.sub(s, "    variant('W2 larger by 50 mm in every window',", '''    for at in (('point', 'primary'), ('point', 'variants', 'top1')):
        for k in ('losses', 'actions'):
            def one_more(x):
                for a in at:
                    x = x[a]
                x[k] += 1
            variant('one more of the %s of %s' % (k, at[-1]), 'F_projection', document(one_more))
    variant('one deletion more in F_projection', 'F_projection', document(lambda x: x['raw_id'].update(deletions=x['raw_id']['deletions'] + 1)))
    variant('W2 larger by 50 mm in every window',''')
M.sub(s, "    for arm, change in (('F_statistics', head(lambda x: x.update(table=None))), ('F_product',", '''    f2 = out / 'C ended, nothing beside it'
    shutil.copytree(folder, f2, ignore=shutil.ignore_patterns('C_*'))
    code, bad, state, of_C, _, _ = K.verdict(f2)
    d.check('C complete, nothing beside it: F accepted, and the reason says where to look', (code, bad, state, len(of_C), 'receipts and unfinished()' in of_C[0]), (1, [], 'refused', 1, True))
    f3 = out / 'no F_product'
    shutil.copytree(folder, f3, ignore=shutil.ignore_patterns('F_product'))
    d.check('F_product alone is gone: it alone is named, C stays accepted', K.verdict(f3)[:3], (1, ['F_product: absent'], 'accepted'))
    f4 = out / 'constant pooled correlation'
    shutil.copytree(folder, f4)
    (f4 / 'F_projection').write_bytes(document(lambda x: x['companion']['top1']['delete'].update(pooled=None))((folder / 'F_projection').read_bytes()))
    d.check('a pooled correlation of equal values is blank: accepted, named as held back', (K.verdict(f4)[0], 'F_projection: companion/top1/delete/pooled' in K.verdict(f4)[4]), (0, True))
    for arm, change in (('F_statistics', head(lambda x: x.update(table=None))), ('F_product',''')
if __name__ == '__main__':
    for name, x in M.T.items():
        (M.F / name).write_text(x, 'utf-8', newline='\n')
    print('written', len(M.T))
