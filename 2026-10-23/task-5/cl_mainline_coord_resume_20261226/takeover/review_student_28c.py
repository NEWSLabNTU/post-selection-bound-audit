from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={"187":["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md","f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"],"271":["cl_mainline_coord_resume_20261226\\takeover\\records/owner_student28c.json","adab2c06d40894fcbafee094fbebea9d6fa01a2a7df4236568082bbe9446245a"],"272":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_COMMON_FOUR_R16_STUDENT_OWNER_28C.md","12fcd8130428de0227e75764ced5c0f2fe7cc0698815d3644dad10407ea7174d"],"273":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_COMMON_FOUR_R16_STUDENT_OWNER_28C.txt","b363e19dac743b8636aa6e1ed9826af70551a0a60ea040253d9d56ca1a0e8a51"],"500":["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\student28c.py","e4814ed48b685c015bcdf598c08e0b24fdaded62c9a659d0cc882d6ac23007ca"],"501":["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\sample28c.py","19e13011b500fe07774a45f125cb255634926594034ce9306aad220d5c6f2365"],"502":["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\check28c.py","56bb667cf512a0f030900c4a9173f78d75c3dd3907dbb63f2c611e09ebe334b3"],"503":["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\run28c.py","3f9317482255ece0fb6b71f9e0860e4c5c5b529425bede9ceed924e30c28f7df"]}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')

pair(272)
import os,io
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):os.environ[key]='1'
import numpy as np
root=Path(pins['500'][0]).parent/'records'
def obj(s):
    buf=(root/s).read_bytes()
    if s.endswith('.json'):return json.loads(buf.decode('utf-8-sig'))
    with np.load(io.BytesIO(buf),allow_pickle=False) as z:return {i:z[i] for i in z.files}
def comp(k,x,y):
    err=float(np.max(np.abs(np.asarray(x)-np.asarray(y))))
    print(k,'observed max difference',err,'expected <= 1e-8, not the decision tolerance')
    if not err<=1.e-8:raise SystemExit(k)
r=obj('result28c.json')
check('synthetic only',r['synthetic_only'],True)
d=obj('sample28c.npz')
check('fresh fixture',str(d['identifier']),'K11W4-28C-P4000-Z3-20261228')
f,t=d['fold'],d['speed']
check('sample and pairs',[len(f),bool(np.all(f[1::2]==f[::2])),bool(np.all(t[1::2]==t[::2]))],[4000,True,True])
check('strata',np.bincount(10*f+t).tolist(),[80]*50)
check('draw matrix',d['draws'].shape,(2000,4000))
check('off/on',d['sign'].tolist()==[-1.,1.]*2000,True)
def reduce(groups):
    mean=groups.mean(axis=0)
    b,v,j,h=mean[:,:4].T
    return np.stack((b-v,b-j,j-v,h-v,j-h,mean[:,4],mean[:,5]),axis=1)
def dist(p):
    return np.sqrt(np.sum(p*p,axis=2)).mean(axis=1)
for w in ('binary','continuous','positive_scale'):
    if w!='binary' and r['control']!='PASS':break
    rows=[]
    for k in range(3):
        ident=w+'_'+str(k)
        info=obj('selection_'+ident+'.json')
        check(ident+' 25',sorted((a['a'],a['f']) for a in info),[(i,j) for i in range(5) for j in range(5)])
        for a in info:
            keep=sorted(set(range(5))-{a['a'],a['f']})
            if [a['valid']]+a['inner']!=keep or a['refit']!=keep:raise SystemExit('split')
            if len(a['losses'])!=15 or min(a['losses'],key=lambda e:(e[0],e[1],-e[2]))[1:]!=[a['band'],a['ridge']]:raise SystemExit('selection')
        item=obj(ident+'.npz')
        u0=np.asarray([[3.,4.],[-4.,3.]]*15)
        target=(np.arange(4000)%2)[:,None,None]*u0
        if w=='positive_scale':target*=1.+.75*d['z'][k,:,None,None]
        j=item['prediction']
        cw=item['weights'][f,:,(t>=3).astype(int)]
        comp(ident+' oracle weights',cw[:,0],1.)
        e=np.stack([dist(target),dist(target-target*cw[:,0,None,None]),dist(target-j*cw[:,1,None,None]),dist(target-j*cw[:,0,None,None])],axis=1)
        comp(ident+' B V J F',item['errors'],e)
        mse=np.stack([np.square(target).mean((1,2)),np.square(target-j).mean((1,2))],axis=1)
        comp(ident+' imitation',item['mse'],mse)
        rows.append(np.column_stack((e,mse)))
    allrows=reduce(np.stack(rows))
    a,g,delta,fv,adj,z,mse=allrows.mean(0).tolist()
    if w=='binary':
        comp('oracle by construction',a,2.5)
        reported=r['positive']
        observed='UNDECIDED' if reported['A']<=0 else ('PASS' if 10*reported['E']>=9*reported['A'] else 'FAIL')
        check('raw verdict',r['control'],observed)
        check('independent verdict',r['control'],'UNDECIDED' if a<=0 else ('PASS' if 10*g>=9*a else 'FAIL'))
        comp('points',[a,g,g/a,z,mse,1.-mse/z],[reported[x] for x in ('A','E','recovery','mse_zero','mse_student','mse_drop')])
        print('A E recovery imitation_drop',a,g,g/a,1.-mse/z,'margin',10*g-9*a)
        if observed!='PASS':
            check('dependent fields',r['descriptions'],'HELD')
            break
    summary=obj('scene_'+w+'.npz')
    comp(w+' contrasts',summary['contrasts'],allrows)
    comp(w+' identity',[a-g,adj+fv],[delta,delta])
    published=r['descriptions'][w]
    comp(w+' description',[g/a,delta,fv],[published[s] for s in ('recovery','D','F_minus_V')])
    paired=np.stack([np.bincount(x,minlength=4000)@allrows/4000 for x in d['draws']])
    comp(w+' all draws',paired,summary['paired'])
    comp(w+' D,FV endpoints',np.quantile(paired[:,2:4],[.025,.975],axis=0).T,[published['D_paired'],published['FV_paired']])
    print('descriptive',w,g/a,delta,fv)
check('post',sha(script.read_bytes()),sys.argv[1])
print('PASS readback only. No refit, no real inputs. Verdict above.')
