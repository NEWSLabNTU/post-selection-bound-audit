"""MTR WOMD (241), CL1341. Supersedes staged_r10.py (3df69cc5, kept with the delivery of 2026-12-23) and the versions before it. New against r10: F_decision,
and one array of F_statistics, Sdonor_choice (owner, 2026-12-24 22:42). F_decision stands beside the others: unfinished() does not name it, no analysis and no joint step reads it, and where it cannot be
made or written the seed goes on and unrecorded says so. The same holds for F_gain and F_pick (mainline and owner, 2026-12-25).
Statistics, streams, order of reading, denominators and resampling are unchanged.
New: what a seed's process held only in memory is written by that process, through the same private sink, as more
records with their own digests:
  F_product     what the joint step needs (gate, W1..W4, their second computation, errors, item 12a results)
  F_statistics  the whole statistics table, passing or not, with the per-window gain of every registered arm
  F_acted       supplement 06: per arm and window whether the arm acted, as the registered fit decided it when it scored,
                and whether the window has an input to replace; private, not opened by the joint step
  F_decision    three quantities per window the fit used when it scored (decision42); private, not opened by the joint step
  F_gain        the gain of every replacement against C-eval; F_pick: which replacement each donor pseudo-target of item 12a picks (kept43);
                private, made after the records above and those below that begin with F have been tried, not opened by the joint step
  C_product     the C series the paired step needs
  F_projection  projection and sign at site S7 (projection39), summaries only: registration supplement MTR WOMD S7, Part A
  F_profile     item 12b, evaluation side (profile39), registered summaries only
  C_profile     reply 03: item 12b on arm C with the windows and tiers of F, and C minus F, summaries only
  F_endpoint    five endpoint aggregates (endpoint40), cells and replicate means only: the same page, Part B
A record is written under <arm>; if that fails, once more under the next free name (<arm>_2, <arm>_3, ...). The last
name written counts, see kept(). The faults are noted in unrecorded and change neither F nor C. A fault inside
projection39, profile39 or endpoint40 is that record's own state: it is stored as failed and says where.
unfinished(out) names the records that are not stored and the analyses whose last stored document is a failed one or not
the present one (out.stored keeps what was sealed). While it is not empty
the parent must not end the process: out.held keeps the fitted seed, the truth of each window and what the stream left
for each analysis, in memory only. The parent then calls finish() with a sink on a fresh private folder. That writes what
is missing under new names and computes a failed analysis again; if the parent also hands over the decoded inputs of F
and C opened once more, which hold no label, the collection is repeated too. Each window of a second pass must give bit
for bit what the first one gave (a digest per window stays in memory): the three losses and the retained raw IDs of every
input, and for F the past track. Another ledger is refused, also one that differs in a single input; and the draws must be
the registered ones. No label source is opened a second time. A second pass of F holds its rows beside the old ones
until it is complete: about 220 MB more at 5,858 windows.
A gain of zero does not say whether an arm acted; F_acted does, and it can be written later without another read.
What finish() cannot complete stays named, and the parent waits for a person. For F_product alone a loss would cost the
main table of every seed in the later joint process.
The F and C journals (version 2) hold no FDE per action, and no record holds an FDE of a
window. This does not make the records free of the truth: the registered ADE per action with the known forecasts gives
back the whole future of a window, and the replicate means of F_endpoint can give back single windows (see endpoint40).
F, C and every record beside them stay in the private folder and are treated like the labels.
projection39.ready() comes before the first label: absent or changed registered files stop the seed with nothing read.
The parent stores handed(out) of each seed. restore() rebuilds a seed from that and its sealed records in a later
joint process, with the state of C as it was. No gain of a placebo, no truth and no error vector is written; F_pick says which replacement won for
each window and draw.
failed() ends one arm only: begin_exclusive for another arm may follow it.

Offline candidate for fit29. No data source, transport, launcher or release rights.

A bound parent owns a single seed's process and inputs. The private sink implements
begin_exclusive(seed, arm), write(bytes), seal_and_verify(digest). The last call
must sync, verify bytes on private storage and bind its receipt before returning
the digest. failed(seed,arm,class_name) keeps partial bytes and records the fault.
No source reads to recover an output. No output of this module is public.
"""
from hashlib import sha256
from math import fsum
from types import SimpleNamespace as NS
import json
import numpy as np

