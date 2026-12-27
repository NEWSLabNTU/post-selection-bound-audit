"""Local B3 fixture-only acceptance. No external inputs."""
import sys, platform
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
import numpy as np

D = Path(__file__).resolve().parent
ncheck = 0


def compare(tag, got, want):
    global ncheck
    print(tag, 'observed', got, 'expected', want, flush=True)
    if got != want:
        raise AssertionError(tag)
    ncheck += 1


pins = {'speed_arrays.py': '1ab0e8c5a60a63f3afd7553b4b9ed599f5d7bc71ac3c63ea2155543b2a591686',
        'fixture.py': '0eb8ab82ed7d3c92f068f9443b35d94d0815fbe289aa806de4acd055f91ed3f2'}
for p, h in pins.items():
    compare('pre '+p, sha256((D/p).read_bytes()).hexdigest(), h)
sys.path.insert(0, str(D))
import fixture as f
import speed_arrays as a
for module in (a,f):
    compare('source', Path(module.__file__).resolve(), D/(module.__name__+'.py'))
print('runtime',platform.python_version(),np.__version__,sys.argv)
compare('mode',sys.argv[1:],['--fixture-only'])
compare('no gain or label in classifier',a.design.__code__.co_varnames[:a.design.__code__.co_argcount],
        ('speed','fold','replaceable'))


def numbers(label, obs, exp):
    global ncheck
    x, y = np.asarray(obs,float), np.asarray(exp,float)
    print(label, 'observed',x.tolist(),'expected',y.tolist(),flush=True)
    if x.shape != y.shape or not np.allclose(x,y,atol=1e-12,rtol=0,equal_nan=True):
        raise AssertionError(label)
    ncheck += 1


def reject(tag, op, msg):
    got = 'accepted'
    try:
        op()
    except ValueError as ex:
        got = str(ex)
    compare(tag,got,msg)


def mismatch(tag, candidate, ref):
    print('mutant',tag,'observed',candidate,'expected reference',ref)
    compare('detect '+tag,not np.allclose(candidate,ref,atol=1e-12,rtol=0,equal_nan=True),True)


def percentile(arr, p):
    y = sorted(arr)
    r = p*(len(y)-1)
    j = int(r)
    return y[j]+(r-j)*(y[min(j+1,len(y)-1)]-y[j])


def reference(indices, group):
    # Hand-specified increments rather than values returned from the totals converter.
    st = [i for i in indices if i in group]
    mv = [i for i in indices if i not in group]
    def avg(vals, ids):
        return F(sum(vals[i] for i in ids),len(ids))
    s, g, c = f.AVG['S'], f.AVG['CG'], f.AVG['C']
    diff = [0,2,5,0,5,1,-2,2,2,0]
    d0, d1 = avg(diff,st), avg(diff,mv)
    p, q = F(len(st),len(indices)), F(len(mv),len(indices))
    row = dict(n0=len(st),n1=len(mv),D0=d0,D1=d1,H=d0-d1,
               contrib0=p*d0,contrib1=q*d1,all=avg(diff,indices),
               R_CG=p*avg(s,st)+q*d1, R_C=p*avg(s,st)+q*(avg(s,mv)-avg(c,mv)))
    for k, vals in f.AVG.items():
        row[k+'0'], row[k+'1'] = avg(vals,st), avg(vals,mv)
    return row


def check_model(model, expected, excluded):
    case = f.example(model)
    cuts, layers, means, out = a.reduce_arrays(**case)
    compare(model+' excluded from cut fitting',tuple(i for i,r in enumerate(case['replaceable']) if not r),excluded)
    speeds = (0,1,2,2,2,5,10,20,30,40)  # hundredths
    for j in range(5):
        train = [F(v,100) for i,v in enumerate(speeds) if i%5 != j and i not in excluded]
        exact = [percentile(train,F(k,10)) for k in range(1,10)]
        numbers(model+' fold '+str(j),cuts[j],exact)
        for i in (j,j+5):
            compare('layer '+str(i),int(layers[i]),sum(F(speeds[i],100)>=t for t in exact))
    compare(model+' P10 low keys',tuple(np.flatnonzero(layers<3).tolist()),expected)
    numbers(model+' three seeds by window',means,[[f.AVG[k][i] for k in ('S','CG','C','N6')] for i in range(10)])
    fixed = (0,1,2,3,4)
    for grouping, group in [('P10',expected),('fixed',fixed)]:
        label=model+' '+grouping
        z=out[grouping]
        rows=[reference(ix,group) for ix in (tuple(range(10)),)+f.DRAWS]
        compare(label+' metrics',sorted(z['rows']),sorted(rows[0]))
        for key in sorted(rows[0]):
            vals=[r[key] for r in rows]
            numbers(label+' '+key,z['rows'][key],vals)
            if key not in ('n0','n1'):
                numbers(label+' A95 '+key,z['bands'][key],[percentile(vals[1:],p) for p in (F(1,40),F(39,40))])
        for j,arm in enumerate(('CG','C')):
            fall=[0 if i in group else f.AVG[arm][i] for i in range(10)]
            numbers(label+' fallback '+arm,z['fallback'][:,j],fall)
            numbers(label+' residual '+arm,z['residual'][:,j],[f.AVG['S'][i]-fall[i] for i in range(10)])
            # In total coordinates the low group goes back to the nonzero calibration baseline.
            for r in case['rows']:
                single=np.column_stack([np.subtract(r[k],r['B']) for k in ('S','CG','C','N6')])
                via_panel=a.panel(single,np.array([i in group for i in range(10)]),np.array(f.DRAWS))
                numbers(label+' totals '+arm+' '+r['seed'],
                        np.array(r['B'])+via_panel['fallback'][:,j],
                        [r['B'][i] if i in group else r[arm][i] for i in range(10)])
        compare(label+' all repeated',len(group),int(z['rows']['n0'][0]))
    return out

