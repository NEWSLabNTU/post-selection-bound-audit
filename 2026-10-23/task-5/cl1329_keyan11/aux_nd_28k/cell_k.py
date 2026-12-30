"""28K, single model. No file/device/transport, loader, fit or draw generation.

Use original independently checked axis, fixed draw order, registered seed order,
gate and batch. The caller owns the old guards incl. AB S action membership,
NDP index/legality, WF physical order, and the same_set scope for projected26.
Pass each seed as (seed, original gate bool, payload, counts), counts either
None or key -> number of legal R rows (ND: (number of R rows, len(outside))). No identity, trajectory or error vector
is an argument. Project the fields at the approved decoder, before reduction.
AB payload = iterable of keyed CSV arm rows. ND = projected id/fold/F0-29 rows.
WF = (b7 keys and L columns, arms, baseline vector from duals[0][:,0]).
"""
from types import SimpleNamespace
import hashlib
import numpy as np
import cells_j as J
import reuse_j as H

need = J.need
SEEDS = ('20261006','20261007','20261008')


def fold_of(key):
    return int(hashlib.sha256(('womd-fold-v1|' + key).encode('utf-8')).hexdigest(), 16) % 5


def scalar(v):
    need(not isinstance(v,(bool,np.bool_)) and np.isscalar(v),'number')
    x = float(v)
    need(np.isfinite(x),'finite')
    return x


def integer(v):
    if type(v) is str:
        return int(v)
    need(isinstance(v,(int,np.integer)) and not isinstance(v,(bool,np.bool_)),'integer')
    return int(v)


def abstain(f,name):
    if name not in f:
        return None
    need(type(f[name]) is bool,'abstain-type')
    return not f[name]


def wf_rows(payload):
    b7,arms,b = payload
    need(arms.shape==(len(b7),18),'wf-arm-shape')
    if b is not None:
        need(len(b)==len(b7),'wf-baseline-shape')
    for j,x in enumerate(b7):
        yield x[0], (integer(x[1]), arms[j], None if b is None else b[j])


def project(model,r,cg,flags):
    active = n6 = eligible = None
    b = total = None
    if model=='AutoBot':
        w1,w4 = (scalar(r[tag+'_F0_increment_mm']) for tag in ('S','N6'))
        b = scalar(r['C_eval_minus_S0_mm'])
        for value,tag in ((w1,'S'),(w4,'N6')):
            need(abs(value+b-scalar(r[tag+'_F0_total_mm']))<=1e-3,'ab-baseline')
        if cg:
            total = scalar(r['CG_F0_total_mm'])
            bit = integer(r['replaceable'])
            need(bit in (0,1),'ab-eligible')
            eligible = bool(bit)
        if flags:
            if 'S_F0_action_row' in r:
                active = integer(r['S_F0_action_row'])>=0
            n6 = w4!=0.
    elif model=='NDPNet':
        f = r['F0-29']
        b = scalar(f['C_eval'])
        w1,w4 = scalar(f['S'])-b,scalar(f['N6'])-b
        for k,v in (('W1',w1),('W4',w4),('W2',w1-w4)):
            need(abs(scalar(f[k])-v)<=1e-3,'nd-W')
        if cg:
            total = scalar(f['other_totals']['CG|F0'])
        if flags:
            active,n6 = abstain(f,'S_abstain'),abstain(f,'N6_abstain')
    else:
        l,row,base = r
        w1,w4 = scalar(row[2]),scalar(row[12])
        if cg:
            b = scalar(base)
            total = scalar(row[1])+b  # preserve old Cell G construction order
            eligible = l>=1
        if flags:
            active,n6 = w1!=0.,w4!=0.
    return b,w1,w4,total,eligible,active,n6


def assemble(axis,packets,*,cg,flags,by_count):
    axis.validate()
    need(J.same(axis.seeds,SEEDS),'seed-list')
    keys,m = axis.keys,axis.model
    need(all(type(k) is str and k for k in keys),'window-key')
    expected = set(keys)
    packets = tuple(packets)
    need(J.same(tuple(p[0] for p in packets),SEEDS),'packet-seeds')
    result = []
    for pos,(seed,passed,payload,counts) in enumerate(packets):
        need(type(passed) is bool and passed==axis.passed[pos],'pass')
        if m=='Wayformer':
            it = wf_rows(payload)
        else:
            name = 'scenario_id' if m=='AutoBot' else 'id'
            it = ((r[name],r) for r in payload)
        bykey = {}
        for k,r in it:
            need(type(k) is str and k in expected and k not in bykey,'bijection')
            if m!='Wayformer':
                need(integer(r['fold'])==fold_of(k),'fold')
            bykey[k] = project(m,r,cg,flags)
        need(set(bykey)==expected,'coverage')
        if m=='NDPNet' and pos==0:
            need(tuple(bykey)==keys,'primary-order')
        b,x,y,t,elig,act,n6 = zip(*(bykey[k] for k in keys))
        a = dict(W1=x,W4=y)
        extra = {}
        if cg:
            a['B'],a['G:CG|F0'] = b,t
        if by_count:
            need(counts is not None and set(counts)==expected,'count-keys')
            if m=='NDPNet':
                elig = tuple(integer(counts[k][1])>=1 for k in keys)
                n = np.array([scalar(counts[k][0]) for k in keys])
            else:
                n = np.array([scalar(counts[k]) for k in keys])
            need(((n>=0)&(n<2**63)&(np.floor(n)==n)).all(),'count-integral')
            a['nR'] = n
            need(np.array_equal(elig,n>0),'eligibility')
            a['repl'] = elig
        elif cg:
            need(m=='AutoBot','split-model')
            a['repl'] = elig
        if flags:
            for key,bits in (('sact',act),('nact',n6)):
                if all(v is None for v in bits):
                    continue
                need(all(v is not None for v in bits),'partial-'+key)
                a[key] = bits
                extra[key+'_kind'] = ('record_flag' if m=='NDPNet' else
                    'record_row' if m=='AutoBot' and key=='sact' else 'increment_nonzero')
        result.append((seed,SimpleNamespace(ids=keys,gate=passed,a=a,extra=extra)))
    return tuple(result)


def direct25(axis,packets):
    pairs = assemble(axis,packets,cg=False,flags=True,by_count=False)
    return J.from_g(axis,pairs,'N6')


def split26(axis,packets,group_keys,common4,other):
    need(axis.model=='AutoBot','split-model')
    pairs = assemble(axis,packets,cg=True,flags=False,by_count=False)
    return J.from_h_split(axis,pairs,group_keys,common4,other)


def layers(pairs):
    n = pairs[0][1].a['nR']
    own = n>0
    layer = np.zeros(n.shape,dtype=np.int64)
    if own.any():
        lo,hi = np.quantile(n[own],[1./3.,2./3.])
        layer = (n>lo).astype(np.int64)+(n>hi).astype(np.int64)
    return n,layer


def projected26(axis,packets):
    """Only where original AutoBot same_set, axis, qualification and counts bind."""
    need(axis.model=='AutoBot','split-model')
    pairs = assemble(axis,packets,cg=True,flags=False,by_count=True)
    n,lay = layers(pairs)
    return H.from_old_projection(axis,pairs,axis.keys,n,lay,(n>0)&(lay!=0))


def layer27(axis,packets):
    pairs = assemble(axis,packets,cg=True,flags=True,by_count=True)
    _,lay = layers(pairs)
    return J.from_h_layers(axis,pairs,axis.keys,lay)
