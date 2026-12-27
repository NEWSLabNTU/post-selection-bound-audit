"""Builds staged_r4.py from staged_r3.py and mtr_sink32.py from mtr_sink31.py by exact replacements, and writes the
differences to the previous versions and to the originals. Each old text must occur exactly once. No arguments."""
import difflib
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
PIN = {'staged_r3.py': 'b9ffc8ef603db1f0a7aa5e18a3741c597b99bcb969db64470a55d307cdf8d84e',
       'mtr_sink31.py': '5e7773b5f4e50a6a7c3087e63b7de5f7ebcecb44a4130b4d8d681b03cdcd93e2'}

STAGED = [
('''"""MTR WOMD (241), CL1334. Supersedes staged_r2.py and staged.py (167e690a), both kept.''',
 '''"""MTR WOMD (241), CL1334. Supersedes staged_r3.py, staged_r2.py and staged.py (167e690a), all kept.'''),
('''process, through the same private sink, as three more records with their own digests:''',
 '''process, through the same private sink, as more records with their own digests:'''),
('''  C_product     the C series the paired step needs
A failed record is noted in unrecorded and changes neither F nor C. For F_statistics and C_product that costs the
statistics or the C comparison of this seed. F_product is different: without it the later joint process has no main
table for any seed, so it is written a second time under the name F_product_2 if the first write fails. If both
fail, it exists only in this process: the parent must not end the process, mends the storage and calls keep() again.
The parent stores handed(out) of each seed.''',
'''  C_product     the C series the paired step needs
  F_projection  supplement 02: projection and sign at site S7 (projection32), registered summaries only
  F_profile     supplement 02: item 12b, evaluation side (profile32), registered summaries only
A record whose write fails is written once more under the name <arm>_2; both faults are noted in unrecorded and
change neither F nor C. If both fail, the record exists only in this process. For F_product that would cost the main
table of every seed in the later joint process: the parent must not end the process, and calls keep() with a sink on
a fresh private folder under the name F_product. A fault inside projection32 or profile32 is that record's own state.
Both take the trajectories they need from the label stream while it runs once, and hold them in memory only.
projection32.ready() comes before the first label: absent or changed registered files stop the seed with nothing read.
The parent stores handed(out) of each seed.'''),
('''from fit29.native import need, finite
import fields31
''', '''from fit29.native import need, finite
import fields31, projection32, profile32
'''),
('''def keep(out,private,arm,build):
    try:
        out.receipts[arm]=record(private,out.seed,arm,*build())
    except Exception as e:
        out.unrecorded[arm]=type(e).__name__
        try:
            private.failed(out.seed,arm,type(e).__name__)
        except Exception as fault:
            out.unrecorded[arm]+=', then '+type(fault).__name__
''', '''def keep(out,private,arm,build):
    for name in (arm,arm+'_2'):
        try:
            out.receipts[name]=record(private,out.seed,name,*build())
            return
        except Exception as e:
            out.unrecorded[name]=type(e).__name__
            try:
                private.failed(out.seed,name,type(e).__name__)
            except Exception as fault:
                out.unrecorded[name]+=', then '+type(fault).__name__

def kept(receipts,arm):
    return next((name for name in (arm,arm+'_2') if name in receipts),None)
'''),
('''def unpack(blob,token,seed,arm):''', '''def supplement_record(out,doc):
    return dict(source=out.receipts['F'],index=out.index,document=doc),{}

def unpack(blob,token,seed,arm):'''),
('''    """What the parent stores for the joint process: digests and states of one seed, no value of any result."""
    return dict(seed=out.seed,index=out.index,receipts=dict(out.receipts),failure=out.failure,
                record_error=out.record_error,unrecorded=dict(out.unrecorded))''',
'''    """What the parent stores for the joint process: digests and states of one seed, no value of any result."""
    return dict(seed=out.seed,index=out.index,receipts=dict(out.receipts),failure=out.failure,
                record_error=out.record_error,unrecorded=dict(out.unrecorded),item12=out.item12)'''),
('''    arm='F_product' if 'F_product' in receipts else 'F_product_2'
    need(arm in receipts and state['index']==index and not (failure and 'C_product' in receipts))
    h,v=unpack(read(arm),receipts[arm],seed,arm)
''', '''    arm=kept(receipts,'F_product')
    need(arm and state['index']==index and not (failure and kept(receipts,'C_product')))
    h,v=unpack(read(arm),receipts[arm],seed,arm)
'''),
('''           native27=None,executed=None,C=None,failure=failure,unrecorded=dict(state['unrecorded']),item_12a=None)
''', '''           native27=None,executed=None,C=None,failure=failure,unrecorded=dict(state['unrecorded']),item_12a=None,
           item12=state['item12'],projection=None,profile=None)
'''),
('''    if 'F_statistics' in receipts:
        g,_=unpack(read('F_statistics'),receipts['F_statistics'],seed,'F_statistics')
        need(g['source']==receipts['F'] and g['index']==index)
        out.gate=fields31.back(g['table'])
    if 'C_product' in receipts:
        c,w=unpack(read('C_product'),receipts['C_product'],seed,'C_product')
''', '''    for part in ('F_statistics','F_projection','F_profile'):
        # Beside the registered tables: one that cannot be opened is named and left out, the others go on.
        arm=kept(receipts,part)
        if arm:
            try:
                g,_=unpack(read(arm),receipts[arm],seed,arm)
                need(g['source']==receipts['F'] and g['index']==index)
                if part=='F_statistics':out.gate=fields31.back(g['table'])
                else:setattr(out,part[2:],g['document'])
            except Exception as e:
                out.unrecorded[arm]='not restored, '+type(e).__name__
    arm=kept(receipts,'C_product')
    if arm:
        c,w=unpack(read(arm),receipts[arm],seed,arm)
'''),
('''        out.failure='C_product '+state['unrecorded'].get('C_product','absent')
''', '''        out.failure='C_product '+state['unrecorded'].get('C_product_2','absent')
'''),
('''    jf=Journal(private,seed,'F',binding.F,binding.O,binding.index)
    fbase=[];speeds=[];cv_errors=[];receipts={}
''', '''    core=projection32.ready()
    paths,bias=projection32.Held(core),profile32.Held()
    jf=Journal(private,seed,'F',binding.F,binding.O,binding.index)
    fbase=[];speeds=[];cv_errors=[];receipts={}
'''),
('''            speeds.append(main.features.history_columns(m.history,k+len(m.outs),len(m.outs))[0][4])
''', '''            speeds.append(main.features.history_columns(m.history,k+len(m.outs),len(m.outs))[0][4])
            paths.add(m,a,y)
            bias.add(a,y,cv,m.history,speeds[-1])
'''),
('''           F_native=np.asarray(fbase),C=None,failure=None,record_error=None,unrecorded={})
    keep(out,private,'F_product',lambda:product_record(out,draws))
    if 'F_product' not in receipts:keep(out,private,'F_product_2',lambda:product_record(out,draws))
    keep(out,private,'F_statistics',lambda:statistics_record(out,z))
''', '''           F_native=np.asarray(fbase),C=None,failure=None,record_error=None,unrecorded={},item12=None)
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
'''),
('''def paired(result,parts,draws):''', '''def beside(result,parts,ids):
    """Supplement 02, after combined(). Adds two documents; the registered results are not touched."""
    result.projection=projection32.together({s:parts[s].projection for s in three.SEEDS},
        {s:parts[s].item12 for s in three.SEEDS},ids,result.internal['passers'])
    result.profile=profile32.together({s:parts[s].profile for s in three.SEEDS})

def paired(result,parts,draws):'''),
]

