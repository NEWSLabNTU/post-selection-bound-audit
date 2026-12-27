import numpy as np, math, json, csv, io, re
from hashlib import sha256
from types import SimpleNamespace
def unit_J():
    env=globals().copy()
    exec("def need(x):\n    if not x:raise ValueError('unbound reporting populations')\ndef band(x,M):\n    need(x.shape==(M.shape[1],) and np.isfinite(x).all())\n    dist=np.concatenate([x[g].mean(1) for g in np.array_split(M,200)])\n    return float(x.mean()),*map(float,np.quantile(dist,[.025,.975]))\n",env)
    return SimpleNamespace(**{x:y for x,y in env.items() if not x.startswith("__")})
J=unit_J()
def unit_P():
    env=globals().copy()
    exec('class Stop(Exception):\n    """Constant code only. No sensitive value in any candidate diagnostics."""\ndef need(ok,code):\n    if not ok:\n        raise Stop(code)\ndef digest(b):\n    return sha256(b).hexdigest()\ndef pin(h):\n    return type(h) is str and re.fullmatch(\'[a-f0-9]{64}\',h) is not None\ndef array(x,n,kind=\'f\'):\n    a=np.asarray(x)\n    need(a.dtype.kind in kind and a.shape==(n,) and np.isfinite(a).all(),\'vector\')\n    return a\ndef bit(x,n):\n    a=array(x,n,\'bifu\')\n    need(np.isin(a,(0,1)).all(),\'bit\')\n    return a.astype(bool)\ndef matrix_proof(M,n):\n    need(M.shape==(20000,n) and M.dtype.kind in \'iu\',\'matrix-shape\')\n    # Independent chunking. Never create another analysis stream or a full int64 matrix.\n    g=np.random.Generator(np.random.PCG64(20261115))\n    for j in range(0,len(M),250):\n        need(np.array_equal(M[j:j+250],g.integers(0,n,(250,n))),\'matrix-order\')\n    h=sha256()\n    for j in range(0,2000,100):\n        h.update(np.ascontiguousarray(M[j:j+100],dtype=\'<i8\').tobytes())\n    return h.hexdigest()\ndef unique(pairs):\n    d=dict(pairs)\n    need(len(d)==len(pairs),\'repeated-field\')\n    return d\ndef latest(receipts,arm):\n    candidates=[x for x in receipts if x==arm or re.fullmatch(arm+r\'_(?:[2-9]|[1-9][0-9]+)\',x)]\n    need(candidates and not any(x.startswith(arm+\'_\') and x not in candidates for x in receipts),\'receipt\')\n    return max(candidates,key=lambda k:(len(k),k))\ndef decode(blob,name,pin_sha,seed,subset,n):\n    """One whole immutable buffer per member. Parse offsets, retain only approved vectors."""\n    need(type(blob) is bytes and digest(blob)==pin_sha,\'member-sha\')\n    edge=blob.find(b\'\\n\')\n    need(edge>0,\'header\')\n    h=json.loads(blob[:edge],object_pairs_hook=unique)\n    need(h[\'seed\']==seed and h[\'version\']==1 and h[\'arm\']==name,\'member\')\n    pos=edge+1\n    seen=set()\n    a={}\n    for col,shape in h[\'arrays\']:\n        need(col not in seen and type(shape) is list and all(type(k) is int and k>=0 for k in shape),\'layout\')\n        seen.add(col)\n        end=pos+8*math.prod(shape)\n        need(end<=len(blob),\'length\')\n        if col in subset:\n            need(shape==[n],\'vector-shape\')\n            v=np.frombuffer(blob,dtype=\'<f8\',count=n,offset=pos)\n            need(np.isfinite(v).all(),\'nonfinite\')\n            a[col]=v\n        pos=end\n    need(pos==len(blob) and set(a)==set(subset),\'missing-or-trailing\')\n    return h,a\n',env)
    return SimpleNamespace(**{x:y for x,y in env.items() if not x.startswith("__")})
