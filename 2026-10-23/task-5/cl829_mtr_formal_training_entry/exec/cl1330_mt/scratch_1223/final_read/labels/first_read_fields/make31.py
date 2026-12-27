"""Builds mtr_sink31.py and staged_r3.py from the two unchanged originals by exact replacements, and
writes the differences. Each old text must occur exactly once. Supersedes make30.py. Usage: make31.py (no arguments)."""
import difflib
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
PIN = {'mtr_sink29_r2.py': 'db8c0dec10316fbf8bfc60a21bac12ca4de002a743bc5482c889efc04212b6be',
       'staged.py': '167e690a02cf0d6f8ae328435650be0b002180b56b07d80e92cd189c751e59a2'}

SINK = [
('''"""Research 11, CL1329 r3. CANDIDATE, not installed, not registered, issues nothing.
Supersedes mtr_sink29.py (kept).''',
'''"""MTR WOMD (241), CL1334. CANDIDATE, not installed, not registered, issues nothing.
Supersedes mtr_sink30.py and mtr_sink29_r2.py (db8c0dec), both kept. New: the whole statistics table of each seed is written to the
private folder as MTR_F_STATISTICS_PRIVATE.json, after the tables and the C status and before the exit record,
in every status. A failure there changes only statistics and statistics_note in the exit record.
mtr_sink29_r2.py had superseded mtr_sink29.py (kept).'''),
('''Order: main table, supplement, C status, exit record.''',
 '''Order: main table, supplement, C status, statistics, exit record.'''),
('''import hashlib
import json
''', '''import hashlib
import json

import fields31
'''),
('''             certificate='MTR_C_STATUS.json', exit='MTR_F_EXIT.json')''',
 '''             certificate='MTR_C_STATUS.json', statistics='MTR_F_STATISTICS_PRIVATE.json',
             exit='MTR_F_EXIT.json')'''),
('''def finish(result, columns, paper29, parent29, origin, store, clock, offered=()):''',
 '''def finish(result, columns, paper29, parent29, origin, store, clock, offered=(), paired=None):'''),
('''    try:
        passers = [int(s) for s in result.internal['passers']]''',
'''    # The statistics tables. Written in every status, also when no seed passed and after an interrupt:
    # the read behind them is not repeated.
    try:
        s_note = 'recorded' if sink._put('statistics', wire(fields31.record(result, paired))) else 'not bound'
    except BaseException as e:
        s_note = 'record raised ' + type(e).__name__
        if not isinstance(e, Exception):
            pending = pending or e
    try:
        passers = [int(s) for s in result.internal['passers']]'''),
('''                  certificate=sink.pins.get('certificate'), certificate_note=c_note,
''', '''                  certificate=sink.pins.get('certificate'), certificate_note=c_note,
                  statistics=sink.pins.get('statistics'), statistics_note=s_note,
'''),
]