from fit29 import main, three_r3 as three, native, joint, dual, fitted24, cl244_core
from fit29.native import need, finite
import fields31, projection39, profile39, endpoint40, decision42, kept43

def wire(x):
    return (json.dumps(x, allow_nan=False, sort_keys=True, separators=(',',':'))+'\n').encode()

def pin(v):
    need(isinstance(v,str) and len(v)==64 and all(c in '0123456789abcdef' for c in v))
    return v

def loss(x,y):
    return 1000*np.linalg.norm(finite(x,(30,2))-y,axis=1).mean()

def fixed(z,i,a,m,y,train_c):
    # Compute private losses, never a second selection or fit.
    swaps=[j for j,t in enumerate(m.physical) if t[0]==2]
    k=int(z.fit.s_choice[i])
    act=bool(z.fit.acted['S|F0'][i])
    need((act and 0<=k<len(swaps)) or (not act and k==-1))
    index=swaps[k] if act else 0
    c=finite(z.fit.calibration[i],(30,2))
    q=finite(z.fit.n6_fixed[i],(30,2))
    x=a.Y[0]
    n6=x-c-q if z.fit.acted['N6|F0'][i] else x-c
    return [loss(x-c,y),loss(n6,y),loss(a.Y[index]-c,y),loss(x,y),loss(x-train_c,y)],index

def mark(m,a,losses,past):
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
    """One header, then a JSON row descriptor followed by contiguous LE float64 arrays."""
    def __init__(self,private,seed,arm,source,order,index,formal=None):
        self.out=private.begin_exclusive(seed,arm)
        self.digest=sha256()
        self.n=self.actions=self.orders=0
        self.seen,self.past=[],formal is None                              # one digest per window, in memory only
        self.sealed=False
        self.put(wire(dict(version=2,seed=seed,arm=arm,source=pin(source),
                           order=pin(order),index=pin(index),formal=pin(formal) if formal else None,
                           menu='fit29.native.menu(slots,outs)',unit='mm',dtype='<f8',
                           columns=['ADE','weighted64','min6','gain_ADE','gain_weighted64','gain_min6'],
                           order_columns=['ADE','gain_ADE'],order_slots='1..m',
                           fixed_columns=['C_eval','N6','S','S0','C_train'])))
    def put(self,b):
        need(not self.sealed and self.out.write(b)==len(b))
        self.digest.update(b)
    def row(self,m,a,y,order,cv_mm,selected=None,locked=None):
        b=native.losses(a,y)
        l=np.column_stack((b.J,b.weighted,b.minimum))
        self.seen.append(mark(m,a,l,self.past))
        n=sum(s is not None for s in m.slots)-1
        o=1000*np.linalg.norm(finite(order,(n,30,2))-y,axis=2).mean(1)
        blocks=(np.column_stack((l,l[0]-l)),np.column_stack((o,b.J[0]-o)))
        self.put(wire(dict(sid=m.sid,ix=int(m.superset_index),slots=list(m.slots),outs=list(m.outs),
                           rows=len(l),order_rows=n,cv_mm=cv_mm,selected=selected,fixed=locked)))
        for v in blocks:
            need(np.isfinite(v).all())
            self.put(v.astype('<f8',copy=False).tobytes())
        self.n+=1
        self.actions+=len(l)
        self.orders+=n
        return np.array([b.J[0],b.weighted[0],b.minimum[0]],dtype=float)
    def close(self,expected):
        need(not self.sealed and (self.n,self.actions,self.orders)==tuple(expected))
        self.sealed=True
        token=self.digest.hexdigest()
        need(self.out.seal_and_verify(token)==token)
        return token

def record(private,seed,arm,head,arrays):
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

def names(arm):
    yield arm
    k=2
    while True:
        yield '%s_%d'%(arm,k)
        k+=1

def keep(out,private,arm,build):
    """Two tries, each under a name not used before in this process. True: it is sealed."""
    for _ in range(2):
        name=next(x for x in names(arm) if x not in out.receipts and x not in out.unrecorded)
        try:
            out.receipts[name]=record(private,out.seed,name,*build())
            return True
        except Exception as e:
            out.unrecorded[name]=type(e).__name__
            try:
                private.failed(out.seed,name,type(e).__name__)
            except Exception as fault:
                out.unrecorded[name]+=', then '+type(fault).__name__

