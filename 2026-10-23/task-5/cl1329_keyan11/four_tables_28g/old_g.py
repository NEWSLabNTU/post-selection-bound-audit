import hashlib
import json
import re
MODELS=('AutoBot','NDPNet','Wayformer')
Q=('E','B','H','nR','extra','sact')
M=('rm1','rm3','rm7','rm15','r1m','r1f')
H=('H','W4','W2','W1')
def required():
    for model in MODELS:
        for sup in ('all','own'):
            for name,quant in [('I4_Q',Q),('I4_RAND',M)]:
                for k in quant:yield name,model,sup,k
        for group in ('0','1','2'):
            for k in H:yield 'I4_TERCILE',model,group,k
    for sup in ('common','other'):
        for k in H:yield 'I4_ABSPLIT','AutoBot',sup,k

def key(s):
    if not s.startswith(('I4_Q ','I4_RAND ','I4_ABSPLIT ','I4_TERCILE ')):return None
    row=s.split()
    if len(row)<5 or row[1] not in MODELS:return None
    k=row[{'I4_Q':4,'I4_ABSPLIT':4,'I4_RAND':3,'I4_TERCILE':7}[row[0]]].split('=')[0]
    return tuple(row[:3])+(k,)

def commitment(rows):
    if set(rows)!=set(required()):raise ValueError('key-coverage')
    for k,s in rows.items():
        if key(s)!=k:raise ValueError('column')
    return hashlib.sha256((''.join(rows[k]+'\n' for k in sorted(rows))).encode('ascii')).hexdigest()

import math
import numpy as np
from table2 import need,rand_m
MATRIX_SEED, PREFIX_ROWS, EXTRA_ROWS = 20261115, 2000, 18000
CHUNK_ROWS = 500

def sha_bytes(x):
    return hashlib.sha256(x).hexdigest()
def build_matrix(n, seed=MATRIX_SEED):
    """womdr/draws.py build_matrix: one generator, 2,000 rows then 18,000 rows."""
    rng = np.random.Generator(np.random.PCG64(seed))
    first = rng.integers(0, n, size=(PREFIX_ROWS, n))
    rest = rng.integers(0, n, size=(EXTRA_ROWS, n))
    return np.ascontiguousarray(np.concatenate((first, rest), axis=0).astype('<i8', copy=False))


def matrix_digest(M):
    return sha_bytes(np.ascontiguousarray(M, dtype='<i8').tobytes())


def draw_means(M, X):
    """Per-draw means of each column of X over its finite entries, with multiplicity (womdr/draws.py Draws.sums)."""
    X = np.asarray(X, dtype=np.float64)
    if X.ndim == 1:
        X = X[:, None]
    R, n = M.shape
    fin = np.isfinite(X)
    V, F = np.where(fin, X, 0.0), fin.astype(np.float64)
    S, N = np.empty((R, X.shape[1])), np.empty((R, X.shape[1]))
    for r0 in range(0, R, CHUNK_ROWS):
        rows = M[r0:r0 + CHUNK_ROWS]
        off = (np.arange(len(rows), dtype=np.int64) * n)[:, None]
        C = np.bincount((rows + off).ravel(), minlength=len(rows) * n).reshape(len(rows), n).astype(np.float64)
        S[r0:r0 + len(rows)] = C @ V
        N[r0:r0 + len(rows)] = C @ F
    with np.errstate(divide='ignore', invalid='ignore'):
        return S / N


def strict_band(d):
    """A95: linear 2.5% and 97.5% quantiles; NA if any draw is undefined (womdr/draws.py strict_band)."""
    d = np.asarray(d, dtype=np.float64)
    if not np.isfinite(d).all():
        return None
    q = np.quantile(d, [0.025, 0.975])
    return [float(q[0]), float(q[1])]


def fmt(x):
    if x is None:
        return 'NA'
    if isinstance(x, (bool, np.bool_)):
        return 'yes' if x else 'no'
    if isinstance(x, (int, np.integer)):
        return str(int(x))
    x = float(x)
    return 'NA' if not math.isfinite(x) else repr(x)

