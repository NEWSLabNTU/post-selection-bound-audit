"""Only fabricated bytes in RAM. Exercise the new custody-to-reduction route."""
import sys
from types import ModuleType
from pathlib import Path
import hashlib
import json
import struct
from dataclasses import replace
import numpy as np

D = Path(__file__).resolve().parents[1]
T = D.parents[2]
CODE = [
 [
  "cl1329_keyan11/aux_28i/aux_i.py",
  "b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d"
 ],
 [
  "cl1329_keyan11/aux_28i_key/aux_i_key.py",
  "125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd"
 ],
 [
  "cl1329_keyan11/aux_nd_28j/cells_j.py",
  "8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825"
 ],
 [
  "cl1329_keyan11/aux_nd_28j/reuse_j.py",
  "1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0"
 ],
 [
  "cl1329_keyan11/aux_nd_28k/cell_k.py",
  "3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea"
 ],
 [
  "cl1329_keyan11/aux_nd_28k_pass/one_pass_k.py",
  "fe0e0479c1818d461e14b99e179bdf5ab442fc9530a947c8247959ef40364b0c"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/aux_ratio_29b/ratio29.py",
  "35465665c28881e8ad9c2d6765aa79ae796e5289b485e5e818e582c127e9f03a"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/aux_29l_ratio/adapter29l.py",
  "8c68e126edbcc8b00b3f0154b284409c3826c0f751add9de5c60c611ba4eab3a"
 ],
 [
  "cl1329_keyan11/aux_29l/entry29l.py",
  "fbbb897f5dd741dbe5716b3ae1bfd7f833d9787ec6a1371b3072a0c163bbc55a"
 ],
 [
  "cl1329_keyan11/aux_29l/request_wf29l.py",
  "1353dd9e7b2d0c6fdc11f3a201837e35fdb71fcaf16908b348d1085018e332ce"
 ],
 [
  "cl1328_wf_origin/aux_29l/site_only/wf_site_l.py",
  "5ba2a6f2fe33ebab2c5c97909bfec1ff220b8709ab43d94fa259f96c66843008"
 ]
]
checks = 0
sources = {}


def check(name, want, got):
    global checks
    print(name, 'expected', want, 'observed', got,
          'MATCH' if got == want else 'HOLD', file=out, flush=True)
    if want != got:
        raise SystemExit(2)
    checks += 1


def verify(before):
    for path, pin in CODE:
        p = T/path
        b = p.read_bytes()
        check(('before ' if before else 'after ') + p.name, pin, sha(b))
        if before:
            sources[p.name] = b
            mod = ModuleType(p.stem)
            mod.__file__ = str(p)
            sys.modules[p.stem] = mod
            exec(compile(b, str(p), 'exec'), mod.__dict__)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def wire(value):
    """Original compact tagged JSON, >Q length, C-order blocks in visit order."""
    blocks = []
    def enc(x):
        if type(x) is np.ndarray:
            blocks.append(x.tobytes(order='C'))
            return ['a', x.dtype.str, x.shape]
        if type(x) is dict:
            return ['map', [[enc(k), enc(v)] for k,v in x.items()]]
        if type(x) in (list, tuple):
            return ['l' if type(x) is list else 't', list(map(enc,x))]
        return x
    b = json.dumps(enc(value), separators=(',',':'), allow_nan=False).encode()
    return b''.join([struct.pack('>Q', len(b)), b, *blocks])


N = 5858
SEEDS = ('20261006','20261007','20261008')
KEYS = tuple('fixture-'+str(i) for i in range(N))
LENGTHS = (0,) + (14,)*1952 + (16,)*1952 + (18,)*75 + (19,)*1878
EVENTS = ('r1','r2','r3')
FIELDS = frozenset(('b7.key','b7.L','arms[1]','arms[2]','arms[12]','nR','baseline'))
TAG = 'S-CG_over_native_H'


def menu(length, rows):
    # The number of action rows is specified independently of the outside length.
    slot = tuple('toy,"slot\\'+str(j) for j in range(32))
    if not length:
        slot = slot[:10] + (None,)*22
    other = ['outer-[x]'+str(j) for j in range(length)]
    v = np.full(rows, np.nan, dtype='<f2')
    return slot, other, v, v, v, np.zeros(rows, dtype='u1')