STAGED = [
('''"""Offline candidate for fit29. No data source, transport, launcher or release rights.
''', '''"""MTR WOMD (241), CL1334. Supersedes staged_r2.py and staged.py (167e690a), both kept. Statistics, streams, order of reading,
denominators and resampling are unchanged. New: what a seed's process held only in memory is written by that
process, through the same private sink, as three more records with their own digests:
  F_product     what the joint step needs (gate, W1..W4, their second computation, errors, item 12a results)
  F_statistics  the whole statistics table, passing or not, with the per-window gain of every registered arm
  C_product     the C series the paired step needs
A failed record is noted in unrecorded and changes neither F nor C. For F_statistics and C_product that costs the
statistics or the C comparison of this seed. F_product is different: without it the later joint process has no main
table for any seed, so it is written a second time under the name F_product_2 if the first write fails. If both
fail, it exists only in this process: the parent must not end the process, mends the storage and calls keep() again.
The parent stores handed(out) of each seed. restore() rebuilds a seed from that and its sealed records in a later
joint process, with the state of C as it was. No per-window placebo value, truth or error vector is written.
failed() ends one arm only: begin_exclusive for another arm may follow it.

Offline candidate for fit29. No data source, transport, launcher or release rights.
'''),
('''from fit29.native import need, finite
''', '''from fit29.native import need, finite
import fields31
'''),
('''def seed_stage(seed,ids,origin,view,draws,cert,order_c,private,binding):''',
'''def record(private,seed,arm,head,arrays):
    """One JSON line, then the named arrays in that order, little-endian float64."""
    arrays={k:np.asarray(v,dtype=np.float64) for k,v in arrays.items()}
    out=private.begin_exclusive(seed,arm)
    digest=sha256()
    def put(b):
        need(out.write(b)==len(b))
        digest.update(b)
    put(wire(dict(head,version=1,seed=seed,arm=arm,arrays=[[k,list(v.shape)] for k,v in arrays.items()])))
    for v in arrays.values():
        put(v.astype('<f8',copy=False).tobytes())
    token=digest.hexdigest()
    need(out.seal_and_verify(token)==token)
    return token

def keep(out,private,arm,build):
    try:
        out.receipts[arm]=record(private,out.seed,arm,*build())
    except Exception as e:
        out.unrecorded[arm]=type(e).__name__
        try:
            private.failed(out.seed,arm,type(e).__name__)
        except Exception as fault:
            out.unrecorded[arm]+=', then '+type(fault).__name__

RATIO=[(m,p) for m in ('swap','native') for p in ('donor','sign','rot')]
def product_record(out,draws):
    g=out.product
    head=dict(source=out.receipts['F'],index=out.index,gate=fields31.gate(g.gate))
    if not g.gate['pass']:
        return head,dict(errors=out.errors)
    # Item 12a by the joint module's own function on the same draws. Only its result is written.
    f=g.placebo[0]
    head.update(eps=float(g.duals[2]),native27=fields31.plain(out.native27),executed=fields31.plain(out.executed),
                item_12a={'|'.join(k):fields31.ratio(joint.placebo(f[k],f[k[0],'true'],draws)) for k in RATIO})
    return head,dict(errors=out.errors,W1=g.W1,W2=g.W2,W3=g.W3,W4=g.W4,main=g.duals[0],second=g.duals[1])

def statistics_record(out,z):
    head=dict(source=out.receipts['F'],index=out.index,gate=fields31.gate(out.product.gate),
              table=fields31.table(out.gate))
    if not out.product.gate['pass']:
        return head,{}
    t=z.fit.totals
    head.update(choices=fields31.plain(z.fit.per_fold),unit='mm',arms='total gain against the uncorrected S0, '
                'baseline = C-eval; S_choice = index among the replacements in menu order, -1 = none')
    return head,dict({k:t[k] for k in t},S_choice=z.fit.s_choice)

def unpack(blob,token,seed,arm):
    need(sha256(blob).hexdigest()==pin(token))
    line,_,rest=blob.partition(b'\\n')
    h=json.loads(line)
    need((h['version'],h['seed'],h['arm'])==(1,seed,arm))
    v={}
    for k,shape in h['arrays']:
        size=8*int(np.prod(shape))
        need(len(rest)>=size)
        v[k]=np.frombuffer(rest[:size],dtype='<f8').reshape(shape)
        rest=rest[size:]
    need(not rest)
    return h,v

def handed(out):
    """What the parent stores for the joint process: digests and states of one seed, no value of any result."""
    return dict(seed=out.seed,index=out.index,receipts=dict(out.receipts),failure=out.failure,
                record_error=out.record_error,unrecorded=dict(out.unrecorded))

def restore(state,read,index):
    """For a later joint process. read(arm) returns the bytes of one sealed record; nothing else is opened."""
    seed,receipts,failure=state['seed'],state['receipts'],state['failure']
    arm='F_product' if 'F_product' in receipts else 'F_product_2'
    need(arm in receipts and state['index']==index and not (failure and 'C_product' in receipts))
    h,v=unpack(read(arm),receipts[arm],seed,arm)
    need(h['index']==pin(index) and h['source']==receipts['F'])
    out=NS(seed=seed,index=index,receipts=dict(receipts),errors=v['errors'],gate=None,product=NS(gate=h['gate']),
           native27=None,executed=None,C=None,failure=failure,unrecorded=dict(state['unrecorded']),item_12a=None)
    if h['gate']['pass']:
        n=len(v['errors'])
        # Zero cells stand where the per-window placebo values were. combined() puts the stored results back.
        blank={k:np.zeros(n) for k in RATIO+[('swap','true'),('native','true')]}
        out.product=NS(gate=h['gate'],W1=v['W1'],W2=v['W2'],W3=v['W3'],W4=v['W4'],
                       duals=(v['main'],v['second'],h['eps']),placebo=(blank,))
        out.native27=fields31.back(h['native27']);out.executed=fields31.back(h['executed'])
        out.item_12a={tuple(k.split('|')):fields31.back(c) for k,c in h['item_12a'].items()}
    if 'F_statistics' in receipts:
        g,_=unpack(read('F_statistics'),receipts['F_statistics'],seed,'F_statistics')
        need(g['source']==receipts['F'] and g['index']==index)
        out.gate=fields31.back(g['table'])
    if 'C_product' in receipts:
        c,w=unpack(read('C_product'),receipts['C_product'],seed,'C_product')
        need(c['source']==receipts['C'] and c['formal']==receipts['F'])
        out.C=NS(locked=w['locked'],transfer=w['transfer'])
    elif 'C' in receipts:
        # C was read and its journal is sealed; only the series for the joint step are not there.
        out.failure='C_product '+state['unrecorded'].get('C_product','absent')
    return out

def stored_ratios(report,parts):
    for key,cell in report['ratio'].items():
        for s in cell['per']:
            if getattr(parts[s],'item_12a',None):
                cell['per'][s]=parts[s].item_12a[key]
        z=[c.get('point') for c in cell['per'].values()]
        cell['mean_of_ratios']=fsum(z)/len(z) if len(z)>=2 and None not in z else None

def seed_stage(seed,ids,origin,view,draws,cert,order_c,private,binding):'''),
('''           F_native=np.asarray(fbase),C=None,failure=None,record_error=None)
''', '''           F_native=np.asarray(fbase),C=None,failure=None,record_error=None,unrecorded={})
    keep(out,private,'F_product',lambda:product_record(out,draws))
    if 'F_product' not in receipts:keep(out,private,'F_product_2',lambda:product_record(out,draws))
    keep(out,private,'F_statistics',lambda:statistics_record(out,z))
'''),
('''            private.failed(seed,'C',out.failure)
        except Exception as fault:
            out.record_error=type(fault).__name__
    return out
''', '''            private.failed(seed,'C',out.failure)
        except Exception as fault:
            out.record_error=type(fault).__name__
    if out.C is not None:
        keep(out,private,'C_product',lambda:(dict(source=receipts['C'],formal=receipts['F'],index=out.index),
             dict(locked=out.C.locked,transfer=out.C.transfer)))
    return out
'''),
('''    need(report['passers']==ok and report['Delta']==d and report['m']==(threshold[3] if ok else None))
''', '''    need(report['passers']==ok and report['Delta']==d and report['m']==(threshold[3] if ok else None))
    if any(getattr(parts[s],'item_12a',None) for s in ok):
        stored_ratios(report,parts)
'''),
]


def build(name, new, changes):
    raw = (HERE / 'orig' / name).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == PIN[name], name
    old = raw.decode('utf-8')
    crlf = '\r\n' in old
    text = old.replace('\r\n', '\n')
    before = text
    for a, b in changes:
        assert text.count(a) == 1, (name, text.count(a), a[:70])
        text = text.replace(a, b)
    (HERE / new).write_bytes(text.encode('utf-8'))
    diff = ''.join(difflib.unified_diff(before.splitlines(True), text.splitlines(True), name, new))
    (HERE / ('DIFF_' + new.replace('.py', '.diff'))).write_bytes(diff.encode('utf-8'))
    gone = [l for l in diff.splitlines() if l.startswith('-') and not l.startswith('---')]
    print(new, hashlib.sha256(text.encode('utf-8')).hexdigest(), 'crlf in original', crlf,
          'lines added', sum(l.startswith('+') and not l.startswith('+++') for l in diff.splitlines()),
          'lines replaced', len(gone))
    for l in gone:
        print('   ', l)


build('mtr_sink29_r2.py', 'mtr_sink31.py', SINK)
build('staged.py', 'staged_r3.py', STAGED)
print('fields31.py', hashlib.sha256((HERE / 'fields31.py').read_bytes()).hexdigest())