P=unit_P()
def unit_D():
    env=globals().copy()
    exec('CHUNK_ROWS = 500\ndef draw_means(M, X):\n    """Per-draw means of each column of X over its finite entries, with multiplicity (womdr/draws.py Draws.sums)."""\n    X = np.asarray(X, dtype=np.float64)\n    if X.ndim == 1:\n        X = X[:, None]\n    R, n = M.shape\n    fin = np.isfinite(X)\n    V, F = np.where(fin, X, 0.0), fin.astype(np.float64)\n    S, N = np.empty((R, X.shape[1])), np.empty((R, X.shape[1]))\n    for r0 in range(0, R, CHUNK_ROWS):\n        rows = M[r0:r0 + CHUNK_ROWS]\n        off = (np.arange(len(rows), dtype=np.int64) * n)[:, None]\n        C = np.bincount((rows + off).ravel(), minlength=len(rows) * n).reshape(len(rows), n).astype(np.float64)\n        S[r0:r0 + len(rows)] = C @ V\n        N[r0:r0 + len(rows)] = C @ F\n    with np.errstate(divide=\'ignore\', invalid=\'ignore\'):\n        return S / N\ndef strict_band(d):\n    """A95: linear 2.5% and 97.5% quantiles; NA if any draw is undefined (womdr/draws.py strict_band)."""\n    d = np.asarray(d, dtype=np.float64)\n    if not np.isfinite(d).all():\n        return None\n    q = np.quantile(d, [0.025, 0.975])\n    return [float(q[0]), float(q[1])]\ndef ding(T, Tb):\n    """丁 for one model: T (10,) point differences, Tb (draws, 10).  Simultaneous band by the max statistic; the\n    smallest of the ten with the A95 band of the per-draw minimum."""\n    sd = Tb.std(axis=0, ddof=1)\n    use = sd > 0\n    z = np.abs(Tb[:, use] - T[use]) / sd[use]\n    q = float(np.quantile(z.max(axis=1), 0.95)) if use.any() else 0.0\n    bands = [[float(t - q * s), float(t + q * s)] if u else [float(t), float(t)] for t, s, u in zip(T, sd, use)]\n    j = int(np.argmin(T))\n    return dict(q=q, bands=bands, sd=sd, jmin=j, minband=strict_band(Tb.min(axis=1)))\n',env)
    return SimpleNamespace(**{x:y for x,y in env.items() if not x.startswith("__")})
D=unit_D()
def registered(n):
    """The shared scene draws, row-contiguous, one stream."""
    rng = np.random.Generator(np.random.PCG64(20261115))
    out = np.empty((20000, n), np.int16)
    for k in range(0, 20000, 100):
        out[k:k + 100] = rng.integers(0, n, size=(100, n))
    return out
GRADED = ('W4', 'W2', 'W1', 'W3')
COLUMNS=('B','W3','W4','N6_S0','W2','W1','S_S0','B_minus_W3')
COLS=COLUMNS
TEN = ('N1|F0', 'N2|F0', 'N3|F0', 'N4|F0', 'N5|F0', 'N6|F0', 'N6-1se', 'C|F0', 'CG|F0', 'M1')
def check(ok,code):
    if not ok:raise ValueError(code)
def read_w2(primary):
    head=['line','member','unit']+[k+x for k in COLS for x in ('_mm','_lower_mm','_upper_mm')]
    head+=['state_'+k for k in GRADED]+['Delta_mm','m_mm']
    a=list(csv.reader(io.StringIO(primary.decode('utf8')),delimiter='\t',strict=True))
    check(len(a)==5 and a[0]==head,'eight-columns')
    rows=[]
    start=head.index('W2_mm')
    for member,row in zip((*map(str,SEEDS),'joint'),a[1:]):
        check(row[:3]==['MTR-F',member,'mm'] and len(row)==len(head),'primary-member')
        parts=row[start:start+3]
        check(all(math.isfinite(float(v)) and v==repr(float(v)) for v in parts),'raw-cell')
        rows.append(tuple(float(v).hex() for v in parts))
    return tuple(rows)
def anchor(rows,M,primary):
    want=read_w2(primary)
    per=[r.w for r in rows]
    # joint.summarize L43-51, dual L70-74, never mean of per-seed intervals.
    got=tuple(tuple(float(v).hex() for v in J.band(x,M))
              for x in [*per,np.mean(per,axis=0)])
    check(got==want,'W2-bits')
    return got
SEEDS=(20261006,20261007,20261008)
S,N,G='S|F0','N6|F0','CG|F0'
FAMILY=(S,*TEN)