def kept(receipts,arm):
    """The last name written: a record made by finish() replaces a failed one."""
    return max((x for x in receipts if x==arm or x[:len(arm)+1]==arm+'_' and x[len(arm)+1:].isdigit()),key=lambda x:(len(x),x),default=None)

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
                'baseline = C-eval; S_choice = index among the replacements in menu order, -1 = none; '
                'Sdonor_choice = index among the replacements of the donor window (cl259_core.first_donor), in the order of the menu of that window, -1 = none')
    return head,dict({k:t[k] for k in t},S_choice=z.fit.s_choice,Sdonor_choice=z.fit.donor_choice)

def acted_record(out,z):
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
    return (dict(source=out.receipts['C'],formal=out.receipts['F'],index=out.index),
            dict(locked=out.C.locked,transfer=out.C.transfer))

def supplement_record(out,doc,arm='F'):
    return dict(source=out.receipts[arm],formal=out.receipts['F'],index=out.index,document=doc),{}

THREE=('F_projection','F_profile','F_endpoint')
WHERE=dict(F_projection='projection',F_profile='profile',F_endpoint='endpoint',C_profile='profile_C')

LOOSE=('F_decision','F_gain','F_pick')                                          # never waited for, never asked for by themselves

def loose(out,private,z,menus):
    """F_gain and F_pick where they are not stored yet. menus: what kept43.watch() kept; it is let go when both are stored."""
    for arm,build in kept43.BUILD.items():
        if kept(out.receipts,arm) is None:keep(out,private,arm,lambda:build(out,z,menus))
    if all(kept(out.receipts,arm) for arm in kept43.BUILD):menus.clear()

def settled(doc):
    return doc is not None and (doc['status']=='complete' or doc['failure']['category']=='usability_gate')

def unfinished(out):
    """Records not stored and analyses stored as failed. The parent ends the process only when this is empty."""
    def is_open(arm):
        if arm not in WHERE:return kept(out.receipts,arm) is None
        doc=getattr(out,WHERE[arm])
        return doc is not out.stored.get(arm) or not settled(doc)
    return [arm for arm in ('F_product','F_statistics','F_acted')+THREE+(('C_product','C_profile') if 'C' in out.receipts else ()) if is_open(arm)]

def places(t):
    out=[]
    while t:
        out.append([t.tb_frame.f_code.co_filename.replace('\\','/').rsplit('/',1)[-1],t.tb_lineno,t.tb_frame.f_code.co_name])
        t=t.tb_next
    return out

class Rows:
    """What one pass of F leaves in memory for the three analyses. A fault ends only the collection it arises in."""
    def __init__(self,core):
        self.paths,self.bias,self.ends=projection39.Held(core),profile39.Held(profile39.window),profile39.Held(endpoint40.window)
    def add(self,m,a,y,speed):
        self.paths.add(m,a,y)
        self.bias.add(a,y,m.history,speed)
        self.ends.add(m,a,y)

def certificate_rows(rows):
    """Item 12b on arm C: its own trajectories, the windows, tiers and constant velocity of F."""
    return profile39.Held(lambda a,y,i:profile39.again(a,y,rows.bias.rows[i]))

def analyses(out,h,draws,arms):
    """Projection, item 12b and endpoint aggregates on complete rows. Whatever goes wrong in one is that document's own state."""
    n,passed=len(h.ids),h.z.gate['pass']
    def projection():
        if not passed:return projection39.not_run(out.seed,'usability_gate')
        # The donors item 12a drew; their digest is taken here, apart from the analysis that uses them.
        out.item12=projection39.C.donor_sequence_sha256(h.ids,h.z.placebo[1])
        return projection39.seed(h.core,out.seed,h.ids,h.rows.paths,h.z.placebo[1],out.item12)
    build=dict(
        F_projection=(projection,lambda why:projection39.not_run(out.seed,why,'call')),
        F_profile=(lambda:profile39.seed(out.seed,n,h.rows.bias,draws),lambda why:profile39.not_run(out.seed,why,'F')),
        F_endpoint=(lambda:endpoint40.seed(out.seed,h.ids,h.rows.ends,draws,h.z.fit if passed else None),
                    lambda why:endpoint40.not_run(out.seed,why,'call')),
        C_profile=(lambda:profile39.seed(out.seed,n,h.beside_F,draws,'C',h.rows.bias.rows),lambda why:profile39.not_run(out.seed,why)))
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
        doc=getattr(out,WHERE[arm])
        if keep(out,private,arm,lambda:supplement_record(out,doc,arm[0])):out.stored[arm]=doc