ab = check_model('AutoBot',(0,1),(9,))
nd = check_model('NDPNet',(0,1,2,4),(0,3))
p, y = ab['P10'], nd['P10']
def point(z):
    return [z['rows'][k][0] for k in ('D0','D1','H','R_CG','R_C')]
numbers('AB hand',point(p),[1,13/8,-5/8,13/10,6/10])
numbers('NDP hand',point(y),[3,3/6,5/2,13/10,10/10])
numbers('fixed hand',point(ab['fixed']),[12/5,3/5,9/5,13/10,1])
numbers('first resample',[p['rows'][k][1] for k in ('n0','n1','D0','D1','H')],[3,7,2,11/7,3/7])
mismatch('replaced speed grouping by positive gain',np.flatnonzero(np.array(f.AVG['S'])>0).size,p['rows']['n0'][0])
mismatch('ties to lower layer',sum(v<=.02 for v in f.SPEED),p['rows']['n0'][0])
mismatch('fixed equality',sum(v<=.05 for v in f.SPEED),ab['fixed']['rows']['n0'][0])
mismatch('fixed denominator',6/2,p['rows']['D0'][1])
mismatch('sum conditional means',1+13/8,p['rows']['all'][0])
mismatch('wrong pairing',p['rows']['D0'][1]-p['rows']['D1'][2],p['rows']['H'][1])
mismatch('interval subtraction',p['bands']['D0']-p['bands']['D1'],p['bands']['H'])
mismatch('keep CG in low',f.AVG['CG'][1],p['fallback'][1,0])
mismatch('return to S0',0,11+p['fallback'][1,0])
mismatch('wrong fallback arm',p['residual'][5,1],p['residual'][5,0])
mismatch('pool seeds as extra sampled windows',3*p['rows']['n0'][1],3)
mismatch('pool over seeds before draw',f.example('AutoBot')['rows'][0]['W1'][2],6)
# A single extraction error can make both arms retain the same baseline.
for model in ('AutoBot','NDPNet'):
    bad=f.example(model)
    base=bad['rows'][0]['B'][1]
    bad['rows'][0]['B'][1]=0
    r=bad['rows'][0]
    compare(model+' unchanged W2 with offset',r['S'][1]-r['N6'][1],r['W1'][1]-r['W4'][1])
    reject(model+' omitted B',lambda:a.reduce_arrays(**bad),'W1')
    for k, tag in [('W1','W1'),('W4','W4'),('S','W1'),('N6','W4')]:
        bad=f.example(model)
        bad['rows'][2][k][5]+=1
        reject(model+' single '+k,lambda:a.reduce_arrays(**bad),tag)
    bad=f.example(model)
    bad['rows'][0]['CG']=bad['rows'][0]['C']
    changed=a.reduce_arrays(**bad)[3]['P10']
    mismatch(model+' CG column replaced',point(changed)[0],point(ab['P10'] if model=='AutoBot' else nd['P10'])[0])
bad=f.example('NDPNet')
bad['rows'][1]['W2'][0]=1
reject('stored W2',lambda:a.reduce_arrays(**bad),'W2')
bad=f.example('AutoBot')
bad['rows'][2]['keys']=tuple(reversed(f.KEYS))
reject('order',lambda:a.reduce_arrays(**bad),'order')
bad=f.example('NDPNet')
bad['rows'][2]['usable']=False
reject('not three eligible',lambda:a.reduce_arrays(**bad),'eligibility unconfirmed')
bad=f.example('NDPNet')
bad['draws']=f.DRAWS[::-1]
reject('wrong table',lambda:a.reduce_arrays(**bad),'draw identity')
orig=np.zeros((3,10),bool)
orig[:,1]=True
compare('true zero is acted',a.true_bits(orig,'original',orig).sum(),3)
wrong=orig.copy()
wrong[0,1]=False
reject('gain zero misread',lambda:a.true_bits(wrong,'original',orig),'flag')
reject('gain proxy',lambda:a.true_bits(orig,'nonzero',orig),'flag source')
compare('no bits',a.true_bits(None,None,None),None)
extra=f.example('AutoBot')
extra['draws']=f.DRAWS+((0,)*10,(9,)*10)
extra['draw_sha']=f.pin(extra['draws'])
z=a.reduce_arrays(**extra)[3]['P10']
numbers('support n0',z['rows']['n0'][-2:],[10,0])
numbers('support n1',z['rows']['n1'][-2:],[0,10])
for field in ('D0','D1','H'):
    compare('invalid whole band '+field,z['bands'][field],None)
for field in ('all','R_C','R_CG','contrib0','contrib1'):
    compare('kept '+field,bool(np.isfinite(z['bands'][field]).all()),True)
for p,h in pins.items():
    compare('post '+p,sha256((D/p).read_bytes()).hexdigest(),h)
print('FINAL PASS',ncheck,'observations. Synthetic inputs only.')