def fixture(rows14=466):
    # One ineligible null, one eligible numeric zero. Nonrequested array
    # elements include NaN; skipped JSON also contains quoted tag lookalikes.
    menus = {l: menu(l,n) for l,n in [(0,10),(14,rows14),(16,528),(18,590),(19,621)]}
    controls = [menus[l] for l in LENGTHS]
    if rows14 == 466:
        check('hand lengths',(N,3150786),(len(controls),sum(len(m[2]) for m in controls)))
    arm = np.full((N,18),np.nan,dtype='<f8')
    arm[:2,[1,2,12]] = 0.
    arm[2:,1] = 1.
    arm[2:,2] = 4.
    arm[2:,12] = 2.
    base = np.full((N,8),np.nan,dtype='<f8')
    base[:,0] = 23.
    hidden = np.array([np.nan,np.nan,np.nan],dtype='>f4')
    meta = dict(gate={'pass':True,'unused':'["a",[]]'},W1=hidden,W2=hidden,W3=hidden,W4=hidden,
                duals=(base, np.full_like(base,np.nan), 0.001),placebo={'a':hidden})
    b7 = tuple((key,l,199.,None if i==0 else 0. if i==1 else 6.,179.,None)
               for i,(key,l) in enumerate(zip(KEYS,LENGTHS)))
    return wire((20261006, ('draw',), 'note', meta, hidden, hidden, {'unused':hidden},
                 1234., {'z':hidden}, controls, arm, b7))


def changed(b, a, c):
    k = b.index(a, 8, 8+struct.unpack_from('>Q',b)[0])
    if len(a) != len(c):
        raise RuntimeError('fixture width')
    return b[:k]+c+b[k+len(a):]


def route(raw, name, reason=None, *, native=True, counts=True, alter=None):
    # The fabricated binding is supplied before the stream is made available.
    draw = np.stack([np.arange(N), np.zeros(N,dtype=np.int64), np.full(N,N-2,dtype=np.int64)])
    source_draw = draw.copy()
    for m in (draw,source_draw):
        m.setflags(write=False)
    axis = E.Header('toy','Wayformer','encoded','original','existing',SEEDS,(True,)*3,
                    EVENTS,draw,KEYS[::-1])
    alt = replace(axis,draws=source_draw)
    fields = FIELDS if counts else FIELDS-{'nR'}
    scope = fields|{'b7.row[3]'} if native else fields
    extra = A.Existing(E._bound(axis,axis.keys),'b7.row[3]','mm',
                       'max(0, S0_ADE - min_R_ADE)','held-in-same-decoded-buffer') if native else None
    if alter=='alias':
        extra = replace(extra,field='b7[3]')
    raws = tuple(changed(raw,b'20261006',s.encode()) for s in SEEDS)
    pins = tuple((s,sha(b)) for s,b in zip(SEEDS,raws))
    if alter=='pin':
        pins = ((SEEDS[0],'0'*64),)+pins[1:]
    if alter=='gate':
        axis = replace(axis,passed=(True,False,True))
    flow,kept = [],[]
    live = {k:sources[k] for k in Q.required(native)}
    def confirm(a,b,items,rights,seen):
        flow.append('confirm')
        return (a is axis and b is alt and items==('A25','A27') and rights==seen==scope)
    def take(requested):
        flow.append('take')
        if requested != (FIELDS if counts else FIELDS-{'nR','arms[1]','baseline'}):
            raise RuntimeError('unexpected request')
        return zip(SEEDS,raws)
    def keep(result):
        flow.append('keep')
        kept.append(result)
    cause = None
    try:
        W.dispatch(axis,alt,scope,scope,take,confirm,keep,members=live,pins=pins,existing=extra)
    except W.Refusal as err:
        cause = str(err)
    check(name+' status',reason,cause)
    want = [] if alter in ('gate','alias') else ['confirm','take']
    if not reason:
        want.append('keep')
    check(name+' events',want,flow)
    if not reason:
        return kept[0]


def refuse(name, why, fn):
    cause = None
    try:
        fn()
    except W.Refusal as exc:
        cause = str(exc)
    check(name,why,cause)


