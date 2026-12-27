"""endpoint36.py from endpoint34.py (text and together()), and staged_r7.py from staged_r6.py."""
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')


def change(t, pairs):
    for old, new in pairs:
        assert t.count(old) == 1, (t.count(old), old[:90])
        t = t.replace(old, new)
    return t


e = change((F / 'endpoint34.py').read_text('utf-8'), [
    ('"""MTR WOMD (241), CL1334 supplement 04. CANDIDATE, not installed, issues nothing. Five descriptive endpoint\n',
     '"""MTR WOMD (241), CL1334 supplement 04. CANDIDATE, not installed, issues nothing. Supersedes endpoint34.py (kept): the\n'
     'numbers are the same; together() keeps the pooled values when only a seed that failed its gate is missing. Five descriptive endpoint\n'),
    ('What is written: the cells and the 2,000 replicate means of each field. No error of a single window or input is.\n',
     'What is written: the cells and the 2,000 replicate means of each field. No error of a single window or input is written\n'
     'as such. But the draws are fixed and public to the reader of the file, so the means are 2,000 equations: where fewer than\n'
     '2,000 windows can differ from zero, their single values can be solved from them. The records stay in the private folder.\n'),
    ('''def together(docs, passers):
    """In the later joint process. The replicates stay in the seeds' records."""
''', '''def pooled(docs, passers, n):
    """Points by pool(), bands from the replicate means of the passing seeds, which share each draw."""
    out = pool({s: docs[s]['cells'] for s in passers}, passers, n)
    if n > C.SUPPRESS_AT:
        R = np.array([docs[s]['replicates'] for s in passers], dtype=float)
        need(R.shape == (len(passers), REPLICATES, 5) and np.isfinite(R).all(), 'replicates')
        for k, x in zip(NATIVE + PAIRS, R.mean(0).T):
            out[k]['ci95'] = np.quantile(x, [.025, .975]).tolist()
    return out


def together(docs, passers):
    """In the later joint process. The replicates stay in the seeds' records. The pooled values need the passing seeds
    only; the document is complete only with all three."""
'''),
    ('''    try:
        for s in C.SEEDS:
            need(docs[s] and docs[s]['status'] == 'complete' and docs[s]['seed'] == s, 'record of every seed')
            EP.check_seed(docs[s]['cells'], docs[s]['windows'], s in passers)
        n = docs[C.SEEDS[0]]['windows']
        need(all(docs[s]['windows'] == n for s in C.SEEDS), 'the same windows')
        if len(passers) >= 2:
            out['pooled'] = pool({s: docs[s]['cells'] for s in passers}, passers, n)
            if n > C.SUPPRESS_AT:
                R = np.array([docs[s]['replicates'] for s in passers], dtype=float)
                need(R.shape == (len(passers), REPLICATES, 5) and np.isfinite(R).all(), 'replicates')
                for k, x in zip(NATIVE + PAIRS, R.mean(0).T):
                    out['pooled'][k]['ci95'] = np.quantile(x, [.025, .975]).tolist()
    except Exception as e:
        out.update(status='failed', pooled=None, failure=dict(stage='joint', category=PS.category_of(e)))
''', '''    try:
        have = {s: d for s, d in docs.items() if d and d['status'] == 'complete'}
        need(all(d['seed'] == s for s, d in have.items()) and len({d['windows'] for d in have.values()}) <= 1, 'one window list')
        for s, d in have.items():
            EP.check_seed(d['cells'], d['windows'], s in passers)
        if len(passers) >= 2 and set(passers) <= set(have):
            out['pooled'] = pooled(have, passers, have[passers[0]]['windows'])
        absent = [str(s) for s in C.SEEDS if s not in have]
        if absent:
            out.update(status='failed', failure=dict(stage='joint', category='seed_record_absent', seeds=absent))
    except Exception as e:
        out.update(status='failed', pooled=None, failure=dict(stage='joint', category=PS.category_of(e)))
''')])
(F / 'endpoint36.py').write_text(e, 'utf-8', newline='\n')