def repeat(h,stream,first,row,past):
    """Decoded inputs once more, in the registered order, with the truth that stayed in memory. first: per window the mark()
    of the first pass. The same, or this is not the ledger that was read."""
    n=0
    for i,(m,raw) in enumerate(stream):
        need((m.sid,m.superset_index)==(h.ids[i],h.origin[i]))
        a=native.decode('MTR',m.slots,m.outs,m.physical,raw)
        b=native.losses(a,h.truth[i])
        need(first[i] is not None and mark(m,a,np.column_stack((b.J,b.weighted,b.minimum)),past)==first[i])
        row(i,m,a,h.truth[i])
        n+=1
    need(n==len(h.ids))

def finish(out,private,draws,again=None,certificate=None):
    """By the parent, in the seed's own process, while unfinished(out) is not empty. private: a sink on a fresh private
    folder. again, certificate: (m, raw) of F and of C, opened once more by the parent; they hold no label. An exception
    from either leaves everything as it was. What is complete and stored is not touched. Returns unfinished(out)."""
    h,open_=out.held,unfinished(out)
    need(h is not None)
    main.independent.compare_indices(draws,len(h.ids))
    todo=[arm for arm in open_ if arm in WHERE and not settled(getattr(out,WHERE[arm]))]
    rows,c=h.rows,h.beside_F
    if again is not None and todo:
        rows=Rows(h.core)
        repeat(h,again,h.seen['F'],lambda i,m,a,y:rows.add(m,a,y,h.speeds[i]),True)
    if certificate is not None and 'C_profile' in todo:
        c=certificate_rows(rows)
        repeat(h,certificate,h.seen['C'],lambda i,m,a,y:c.add(a,y,i),False)
    h.rows,h.beside_F=rows,c
    for arm,build in (('F_product',lambda:product_record(out,draws)),('F_statistics',lambda:statistics_record(out,h.z)),
                      ('F_acted',lambda:acted_record(out,h.z)),
                      ('C_product',lambda:certificate_record(out))):
        if arm in open_:keep(out,private,arm,build)
    if kept(out.receipts,'F_decision') is None:                                  # never asked for by itself
        keep(out,private,'F_decision',lambda:decision42.record(out,h.z,h.scored))
    analyses(out,h,draws,todo)
    store(out,private,[arm for arm in open_ if arm in WHERE])
    loose(out,private,h.z,h.menus)
    if not unfinished(out):out.held=None
    return unfinished(out)

def unpack(blob,token,seed,arm):
    need(sha256(blob).hexdigest()==pin(token))
    line,_,rest=blob.partition(b'\n')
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
                record_error=out.record_error,unrecorded=dict(out.unrecorded),item12=out.item12)