def new_header(raw, old, new):
    end = 8+struct.unpack_from('>Q',raw)[0]
    found = raw.index(old,8,end)
    return struct.pack('>Q',end-8+len(new)-len(old))+raw[8:found]+new+raw[found+len(old):]


def exercise():
    # Pointer-level controls check B explicitly. Algebra alone cancels B.
    b = np.full((2,8),np.nan)
    b[:,0] = [17.,-7.]
    tiny = dict(gate={'pass':True},prior=np.zeros(5,dtype='>i4'),duals=(b,b,1.))
    cb = W.Cursor(wire(tiny))
    p = cb.meta(2,True)
    check('column-zero offset',(17.,-7.),tuple(cb.column(p,0,2)))
    wrong = dict(tiny,duals=(b[:,:7],b,1.))
    refuse('wrong dual width','matrix',lambda: W.Cursor(wire(wrong)).meta(2,True))
    check('padding counted',(10,0,0),W.Cursor(wire(menu(0,10))).menu())
    v = list(menu(0,10))
    v[0] = v[0][:1]+(None,)+v[0][2:]
    refuse('hole inside deletion prefix','padding',lambda: W.Cursor(wire(tuple(v))).menu())
    b7 = ('toy',0,999.,None,123.,None)
    check('empty switch extension',0.,W.Cursor(wire(b7)).b7row(True)[3])
    raw = fixture()
    result = route(raw,'original-format')
    x, y, ratio = (result[j] for j in ('A25','A27',TAG))
    check('proxy fields',(N,'N6',('proxy','proxy')),(x['n'],x['comparator'],x['sources']))
    check('S versus N6',11712/5858,x['S-k']['point'])
    check('R cuts',(496.,558.),y['cuts'])
    check('eligible layers',(3904,75,1878),tuple(z['n'] for z in y['layers']))
    check('CG increments',(11709/3904,3.,3.),tuple(z['S-CG']['point'] for z in y['layers']))
    check('no CG flags',('proxy','missing','proxy'),
          tuple(y['layers'][1]['rates'][k]['source'] for k in ('S','CG','N6')))
    check('native with reverse axis and zero-only draw',(.5,1,None),
          (ratio['point'],ratio['invalid_draws'],ratio['A95']))
    route(raw,'old token forbidden','native-name',alter='alias')
    route(raw,'no dummy seed','incomplete-pack',alter='gate')
    route(raw,'independent commit','buffer-commit',alter='pin')
    route(changed(raw,b'"pass",true',b'"pass",null'),'wire gate','gate')
    route(changed(raw,b'["a","<f2",[466]]',b'["a","<f2",[465]]'),'one vector','lengths')
    route(fixture(465),'observed vs formula','R-cross-check')
    route(changed(raw,b'"fixture-1",14',b'"fixture-1",15'),'outside vs L','outside')
    route(changed(raw,b'"fixture-1",14',b'"fixture-0",14'),'duplicate','duplicate-key')
    route(raw+b'X','extra byte','boundary')
    route(changed(raw,b'["a","<f8",[5858,18]]',b'["a","<f8",[5858,17]]'),
          'wrong arm width','matrix')
    missing = new_header(raw,b'"fixture-1",14,199.0,0.0',b'"fixture-1",14,199.0,null')
    route(missing,'eligible null','native-H')
    narrow = route(missing,'no H right',native=False)
    check('A25 A27 unchanged',(True,True,'H_native_mm'),
          (narrow['A25']==x,narrow['A27']==y,narrow[TAG]['missing']))
    partial = route(missing,'no count inventory',counts=False)
    check('only requested projection',(True,('nR',),'no-paired-projection'),
          (partial['A25']==x,partial['A27']['missing'],partial[TAG]['missing']))


if __name__ == '__main__':
    with (D/'e_fmt/records/verify_pair_l.txt').open('x',encoding='utf-8',newline='\n') as out:
        verify(True)
        import request_wf29l as Q, entry29l as E, adapter29l as A, wf_site_l as W
        exercise()
        verify(False)
        print('MATCHES',checks,'PASS',file=out)
    print('29L site adapter synthetic only',checks,'PASS')