def terciles(x, U):
    c1, c2 = np.quantile(x[U], [1.0 / 3.0, 2.0 / 3.0])
    lay = (x > c1).astype(np.int64) + (x > c2).astype(np.int64)
    return (float(c1), float(c2)), lay


def recompute(seedlist,ctx):
    use=[(s,rows) for s,rows in zip(seedlist,ctx) if s.passed]
    need(bool(use),'gate')
    out=[]
    for s,meta in use:
        vals=[]
        for r in s.rows:
            b,w1,w4,nextra,active=meta[r.key]
            g=r.native-np.asarray(r.errors,dtype=np.float64)
            if r.eligible:
                h=max(0.,float(g.max()))
                randoms=[rand_m(g,n)[0] for n in (1,3,7,15)]
                randoms.extend([float(g.mean()),float((g>0).mean())])
            else:
                h=0.
                randoms=[0.]*6
            vals.append([r.native,b,h,len(g),nextra,float(active),*randoms,w1,w1-w4,w4])
        out.append(vals)
    return dict(zip(Q+M+('W1','W2','W4'),np.mean(np.array(out,dtype=np.float64),axis=0).T))

def fields(ref,batches,context,matrix):
    """Legacy C730 B/E/H projections only. A different support from new table 2."""
    pts={}
    vals={}
    masks={}
    split=None
    columns=[]
    for m in MODELS:
        p=recompute(batches[m],context[m])
        own=np.asarray(ref.eligible[m],dtype=bool)
        cuts,lay=terciles(p['nR'],own)
        for group in ('all','own'):
            masks[m,group]=np.ones(len(own),bool) if group=='all' else own
        for k in range(3):masks[m,str(k)]=own & (lay==k)
        if m=='AutoBot':
            masks[m,'other']=own & (lay==0)
            masks[m,'common']=own & (lay!=0)
            split=masks[m,'common']
        vals[m]=(p,cuts)
    keys=tuple(required())
    for key_ in keys:
        tag,m,group,k=key_
        p,cuts=vals[m]
        mask=masks[m,group]
        need(mask.any(),'old-empty')
        y=np.where(mask,p[k],np.nan)
        pts[key_]=float(np.nanmean(y))
        columns.append(y)
    # Use the original full-panel matrix kernel, in groups of complete vector lanes.
    # Zero padding has no statistic and is never given a key.
    while len(columns)%32:columns.append(np.zeros_like(columns[0]))
    draws=draw_means(matrix,np.column_stack(columns))
    tb={label:draws[:,i] for i,label in enumerate(keys)}
    def band(x):
        b=strict_band(x)
        return 'NA' if b is None else '%s,%s'%(fmt(b[0]),fmt(b[1]))
    result={}
    for label in keys:
        tag,m,group,k=label
        mask=masks[m,group]
        p,cuts=vals[m]
        head=' '.join(label[:3])
        if tag=='I4_TERCILE':head+=' cuts=%s,%s'%(fmt(cuts[0]),fmt(cuts[1]))
        if tag!='I4_RAND':head+=' n=%d'%int(mask.sum())
        if tag=='I4_TERCILE':
            cnt=p['nR'][mask]
            head+=' nR_min=%s nR_max=%s'%(fmt(cnt.min()),fmt(cnt.max()))
        line=head+' %s=%s A95=%s'%(k,fmt(pts[label]),band(tb[label]))
        if tag=='I4_RAND':
            h=('I4_Q',m,group,'H')
            need(pts[h]>0,'old-H')
            with np.errstate(divide='ignore',invalid='ignore'):
                line+=' ratio_to_H=%s ratio_A95=%s'%(fmt(pts[label]/pts[h]),band(tb[label]/tb[h]))
        result[label]=line
    return result,split

def verify(rows,expected):
    need(commitment(rows)==expected,'old-print')