SINK = [
('''Supersedes mtr_sink30.py and mtr_sink29_r2.py (db8c0dec), both kept. New: the whole statistics table''',
 '''Supersedes mtr_sink31.py, mtr_sink30.py and mtr_sink29_r2.py (db8c0dec), all kept. New: the whole statistics table'''),
('''in every status. A failure there changes only statistics and statistics_note in the exit record.
''', '''in every status. A failure there changes only statistics and statistics_note in the exit record.
The same holds for the two members of supplement 02, MTR_F_PROJECTION_PRIVATE.json and MTR_F_PROFILE_PRIVATE.json,
which follow the statistics and take result.projection and result.profile as staged_r4.beside() left them.
'''),
('''Order: main table, supplement, C status, statistics, exit record.''',
 '''Order: main table, supplement, C status, statistics, projection, profile, exit record.'''),
('''             exit='MTR_F_EXIT.json')''',
 '''             projection='MTR_F_PROJECTION_PRIVATE.json', profile='MTR_F_PROFILE_PRIVATE.json',
             exit='MTR_F_EXIT.json')'''),
('''    # The statistics tables. Written in every status, also when no seed passed and after an interrupt:
    # the read behind them is not repeated.
    try:
        s_note = 'recorded' if sink._put('statistics', wire(fields31.record(result, paired))) else 'not bound'
    except BaseException as e:
        s_note = 'record raised ' + type(e).__name__
        if not isinstance(e, Exception):
            pending = pending or e
''', '''    # The statistics tables, then supplement 02. Written in every status, also when no seed passed and after an
    # interrupt: the read behind them is not repeated.
    notes = {}
    for key, build in (('statistics', lambda: fields31.record(result, paired)),
                       ('projection', lambda: result.projection), ('profile', lambda: result.profile)):
        try:
            notes[key] = 'recorded' if sink._put(key, wire(build())) else 'not bound'
        except BaseException as e:
            notes[key] = 'record raised ' + type(e).__name__
            if not isinstance(e, Exception):
                pending = pending or e
'''),
('''                  statistics=sink.pins.get('statistics'), statistics_note=s_note,
''', '''                  **{k: sink.pins.get(k) for k in notes}, **{k + '_note': v for k, v in notes.items()},
'''),
]


def build(old, new, changes):
    raw = (HERE / old).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == PIN[old], old
    text = raw.decode('utf-8')
    for a, b in changes:
        assert text.count(a) == 1, (old, a[:80], text.count(a))
        text = text.replace(a, b)
    with open(HERE / new, 'wb') as f:
        f.write(text.encode('utf-8'))
    print(new, hashlib.sha256(text.encode('utf-8')).hexdigest())


def difference(old, new, out):
    a, b = [p.read_text('utf-8').splitlines(keepends=True) for p in (old, HERE / new)]
    lines = list(difflib.unified_diff(a, b, old.name, new, n=1))
    with open(HERE / out, 'wb') as f:
        f.write(''.join(lines).encode('utf-8'))
    print(out, '+%d -%d' % (sum(l[0] == '+' and l[:3] != '+++' for l in lines),
                            sum(l[0] == '-' and l[:3] != '---' for l in lines)))


build('staged_r3.py', 'staged_r4.py', STAGED)
build('mtr_sink31.py', 'mtr_sink32.py', SINK)
difference(HERE / 'staged_r3.py', 'staged_r4.py', 'DIFF_staged_r4_from_r3.diff')
difference(HERE / 'mtr_sink31.py', 'mtr_sink32.py', 'DIFF_mtr_sink32_from_31.diff')
difference(HERE / 'orig/staged.py', 'staged_r4.py', 'DIFF_staged_r4_from_original.diff')
difference(HERE / 'orig/mtr_sink29_r2.py', 'mtr_sink32.py', 'DIFF_mtr_sink32_from_original.diff')