def restore(state,read,index):
    """For a later joint process. read(arm) returns the bytes of one sealed record; nothing else is opened."""
    seed,receipts,failure=state['seed'],state['receipts'],state['failure']
    arm=kept(receipts,'F_product')
    need(arm and state['index']==index and not (failure and kept(receipts,'C_product')))
    h,v=unpack(read(arm),receipts[arm],seed,arm)
    need(h['index']==pin(index) and h['source']==receipts['F'])
    out=NS(seed=seed,index=index,receipts=dict(receipts),errors=v['errors'],gate=None,product=NS(gate=h['gate']),
           native27=None,executed=None,C=None,failure=failure,unrecorded=dict(state['unrecorded']),item_12a=None,
           item12=state['item12'],projection=None,profile=None,profile_C=None,endpoint=None)
    if h['gate']['pass']:
        n=len(v['errors'])
        # Zero cells stand where the per-window placebo values were. combined() puts the stored results back.
        blank={k:np.zeros(n) for k in RATIO+[('swap','true'),('native','true')]}
        out.product=NS(gate=h['gate'],W1=v['W1'],W2=v['W2'],W3=v['W3'],W4=v['W4'],
                       duals=(v['main'],v['second'],h['eps']),placebo=(blank,))
        out.native27=fields31.back(h['native27']);out.executed=fields31.back(h['executed'])
        out.item_12a={tuple(k.split('|')):fields31.back(c) for k,c in h['item_12a'].items()}
    for part in ('F_statistics','F_projection','F_profile','F_endpoint','C_profile'):
        # Beside the registered tables: one that cannot be opened is named and left out, the others go on.
        arm=kept(receipts,part)
        if arm:
            try:
                g,_=unpack(read(arm),receipts[arm],seed,arm)
                need(g['source']==receipts[part[0]] and g['index']==index)
                if part=='F_statistics':out.gate=fields31.back(g['table'])
                elif part=='C_profile':
                    need(g['formal']==receipts['F'])
                    out.profile_C=g['document']
                else:setattr(out,part[2:],g['document'])
            except Exception as e:
                out.unrecorded[arm]='not restored, '+type(e).__name__
    arm=kept(receipts,'C_product')
    if arm:
        # C stands beside F: a record of it that cannot be opened must not hold back the F tables.
        try:
            c,w=unpack(read(arm),receipts[arm],seed,arm)
            need(c['source']==receipts['C'] and c['formal']==receipts['F'])
            out.C=NS(locked=w['locked'],transfer=w['transfer'])
        except Exception as e:
            out.failure='C_product not restored, '+type(e).__name__
    elif 'C' in receipts:
        # C was read and its journal is sealed; only the series for the joint step are not there.
        out.failure='C_product '+state['unrecorded'].get('C_product_2','absent')
    return out

def stored_ratios(report,parts):
    for key,cell in report['ratio'].items():
        for s in cell['per']:
            if getattr(parts[s],'item_12a',None):
                cell['per'][s]=parts[s].item_12a[key]
        z=[c.get('point') for c in cell['per'].values()]
        cell['mean_of_ratios']=fsum(z)/len(z) if len(z)>=2 and None not in z else None

