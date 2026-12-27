"""Builds staged_r5.py from staged_r4.py by exact replacements: reply 03 and the first review. Writes the differences to
the delivered version, to r4 and to the original. Each old text must occur exactly once. No arguments."""
import difflib
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
PIN = 'f5aa2af525b1d0b34f52e731440dceb11d77b37502fb861ca3f51d154cf6d467'
EDITS = [
('Supersedes staged_r3.py, staged_r2.py and staged.py (167e690a), all kept.', 'Supersedes staged_r4.py, staged_r3.py, staged_r2.py and staged.py (167e690a), all kept.'),
('''  F_projection  supplement 02: projection and sign at site S7 (projection32), registered summaries only
  F_profile     supplement 02: item 12b, evaluation side (profile32), registered summaries only
''', '''  F_projection  supplement 02: projection and sign at site S7 (projection33), registered summaries only
  F_profile     supplement 02: item 12b, evaluation side (profile33), registered summaries only
  C_profile     reply 03: item 12b on arm C with the windows and tiers of F, and C minus F, summaries only
'''),
('''a fresh private folder under the name F_product. A fault inside projection32 or profile32 is that record's own state.
Both take the trajectories they need from the label stream while it runs once, and hold them in memory only.
projection32.ready() comes''', '''a fresh private folder under the name F_product. A fault inside projection33 or profile33 is that record's own state.
Both take the trajectories they need from the label stream while it runs once, and hold them in memory only. If one of
them failed, what the stream left for it stays on out.held, in memory only. unfinished(out) names everything that
exists only in this process: while it is not empty, the parent must not end the process.
Reply 03: the F and C journals (version 2) hold no FDE per action, since known endpoints and three or more distances
give back the true endpoint. F_statistics holds one number per window instead, S_native_FDE_gain.
projection33.ready() comes'''),
('import fields31, projection32, profile32\n', 'import fields31, projection33, profile33\n'),
('self.put(wire(dict(version=1,seed=seed,arm=arm,source=pin(source),', 'self.put(wire(dict(version=2,seed=seed,arm=arm,source=pin(source),'),
("columns=['ADE','weighted64','min6','FDE','gain_ADE','gain_weighted64','gain_min6','gain_FDE'],", "columns=['ADE','weighted64','min6','gain_ADE','gain_weighted64','gain_min6'],"),
('l=np.column_stack((b.J,b.weighted,b.minimum,b.last))\n', 'l=np.column_stack((b.J,b.weighted,b.minimum))\n        self.last=b.last                # memory only, see endpoint_gain\n'),
('return np.array([b.J[0],b.weighted[0],b.minimum[0],b.last[0]],dtype=float)', 'return np.array([b.J[0],b.weighted[0],b.minimum[0]],dtype=float)'),
('''def statistics_record(out,z):
''', '''def endpoint_gain(fit,ends):
    """Per window: FDE of S0 minus FDE of the input S chose, both uncorrected as in native27; 0 where S did not act."""
    gain=np.zeros(len(ends))
    for i,(s0,swaps) in enumerate(ends):
        if fit.acted['S|F0'][i]:
            gain[i]=s0-swaps[int(fit.s_choice[i])]
    return finite(gain,(len(fit.s_choice),))

def statistics_record(out,z,ends):
'''),
('''    return head,dict({k:t[k] for k in t},S_choice=z.fit.s_choice)
''', '''    more={}
    try:
        more['S_native_FDE_gain']=endpoint_gain(z.fit,ends)
        head['S_native_FDE_gain']='FDE of S0 minus FDE of the input S chose, uncorrected, mm; 0 where S did not act'
    except Exception as e:
        head['S_native_FDE_gain']='absent, '+type(e).__name__
    return head,dict({k:t[k] for k in t},S_choice=z.fit.s_choice,**more)
'''),
('''def supplement_record(out,doc):
    return dict(source=out.receipts['F'],index=out.index,document=doc),{}
''', '''def supplement_record(out,doc,arm='F'):
    return dict(source=out.receipts[arm],formal=out.receipts['F'],index=out.index,document=doc),{}

def unfinished(out):
    """What exists only in this process. The parent ends the process only when this is empty."""
    arms=['F_product','F_statistics','F_projection','F_profile']+(['C_product','C_profile'] if 'C' in out.receipts else [])
    open_=[arm for arm in arms if kept(out.receipts,arm) is None]
    if out.held is not None:open_.append('held')
    return open_
'''),
('''           item12=state['item12'],projection=None,profile=None)
''', '''           item12=state['item12'],projection=None,profile=None,profile_C=None)
'''),
('''    for part in ('F_statistics','F_projection','F_profile'):
''', '''    for part in ('F_statistics','F_projection','F_profile','C_profile'):
'''),
('''                need(g['source']==receipts['F'] and g['index']==index)
                if part=='F_statistics':out.gate=fields31.back(g['table'])
                else:setattr(out,part[2:],g['document'])
''', '''                need(g['source']==receipts[part[0]] and g['index']==index)
                if part=='F_statistics':out.gate=fields31.back(g['table'])
                elif part=='C_profile':
                    need(g['formal']==receipts['F'])
                    out.profile_C=g['document']
                else:setattr(out,part[2:],g['document'])
'''),
('''    if arm:
        c,w=unpack(read(arm),receipts[arm],seed,arm)
        need(c['source']==receipts['C'] and c['formal']==receipts['F'])
        out.C=NS(locked=w['locked'],transfer=w['transfer'])
''', '''    if arm:
        # C stands beside F: a record of it that cannot be opened must not hold back the F tables.
        try:
            c,w=unpack(read(arm),receipts[arm],seed,arm)
            need(c['source']==receipts['C'] and c['formal']==receipts['F'])
            out.C=NS(locked=w['locked'],transfer=w['transfer'])
        except Exception as e:
            out.failure='C_product not restored, '+type(e).__name__
'''),
('''    core=projection32.ready()
    paths,bias=projection32.Held(core),profile32.Held()
''', '''    core=projection33.ready()
    paths,bias,ends=projection33.Held(core),profile33.Held(profile33.window),[]
'''),
('''            paths.add(m,a,y)
            bias.add(a,y,cv,m.history,speeds[-1])
''', '''            ends.append((jf.last[0],jf.last[[j for j,t in enumerate(m.physical) if t[0]==2]]))
            paths.add(m,a,y)
            bias.add(a,y,m.history,speeds[-1])
'''),
('''C=None,failure=None,record_error=None,unrecorded={},item12=None)
    keep(out,private,'F_product',lambda:product_record(out,draws))
    keep(out,private,'F_statistics',lambda:statistics_record(out,z))
    if passed:
        # The donors item 12a drew; their digest is taken here, apart from the analysis that uses them.
        out.item12=projection32.C.donor_sequence_sha256(ids,z.placebo[1])
        out.projection=projection32.seed(core,seed,ids,paths,z.placebo[1],out.item12)
    else:
        out.projection=projection32.not_run(seed,'usability_gate')
    out.profile=profile32.seed(seed,n,bias,draws)
    del paths,bias
    keep(out,private,'F_projection',lambda:supplement_record(out,out.projection))
    keep(out,private,'F_profile',lambda:supplement_record(out,out.profile))
    if not passed or cert is None:
        return out
''', '''C=None,failure=None,record_error=None,unrecorded={},item12=None,
           projection=None,profile=None,profile_C=None,held=None)
    keep(out,private,'F_product',lambda:product_record(out,draws))
    keep(out,private,'F_statistics',lambda:statistics_record(out,z,ends))
    # Supplement 02 and reply 03. No statement from here to the C stream may end this seed.
    try:
        if passed:
            # The donors item 12a drew; their digest is taken here, apart from the analysis that uses them.
            out.item12=projection33.C.donor_sequence_sha256(ids,z.placebo[1])
            out.projection=projection33.seed(core,seed,ids,paths,z.placebo[1],out.item12)
        else:
            out.projection=projection33.not_run(seed,'usability_gate')
    except Exception as e:
        out.projection=projection33.not_run(seed,'unexpected_'+type(e).__name__,'call')
    try:
        out.profile=profile33.seed(seed,n,bias,draws)
    except Exception as e:
        out.profile=profile33.not_run(seed,'unexpected_'+type(e).__name__,'F')
    if (passed and out.projection['status']!='complete') or out.profile['status']!='complete':
        out.held=dict(paths=paths,bias=bias)
    paths=None
    keep(out,private,'F_projection',lambda:supplement_record(out,out.projection))
    keep(out,private,'F_profile',lambda:supplement_record(out,out.profile))
    if not passed or cert is None:
        return out
    beside_F=profile33.Held(lambda a,y,i:profile33.again(a,y,bias.rows[i]))
'''),
('''            cbase.append(jc.row(m,a,y,O,cv_errors[i],chosen,values))
''', '''            cbase.append(jc.row(m,a,y,O,cv_errors[i],chosen,values))
            beside_F.add(a,y,i)
'''),
('        base=finite(cbase,(n,4))\n', '        base=finite(cbase,(n,3))\n'),
('''             dict(locked=out.C.locked,transfer=out.C.transfer)))
    return out
''', '''             dict(locked=out.C.locked,transfer=out.C.transfer)))
        try:
            out.profile_C=profile33.seed(seed,n,beside_F,draws,'C',bias.rows)
        except Exception as e:
            out.profile_C=profile33.not_run(seed,'unexpected_'+type(e).__name__)
        if out.profile_C['status']!='complete':
            out.held=dict(out.held or {},bias=bias,beside_F=beside_F)
        keep(out,private,'C_profile',lambda:supplement_record(out,out.profile_C,'C'))
    return out
'''),
('''    """Supplement 02, after combined(). Adds two documents; the registered results are not touched."""
    result.projection=projection32.together({s:parts[s].projection for s in three.SEEDS},
        {s:parts[s].item12 for s in three.SEEDS},ids,result.internal['passers'])
    result.profile=profile32.together({s:parts[s].profile for s in three.SEEDS})
''', '''    """Supplement 02 and reply 03, after combined(). Adds two documents; the registered results are not touched. Never
    raises an Exception. A record that is not there is named with its reason."""
    passers=result.internal['passers']
    def certificate(s):
        x=parts[s]
        why=('usability_gate' if s not in passers else 'C_failed_'+x.failure if x.failure and 'C' not in x.receipts else
             'C_not_run' if 'C' not in x.receipts else 'record_absent')
        return x.profile_C or profile33.not_run(s,why)
    def projection():
        return projection33.together({s:parts[s].projection for s in three.SEEDS},
            {s:parts[s].item12 for s in three.SEEDS},ids,passers)
    def profile():
        return profile33.together({s:parts[s].profile for s in three.SEEDS},{s:certificate(s) for s in three.SEEDS},passers)
    for name,build in (('projection',projection),('profile',profile)):
        try:
            doc=build()
            doc['records']={str(s):{k:v for k,v in parts[s].unrecorded.items() if name in k} for s in three.SEEDS}
        except Exception as e:
            doc=dict(status='failed',failure=dict(stage='beside',category='unexpected_'+type(e).__name__))
        setattr(result,name,doc)
'''),
]


def difference(old, new, out):
    a, b = old.read_text('utf-8').splitlines(True), (HERE / new).read_text('utf-8').splitlines(True)
    d = list(difflib.unified_diff(a, b, old.name, new, n=1))
    (HERE / out).write_text(''.join(d), 'utf-8', newline='\n')
    print(out, '+%d -%d' % (sum(l[0] == '+' for l in d) - 1, sum(l[0] == '-' for l in d) - 1))


raw = (HERE / 'staged_r4.py').read_bytes()
assert hashlib.sha256(raw).hexdigest() == PIN
t = raw.decode('utf-8')
for a, b in EDITS:
    assert t.count(a) == 1, (t.count(a), a[:90])
    t = t.replace(a, b)
(HERE / 'staged_r5.py').write_text(t, 'utf-8', newline='\n')
print('staged_r5.py', hashlib.sha256(t.encode('utf-8')).hexdigest())
difference(HERE / 'staged_r3.py', 'staged_r5.py', 'DIFF_staged_r5_from_r3.diff')
difference(HERE / 'staged_r4.py', 'staged_r5.py', 'DIFF_staged_r5_from_r4.diff')
difference(HERE / 'orig/staged.py', 'staged_r5.py', 'DIFF_staged_r5_from_original.diff')