s = (F / 'staged_r6.py').read_text('utf-8')
a, b = s.index('A record whose write fails is written once more'), s.index('Offline candidate for fit29.')
s = s[:a] + '''A record is written under <arm>; if that fails, once more under the next free name (<arm>_2, <arm>_3, ...). The last
name written counts, see kept(). The faults are noted in unrecorded and change neither F nor C. A fault inside
projection33, profile33 or endpoint36 is that record's own state: it is stored as failed and says where.
unfinished(out) names the records that are not stored and the analyses that are stored as failed. While it is not empty
the parent must not end the process: out.held keeps the fitted seed, the truth of each window and what the stream left
for each analysis, in memory only. The parent then calls finish() with a sink on a fresh private folder. That writes what
is missing under new names and computes a failed analysis again; if the parent also hands over the decoded inputs of F
and C opened once more, which hold no label, the collection is repeated too. No label source is opened a second time.
What finish() cannot complete stays named, and the parent waits for a person. For F_product alone a loss would cost the
main table of every seed in the later joint process.
Reply 03 and supplement 04: the F and C journals (version 2) hold no FDE per action, and no record holds an FDE of a
window. This does not make the records free of the truth: the registered ADE per action with the known forecasts gives
back the whole future of a window, and the replicate means of F_endpoint can give back single windows (see endpoint36).
F, C and every record beside them stay in the private folder and are treated like the labels.
projection33.ready() comes before the first label: absent or changed registered files stop the seed with nothing read.
The parent stores handed(out) of each seed. restore() rebuilds a seed from that and its sealed records in a later
joint process, with the state of C as it was. No per-window placebo value, truth or error vector is written.
failed() ends one arm only: begin_exclusive for another arm may follow it.

''' + s[b:]
s = change(s, [
    ('Supersedes staged_r5.py, staged_r4.py, staged_r3.py, staged_r2.py and staged.py (167e690a), all kept. Statistics, streams, order of reading,\ndenominators and',
     'Supersedes staged_r6.py back to staged_r2.py and staged.py (167e690a), all kept.\nStatistics, streams, order of reading, denominators and'),
    (" resampling are unchanged. New: what a seed's process held only in memory is written by that\nprocess, through the same private sink, as more records with their own digests:",
     " resampling are unchanged.\nNew: what a seed's process held only in memory is written by that process, through the same private sink, as more\nrecords with their own digests:"),
    ('five endpoint aggregates (endpoint34)', 'five endpoint aggregates (endpoint36)'),
    ('import fields31, projection33, profile33, endpoint34', 'import fields31, projection33, profile33, endpoint36'),
    ('''    for name in (arm,arm+'_2'):
        try:''', '''    """Two tries, each under a name not used before in this process."""
    for _ in range(2):
        name=next(x for x in names(arm) if x not in out.receipts and x not in out.unrecorded)
        try:'''),
    ('''def keep(out,private,arm,build):''', '''def names(arm):
    yield arm
    k=2
    while True:
        yield '%s_%d'%(arm,k)
        k+=1

def keep(out,private,arm,build):'''),
    ('''    return next((name for name in (arm,arm+'_2') if name in receipts),None)
''', '''    """The last name written: a record made by finish() replaces a failed one."""
    return max((x for x in receipts if x==arm or x[:len(arm)+1]==arm+'_' and x[len(arm)+1:].isdigit()),key=lambda x:(len(x),x),default=None)
'''),
    ('''def unfinished(out):
    """What exists only in this process. The parent ends the process only when this is empty."""
    arms=['F_product','F_statistics','F_projection','F_profile','F_endpoint']+(['C_product','C_profile'] if 'C' in out.receipts else [])
    open_=[arm for arm in arms if kept(out.receipts,arm) is None]
    if out.held is not None:open_.append('held')
    return open_
''', '''THREE=('F_projection','F_profile','F_endpoint')
WHERE=dict(F_projection='projection',F_profile='profile',F_endpoint='endpoint',C_profile='profile_C')

def settled(doc):
    return doc is not None and (doc['status']=='complete' or doc['failure']['category']=='usability_gate')

def unfinished(out):
    """Records not stored and analyses stored as failed. The parent ends the process only when this is empty."""
    arms=('F_product','F_statistics')+THREE+(('C_product','C_profile') if 'C' in out.receipts else ())
    return [arm for arm in arms if kept(out.receipts,arm) is None or arm in WHERE and not settled(getattr(out,WHERE[arm]))]

class Rows:
    """What one pass of F leaves in memory for the three analyses. A fault ends only the collection it arises in."""
    def __init__(self,core):
        self.paths,self.bias,self.ends=projection33.Held(core),profile33.Held(profile33.window),profile33.Held(endpoint36.window)
    def add(self,m,a,y,speed):
        self.paths.add(m,a,y)
        self.bias.add(a,y,m.history,speed)
        self.ends.add(m,a,y)

def certificate_rows(rows):
    """Item 12b on arm C: its own trajectories, the windows, tiers and constant velocity of F."""
    return profile33.Held(lambda a,y,i:profile33.again(a,y,rows.bias.rows[i]))

def analyses(out,h,draws,arms):
    """Supplements 02 and 04 and reply 03 on complete rows. Whatever goes wrong in one is that document's own state."""
    n,passed=len(h.ids),h.z.gate['pass']
    def projection():
        if not passed:return projection33.not_run(out.seed,'usability_gate')
        # The donors item 12a drew; their digest is taken here, apart from the analysis that uses them.
        out.item12=projection33.C.donor_sequence_sha256(h.ids,h.z.placebo[1])
        return projection33.seed(h.core,out.seed,h.ids,h.rows.paths,h.z.placebo[1],out.item12)
    build=dict(
        F_projection=(projection,lambda why:projection33.not_run(out.seed,why,'call')),
        F_profile=(lambda:profile33.seed(out.seed,n,h.rows.bias,draws),lambda why:profile33.not_run(out.seed,why,'F')),
        F_endpoint=(lambda:endpoint36.seed(out.seed,n,h.rows.ends,draws,h.z.fit if passed else None),
                    lambda why:endpoint36.not_run(out.seed,why,'call')),
        C_profile=(lambda:profile33.seed(out.seed,n,h.beside_F,draws,'C',h.rows.bias.rows),lambda why:profile33.not_run(out.seed,why)))
    for arm in arms:
        run,otherwise=build[arm]
        try:
            doc=run()
            need(doc['status'] in ('complete','failed') and (doc['status']=='complete' or doc['failure']['category']))
        except Exception as e:
            doc=otherwise('unexpected_'+type(e).__name__)
        setattr(out,WHERE[arm],doc)

def store(out,private,arms):
    for arm in arms:
        keep(out,private,arm,lambda:supplement_record(out,getattr(out,WHERE[arm]),arm[0]))

def repeat(h,stream,row):
    """Decoded inputs once more, in the registered order, with the truth that stayed in memory."""
    n=0
    for i,(m,raw) in enumerate(stream):
        need((m.sid,m.superset_index)==(h.ids[i],h.origin[i]))
        row(i,m,native.decode('MTR',m.slots,m.outs,m.physical,raw),h.truth[i])
        n+=1
    need(n==len(h.ids))

def finish(out,private,draws,again=None,certificate=None):
    """By the parent, in the seed's own process, while unfinished(out) is not empty. private: a sink on a fresh private
    folder. again, certificate: (m, raw) of F and of C, opened once more by the parent; they hold no label. An exception
    from either leaves everything as it was. What is complete and stored is not touched. Returns unfinished(out)."""
    h,open_=out.held,unfinished(out)
    need(h is not None)
    todo=[arm for arm in open_ if arm in WHERE and not settled(getattr(out,WHERE[arm]))]
    rows,c=h.rows,h.beside_F
    if again is not None and todo:
        rows=Rows(h.core)
        repeat(h,again,lambda i,m,a,y:rows.add(m,a,y,h.speeds[i]))
    if certificate is not None and 'C_profile' in todo:
        c=certificate_rows(rows)
        repeat(h,certificate,lambda i,m,a,y:c.add(a,y,i))
    h.rows,h.beside_F=rows,c
    for arm,build in (('F_product',lambda:product_record(out,draws)),('F_statistics',lambda:statistics_record(out,h.z)),
                      ('C_product',lambda:certificate_record(out))):
        if arm in open_:keep(out,private,arm,build)
    analyses(out,h,draws,todo)
    store(out,private,[arm for arm in open_ if arm in WHERE])
    if not unfinished(out):out.held=None
    return unfinished(out)
'''),
    ('''def supplement_record(out,doc,arm='F'):''', '''def certificate_record(out):
    return (dict(source=out.receipts['C'],formal=out.receipts['F'],index=out.index),
            dict(locked=out.C.locked,transfer=out.C.transfer))

def supplement_record(out,doc,arm='F'):'''),
    ('''    paths,bias,ends=projection33.Held(core),profile33.Held(profile33.window),profile33.Held(endpoint34.window)
''', '''    rows=Rows(core)
'''),
    ("    fbase=[];speeds=[];cv_errors=[];receipts={}\n", "    fbase=[];speeds=[];cv_errors=[];receipts={}\n    truth=[]\n"),
    ('''            paths.add(m,a,y)
            bias.add(a,y,m.history,speeds[-1])
            ends.add(m,a,y)
''', '''            truth.append(np.array(y))
            rows.add(m,a,y,speeds[-1])
'''),
    ('projection=None,profile=None,profile_C=None,endpoint=None,held=None)', '''projection=None,profile=None,profile_C=None,endpoint=None,held=None)
    held=NS(core=core,ids=ids,origin=tuple(origin),z=z,truth=truth,speeds=speeds,rows=rows,beside_F=None)'''),
    ('''    beside_F=profile33.Held(lambda a,y,i:profile33.again(a,y,bias.rows[i]))
''', '''    held.beside_F=beside_F=certificate_rows(rows)
'''),
    ('''        keep(out,private,'C_product',lambda:(dict(source=receipts['C'],formal=receipts['F'],index=out.index),
             dict(locked=out.C.locked,transfer=out.C.transfer)))
''', '''        keep(out,private,'C_product',lambda:certificate_record(out))
'''),
    ('endpoint34.together(', 'endpoint36.together('),
])
i = s.index('    # Supplements 02 and 04 and reply 03. No statement from here to the C stream may end this seed.')
j = s.index('    held.beside_F=beside_F=certificate_rows(rows)')
s = s[:i] + '''    analyses(out,held,draws,THREE)
    store(out,private,THREE)
    if unfinished(out):out.held=held
    else:rows.paths=rows.ends=None
    if not passed or cert is None:
        return out
''' + s[j:]
i, j = s.index("        try:\n            out.profile_C=profile33.seed("), s.index('    return out\n\ndef combined(')
s = s[:i] + "        analyses(out,held,draws,['C_profile'])\n        store(out,private,['C_profile'])\n        if unfinished(out):out.held=held\n" + s[j:]
(F / 'staged_r7.py').write_text(s, 'utf-8', newline='\n')