def seed_stage(seed,ids,origin,view,draws,cert,order_c,private,binding):
    """One process, one pass. Inputs follow feed29. No joint computation in this process.
    order_c is a once-only iterable of (sid, occupied neighbour IDs in slot order, O_CERT xy).
    binding is supplied by the authenticated parent, including ordered menu and index bundle.
    """
    ids=tuple(ids)
    n=len(ids)
    need(seed==view.seed==binding.seed and seed in three.SEEDS and view.model=='MTR')
    need(len(set(ids))==len(origin)==n==binding.counts[0])
    need(len(view.cuts)==2 and len(view.table)==2)
    need(view.table[0].shape==(9,) and view.table[1].shape==(10,30,2))
    core=projection39.ready()
    rows=Rows(core)
    jf=Journal(private,seed,'F',binding.F,binding.O,binding.index)
    fbase=[];speeds=[];cv_errors=[];receipts={}
    truth=[]
    def formal():
        for m,raw,y,cv,o in view.stream:
            i=jf.n
            need(i<n and (m.sid,m.superset_index)==(ids[i],origin[i]))
            a=native.decode('MTR',m.slots,m.outs,m.physical,raw)
            y=finite(y,(30,2))
            v=loss(cv,y) if cv is not None else None
            fbase.append(jf.row(m,a,y,o,v))
            cv_errors.append(v)
            k=sum(s is not None for s in m.slots)-1
            speeds.append(main.features.history_columns(m.history,k+len(m.outs),len(m.outs))[0][4])
            truth.append(np.array(y))
            rows.add(m,a,y,speeds[-1])
            yield m,raw,y,cv,o
        receipts['F']=jf.close(binding.counts)
    # The full F iterator must finish before fit_seed in the original reader.
    try:
        with decision42.watch() as scored,kept43.watch() as menus:
            z,err=three.one(main,'MTR',seed,ids,origin,view.cuts,view.table,draws,
                            formal(),view.independent,view.tolerance)
    except Exception as e:
        private.failed(seed,'F' if 'F' not in receipts else 'fit',type(e).__name__)
        raise
    need('F' in receipts and np.array_equal(np.asarray(fbase)[:,0],err))
    passed=z.gate['pass']
    out=NS(seed=seed,index=binding.index,receipts=receipts,errors=err,
           gate=z.stats if passed else z.archive,product=three.compact(z,n,view.tolerance[0]),
           native27=z.native27 if passed else None,executed=z.executed29 if passed else None,
           F_native=np.asarray(fbase),C=None,failure=None,record_error=None,unrecorded={},item12=None,
           projection=None,profile=None,profile_C=None,endpoint=None,held=None,stored={},failure_at=None)
    held=NS(scored=scored,menus=menus,core=core,ids=ids,origin=tuple(origin),z=z,truth=truth,speeds=speeds,rows=rows,beside_F=None,seen=dict(F=jf.seen))
    keep(out,private,'F_product',lambda:product_record(out,draws))
    keep(out,private,'F_statistics',lambda:statistics_record(out,z))
    keep(out,private,'F_acted',lambda:acted_record(out,z))
    keep(out,private,'F_decision',lambda:decision42.record(out,z,scored))
    analyses(out,held,draws,THREE)
    store(out,private,THREE)
    loose(out,private,z,menus)
    if unfinished(out):out.held=held
    else:rows.paths=rows.ends=None
    if not passed or cert is None:
        return out
    held.beside_F=beside_F=certificate_rows(rows)
    try:
        need(cert.seed==seed and tuple(cert.ordered)==ids)
        jc=Journal(private,seed,'C',binding.C,binding.O_CERT,binding.index,receipts['F'])
        held.seen['C']=jc.seen
        train=main.analysis_core.CorrectionTable(*view.table)(finite(speeds,(n,)))
        order_iter=iter(order_c)
        fixed_losses=[];cbase=[];transfer=[]
        for i,(m,raw) in enumerate(cert.stream):
            need(i<n and (m.sid,m.superset_index)==(ids[i],origin[i]))
            key,slots,outs,y=z.fixed_menu[i]
            need((key,slots,outs)==(m.sid,tuple(m.slots),tuple(m.outs)))
            sid,neighbors,O=next(order_iter)
            need(sid==key and tuple(neighbors)==tuple(s for s in slots[1:] if s is not None))
            a=native.decode('MTR',m.slots,m.outs,m.physical,raw)
            values,chosen=fixed(z,i,a,m,y,train[i])
            fixed_losses.append(values)
            # Same operation order as cl298.score_ext, private until all dispositions.
            transfer.append(float(cl244_core.corr_gain(a.Y[0]-y,train[i])))
            cbase.append(jc.row(m,a,y,O,cv_errors[i],chosen,values))
            beside_F.add(a,y,i)
        sentinel=object()
        need(next(order_iter,sentinel) is sentinel)
        locked=finite(fixed_losses,(n,5))
        w3=finite(transfer,(n,))
        base=finite(cbase,(n,3))
        receipts['C']=jc.close(binding.counts)
        out.C=NS(locked=locked,transfer=w3,native=base)
    except Exception as e:
        out.failure=type(e).__name__
        # for a person who has to say whether it is worth repeating: places, and the fixed word of a refusal
        out.failure_at=dict(kind=out.failure,word=str(e) if out.failure=='Refused' else 'none',
                            where=places(e.__traceback__)[-6:])
        try:
            private.failed(seed,'C',out.failure)
        except Exception as fault:
            out.record_error=type(fault).__name__
    if out.C is not None:
        keep(out,private,'C_product',lambda:certificate_record(out))
        analyses(out,held,draws,['C_profile'])
        store(out,private,['C_profile'])
        if unfinished(out):out.held=held
    return out

