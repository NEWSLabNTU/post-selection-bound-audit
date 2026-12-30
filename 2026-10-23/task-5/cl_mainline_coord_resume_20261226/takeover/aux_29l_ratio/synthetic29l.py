"""29L only. Seven invented rows per seed, no fixtures or real inputs."""
from dataclasses import replace
from pathlib import Path
import sys
import numpy as np

here = Path(__file__).resolve().parent
src = here.parents[2] / 'cl1329_keyan11'
sys.path[:0] = [str(here), str(here.parent / 'aux_ratio_29b')] + [
    str(src / folder) for folder in ('aux_nd_28k_pass','aux_nd_28k','aux_nd_28j',
                                      'aux_28i_key','aux_28i')]
import one_pass_k as K
import aux_i as I
import adapter29l as L

N = 0
def eq(k, x, y):
    global N
    print(k, 'observed', x, 'expected', y, flush=True)
    if isinstance(y,(float,tuple)):
        ok = np.allclose(x,y,rtol=0,atol=1e-12)
    else:
        ok = x == y
    if not ok:
        raise AssertionError(k)
    N += 1


KEYS = tuple('u'+str(i) for i in range(7))
GATE = (True,False,True)
M = np.array([[0,1,2,3,4,5,6],[1,1,3,3,5,5,0],[2,2,4,4,6,6,0]])
ITEMS = frozenset(('A25','A27'))
H = [0,0,1,2,3,4,5]
CG = [-99,-2,2,-1,3,-1,4]
N6 = [0,0,0,2,2,2,2]


class Rows:
    def __init__(self, rows):
        self.data = rows
        self.used = 0
    def __len__(self):
        return len(self.data)
    def __iter__(self):
        self.used += 1
        if self.used != 1:
            raise AssertionError('stream reopened')
        return iter(self.data)


def fixture(model, has, fault=''):
    a = I.Axis(model,KEYS,K.K.SEEDS,GATE,('u','v','w'),M.copy())
    ref = K.Bound('test-batch',a)
    fields = frozenset(' '.join(K._COLUMNS[model]).split())
    native = L.FIELD.get(model,'not-present')
    held = fields | {native} if has else fields
    scope = K.Scope(ref,ITEMS | {L.TAG},fields if fault=='permission' else held)
    proof = None
    if has:
        proof = L.Existing(ref,native,'mm',L.DEFINITION,'held-in-same-decoded-buffer')
        if fault=='draw':
            proof = replace(proof,bound=K.Bound(ref.batch,replace(a,draws=M[::-1])))
        if fault=='unit':
            proof = replace(proof,unit='m')
        if fault=='field':
            proof = replace(proof,field='arms[12]')
        if fault=='definition':
            proof = replace(proof,definition='calibrated')
        if fault=='new':
            proof = replace(proof,origin='extra')
    requests, streams = [], []
    def packet(s):
        result, counts = [], {}
        arms = np.zeros((7,18))
        for j,key in enumerate(KEYS):
            x = H[j] + ((-1,20,1)[s] if j == 5 else 0)
            h = H[j] + ((-1,90,1)[s] if j == 6 else 0)
            cg, n6, base = CG[j], N6[j], 50
            fold = K.K.fold_of(key)
            counts[key] = (j,int(j>0)) if model=='NDPNet' else j
            if model == 'AutoBot':
                r = dict(scenario_id=key,fold=fold,replaceable=int(j>0),
                         C_eval_minus_S0_mm=base,S_F0_increment_mm=x,
                         S_F0_total_mm=base+x,CG_F0_total_mm=base+cg,
                         N6_F0_increment_mm=n6,N6_F0_total_mm=base+n6,
                         S_F0_action_row=3 if x else -1)
                if has:
                    r['window_quantities'] = dict(window_id='other' if fault=='key' and j==2 else key,
                         L_w=0 if fault=='support' and j==1 else int(j>0),H_top1=str(h))
                result.append(r)
            elif model == 'Wayformer':
                arms[j,[1,2,12]] = [cg,x,n6]
                result.append((key,int(j>0),9999,h) if has and not (fault=='partial' and j==4)
                              else (key,int(j>0)))
            else:
                q = dict(C_eval=base,S=x+base,N6=n6+base,W1=x,W4=n6,W2=x-n6,
                         S_abstain=not x,N6_abstain=not n6,other_totals={'CG|F0':base+cg})
                result.append({'id':key,'fold':fold,'F0-29':q})
        rows = Rows(result)
        streams.append(rows)
        payload = (rows,arms,np.full(7,base)) if model=='Wayformer' else rows
        return a.seeds[s],a.passed[s],payload,counts

    def take(columns):
        requests.append(columns)
        if columns != fields or len(requests) != 1:
            raise AssertionError('changed projection')
        return tuple(packet(i) for i in range(3))

    out = L.reduce_once(scope,K.Source(ref,held,take),ITEMS,existing=proof)
    name = model + ('-H' if has else '-missing')
    eq(name+' original projection once',requests==[fields] and
       [r.used for r in streams]==[1,1,1],True)
    eq(name+' same draws',np.array_equal(a.draws,M),True)
    eq(name+' A25 point',out['A25']['S-k']['point'],1.)
    eq(name+' A25 paired',out['A25']['S-k']['A95'],(83/140,197/140))
    first = out['A27']['layers'][0]['S-CG']
    eq(name+' A27 point',first['point'],0.5)
    eq(name+' A27 paired',first['A95'],(-0.925,1.925))
    h = out.pop(L.TAG)
    if has:
        eq(name+' ratio point',h['point'],2/3)
        eq(name+' ratio paired',h['A95'],(1/30,97/60))
    else:
        eq(name+' isolated',h,dict(missing='H_native_mm'))
    return out


for model in ('Wayformer','AutoBot'):
    actual = fixture(model,True)
    missing = fixture(model,False)
    eq(model+' unchanged A25 A27',actual==missing,True)
fixture('NDPNet',False)

for model,case,reason in [
    ('Wayformer','draw','axis-draws'),
    ('Wayformer','field','native-field'),
    ('Wayformer','partial','b7-buffer'),
    ('AutoBot','permission','column-right'),
    ('AutoBot','unit','native-scale'),
    ('AutoBot','definition','native-scale'),
    ('AutoBot','new','extra-source'),
    ('AutoBot','key','window-key'),
    ('AutoBot','support','window-support'),
    ('NDPNet','unused','native-field')]:
    try:
        fixture(model,True,case)
    except ValueError as err:
        eq(model+' reject '+case,str(err),reason)
    else:
        raise AssertionError(case)
print('checks',N,'pass')