def combined(parts,ids,draws,index):
    """Private aggregate phase. No labels, forecasts or training tables as inputs."""
    need(set(parts)==set(three.SEEDS))
    ids=tuple(ids)
    main.independent.compare_indices(draws,len(ids))
    products={};errors={};native27={};executed={};gates={};fail={}
    for s in three.SEEDS:
        x=parts[s]
        need(x.seed==s and x.index==pin(index) and pin(x.receipts['F']))
        products[s]=x.product
        errors[s]=x.errors
        gates[s]=x.gate
        if x.product.gate['pass']:
            native27[s]=x.native27;executed[s]=x.executed
        if x.failure:fail[s]=x.failure
    ok=tuple(s for s in three.SEEDS if products[s].gate['pass'])
    means=[fsum(errors[s])/len(ids) for s in ok]
    d=fsum(means)/len(ok)*.01 if len(ok)>=2 else None
    ref=20261007 if 20261007 in ok or not ok else min(ok)
    threshold=(ok,d,ref,fsum(errors[ref])/len(ids)*.01)
    report=joint.summarize(products,{s:ids for s in three.SEEDS},errors,draws)
    need(report['passers']==ok and report['Delta']==d and report['m']==(threshold[3] if ok else None))
    if any(getattr(parts[s],'item_12a',None) for s in ok):
        stored_ratios(report,parts)
    report['decomposition']=dual.summarize(products,report,draws,joint.band)
    report['native27']=native27
    side=fault=None            # a fault of the supplement leaves the main table alone; paper29 then leaves its cells blank and check_extra42 names them
    try:
        side=fitted24.after_joint(products,report,ids)
        side=three.attach_executed(dict(report,gain24=side),products,executed)
    except Exception as e:     # what the first of the two gave stays; joint41 says class and places
        fault=e
        if side is not None:side=dict(side,executed_mm=None,executed_status='absent:'+type(e).__name__)
    report['gain24']=side
    return NS(internal=report,threshold=threshold,gates=gates,frozen_C={},certificate_failed=fail,supplement_fault=fault)

def beside(result,parts,ids):
    """Projection, item 12b and endpoint aggregates, after combined(). Adds three documents; the registered results are not touched. Never
    raises an Exception. A record that is not there is named with its reason."""
    passers=result.internal['passers']
    def certificate(s):
        x=parts[s]
        why=('usability_gate' if s not in passers else 'C_failed_'+x.failure if x.failure and 'C' not in x.receipts else
             'C_not_run' if 'C' not in x.receipts else 'record_absent')
        return x.profile_C or profile39.not_run(s,why)
    def projection():
        return projection39.together({s:parts[s].projection for s in three.SEEDS},
            {s:parts[s].item12 for s in three.SEEDS},ids,passers)
    def profile():
        return profile39.together({s:parts[s].profile for s in three.SEEDS},{s:certificate(s) for s in three.SEEDS},passers)
    def endpoint():
        return endpoint40.together({s:parts[s].endpoint for s in three.SEEDS},ids,passers)
    for name,build in (('projection',projection),('profile',profile),('endpoint',endpoint)):
        try:
            doc=build()
            doc['records']={str(s):{k:v for k,v in parts[s].unrecorded.items() if name in k} for s in three.SEEDS}
        except Exception as e:
            doc=dict(status='failed',failure=dict(stage='beside',category='unexpected_'+type(e).__name__))
        setattr(result,name,doc)

def paired(result,parts,draws):
    """After F locks. Preserve all F passers, never form a smaller paired subset.
    Four endpoints only. Per-seed and joint bands use the unchanged shared scene draws.
    """
    ok,d,_,_=result.threshold
    need(not result.frozen_C and tuple(result.internal['passers'])==ok)
    if ok:main.independent.compare_indices(draws,len(parts[ok[0]].errors))
    series={};tables={}
    for s in ok:
        p=parts[s]
        if p.C is None:continue
        try:
            pin(p.receipts['C'])
            b,n,t,_,_=p.C.locked.T
            c={'W4':b-n,'W2':n-t,'W1':b-t,'W3':p.C.transfer}
            f={k:getattr(p.product,k) for k in c}
            need(np.allclose(c['W1'],c['W4']+c['W2'],rtol=0,atol=p.product.duals[2]))
            tables[s]=compare(f,c,draws,None)
            result.frozen_C[s]=np.column_stack((c['W4'],c['W2']))
            series[s]=f,c
        except Exception as e:
            result.certificate_failed[s]=type(e).__name__
    if len(ok)>=2 and set(series)==set(ok):
        try:
            fc=[{k:np.mean([series[s][i][k] for s in ok],axis=0)
                 for k in ('W4','W2','W1','W3')} for i in range(2)]
            tables['joint']=compare(*fc,draws,d)
        except Exception as e:
            tables['joint_failure']=type(e).__name__
    return tables

def compare(f,c,draws,d):
    out={}
    for k in ('W4','W2','W1','W3'):
        a,b,diff=[joint.band(x,draws) for x in (f[k],c[k],c[k]-f[k])]
        grades=None if d is None else (joint.state(*a,d),joint.state(*b,d))
        out[k]=dict(F=a,C=b,C_minus_F=diff,grades=grades)
    return out
