"""Read only 29P synthetic observations and ordinary sources. No selection, no new fits or draws."""
import hashlib as h, math, re, sys, json, ast
from pathlib import Path
import numpy as np
files={
 "16": [
  "cl_supp04_paired_futures_20261229\\fixtures.py",
  "67f831191d5a04c4b8f47fd7d41eb616fab10cdafbfcb4e63760beaf8ac8b53e"
 ],
 "17": [
  "cl_supp04_paired_futures_20261229\\paired_b3.py",
  "da01e83ee6ec089343ef617c8a6c91de05d62dd49d8f25f29c176d9a60cb708c"
 ],
 "21": [
  "cl_supp04_paired_futures_20261229\\base.py",
  "c9f7af7aad8e3eed421cd7161712e1ac8a922a3c71917ad1314c18cf2816f6fa"
 ],
 "28": [
  "cl_supp04_paired_futures_20261229\\next_n\\step_p\\skew_selection.py",
  "57efc59e984e506af411b642e2fc5678a2c6b57ed9994044fc18e2168d41809f"
 ],
 "35": [
  "cl_supp04_paired_futures_20261229\\next_n\\step_p\\records\\skew.txt",
  "a39d4f381162e23ffcbec5de44c219c604f589ed53a207a724e9cc12f07a152e"
 ],
 "37": [
  "cl_supp04_paired_futures_20261229\\next_n\\step_p\\records\\seed_20261006.npz",
  "b2029eae1d64b227f22aaba687c7da5db0d3a549931ea0bd88dbb5d66f8fcbf6"
 ],
 "38": [
  "cl_supp04_paired_futures_20261229\\next_n\\step_p\\records\\seed_20261007.npz",
  "47667af32b1093bb878aa3396759193260021d3ffa30c55422e0050aac015e46"
 ],
 "39": [
  "cl_supp04_paired_futures_20261229\\next_n\\step_p\\records\\seed_20261008.npz",
  "2d7ee5ef23ddfd0ae2d918d3549768247165b8a4c31ddc59e77ea9f1598b8543"
 ],
 "40": [
  "cl_supp04_paired_futures_20261229\\next_n\\step_p\\records\\paired.npz",
  "05c83c97fde54102104dd381b26e9f579331fade9f8c1d00d370657098582baa"
 ],
 "42": [
  "cl_supp04_paired_futures_20261229\\next_n\\step_p\\records\\coverage.txt",
  "3fed68ed1e8885314bdb22757118171c5f73dbd9d690a78780d87c281609c828"
 ],
 "6343": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\step_o\\cg_single.py",
  "7c33b337283449fda040972c7aa44bc34f882b60f4eaf7759802460784cc0ae6"
 ],
 "6391": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\owner_CG_real_29o.json",
  "39c4ba35b2fdbea4eebca9f6c3c01a8ccd07cca00f8f484b446da900884b0760"
 ],
 "7077": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\P12_scope_29K_24.txt",
  "efb13e5a73452a72a54b4faa1f0f602d89e828c1f86786a2f02445bbd3cb51ea"
 ]
}
fit=Path(r'cl1329_keyan11\da29\r2\collect_01\fit29')
def check(tag,a,b):
    print(tag,'observed',a,'expected',b)
    if a!=b: raise SystemExit(tag)
def digest(p): return h.sha256(p.read_bytes()).hexdigest()
def get(i):return Path(files[str(i)][0])
def read(i):return get(i).read_text('utf-8-sig')
def close(tag,err):
    print(tag,'max abs error mm',float(err),'expected <= 1e-8')
    if not (0 <= err <= 1e-8): raise SystemExit(tag)
print('29P | recorded synthetic actions only. Python',sys.version,'NumPy',np.__version__)
for i,(path,expected) in files.items():check('file '+i,digest(Path(path)),expected)
manifest=Path(r'cl_supp04_paired_futures_20261229\records\fit.tsv')
check('fit source list',digest(manifest),'6b996a7f022fd3481c5f6b9a192783a285b1a1b73d4520a7a6b17952f9c68f63')
pins=dict(l.split() for l in manifest.read_text('utf-8-sig').splitlines())
for f in ['analysis_core.py','cl240_core.py','cl243_core.py','cl244_core.py','cl245_core.py','common.py']:
    check('formula '+f,digest(fit/f),pins[f])
log=read(35).splitlines()
n=460
index=np.arange(n)
speed=.75*(1+index%20)
speed[0]=.125
ok=(index<13)|((index-13)%37!=0)
fold=np.array([int.from_bytes(h.sha256(('womd-fold-v1|sim-%06d'%i).encode()).digest(),'big')%5 for i in index])
def sha(x):return h.sha256(x.tobytes('C')).hexdigest()
def length(x):return np.hypot(x[...,0],x[...,1]).mean(axis=-1)*1000
def cal(err):
    out=np.zeros_like(err)
    for k in range(5):
        tr=ok&(fold!=k)
        cuts=np.quantile(speed[tr],[i/10 for i in range(1,10)])
        labels=np.sum(speed[:,None]>=cuts,axis=1)
        coarse=(speed>=.5).astype(int)+(speed>=5).astype(int)
        for j in np.unique(labels[ok&(fold==k)]):
            target=(fold==k)&ok&(labels==j)
            pick=tr&(labels==j)
            if np.any(pick): out[target]=np.median(err[pick],axis=0)
            else:
                for t in np.flatnonzero(target):
                    out[t]=np.median(err[tr&(coarse==coarse[t])],axis=0)
    return out
counts=[];per=[];diffrows=[];gaps=[];kappas=[];all_limits=[]
for slot in range(3):
    seed=20261006+slot
    rng=np.random.default_rng(seed)
    X=rng.standard_normal((n,36))
    origin=rng.normal(0,.6,(n,30,2))
    ramp=np.linspace(.25,1.,30)[None,:,None]
    sig=(X[:,0,None,None]*ramp)*np.array([.06,.02])
    extra=rng.normal(0,.025,sig.shape)
    err=rng.normal(0,.009,sig.shape)
    err-=sig+np.where(rng.random((n,1,1))<.18,.25,-.045)*ramp
    expected=next(l for l in log if 'START SLOT '+str(seed)+' input hashes' in l).split('input hashes ')[1].split()
    check(str(seed)+' input bytes',[sha(x) for x in (X,err,fold,ok)],expected)
    mid=cal(err)
    with np.load(get(37+slot),allow_pickle=False) as z:
        check(str(seed)+' support',(np.array_equal(z['eligible'],ok),np.array_equal(z['fold'],fold)),(True,True))
        ch=z['choices'];k=z['kappa'];q,shared,near,pool=z['ordinals'].T;A,B=z['gates'].T
        check('fold order',ch[:,0].tolist(),list(range(5)))
        check('grid at both J',(ch[:,[4,6]]-ch[:,[3,5]]>1e-6).astype(int).tolist(),ch[:,1:3].tolist())
        check('fold to row',bool(np.array_equal(k[ok],ch[fold[ok],1])),True)
        check('all Q thresholds -infinity',int(np.isneginf(ch[:,9]).sum()),5)
        kappas.append(ch[:,1:3])
        gaps.extend((ch[:,4]-ch[:,3])[ch[:,1]==1].tolist())
        sel=ok&(k==1)
        row=[int(v.sum()) for v in [ok,sel,sel&A,sel&B,sel&(A!=B),sel&(q!=shared),sel&(q!=near),sel&(q!=pool)]]
        print('seed',seed,'ok k1 open local,pool flagdiff q!=shared,near,pool',row)
        counts.append(row)
        out=np.zeros((n,8))
        # Construct only the original synthetic offsets at the already selected positions.
        for i in np.flatnonzero(ok):
            size=5+i%9
            raw=rng.normal(0,.09,(size+3,30,2))[3:]
            raw[0]=sig[i]+extra[i];raw[1]=sig[i];raw[-1]=raw[0]
            rng.normal(0,.04,(6,30,2))
            d=(origin[i]+raw[z['ordinals'][i]])-origin[i]
            # Work directly with losses for actual moves including no-ops.
            residual=err[i]-mid[i]
            act=d*np.array([A[i],A[i],A[i],B[i]])[:,None,None]
            a,b,c,p=length(residual+act)
            alt=length(residual+float(A[i])*d[3])
            out[i]=[c-b,b-a,c-a,alt-a,p-alt,p-a,length(act[0]-act[1]),length(act[0]-act[3])]
            if q[i]!=near[i]:
                diffrows.append((seed,int(i),float(c-a),float(length(act[0]-act[2]))))
        close('8 columns vs output',np.max(abs(out-z['actual'])))
        close('8 columns vs executor reference',np.max(abs(out-z['reference'])))
        check('different first action vs nonzero first comparison',np.array_equal((q!=near)&ok,abs(out[:,2])>1e-8),True)
        per.append(out)
        all_limits.extend(z['cost'][sel].tolist())
check('counts',np.sum(counts,axis=0).tolist(),[1341,1170,1170,1170,0,0,6,0])
check('kappa=1 J201 and J101',np.vstack(kappas).sum(axis=0).tolist(),[13,12])
print('inner utility margin for 13 nonzero views min max',min(gaps),max(gaps))
print('pre-gate cost over selected k1 min max',min(all_limits),max(all_limits))
print('nonzero first sum: distinct scene count',len(set(i for _,i,_,_ in diffrows)),'Q better / worse',sum(g>0 for _,_,g,_ in diffrows),sum(g<0 for _,_,g,_ in diffrows))
print('first differences by seed, mm',[(seed,[round(g,9) for s,_,g,_ in diffrows if s==seed]) for seed in range(20261006,20261009)])
print('max excess over same-center Q-nearest displacement mm',max(abs(g)-d for _,_,g,d in diffrows))
with np.load(get(40),allow_pickle=False) as z:
    ix=z['draws']
    check('stored draw shape',ix.shape,(2000,n))
    w=np.concatenate((np.ones((1,n)),np.array([np.bincount(r,minlength=n) for r in ix])))
    den=w@ok.astype(float)
    check('paired supports',np.array_equal(den,z['denom']),True)
    num=w@np.mean(per,axis=0)
    unique=np.unique([i for _,i,_,_ in diffrows])
    print('draws that omit every differing case',int((w[1:,unique].sum(axis=1)==0).sum()))
    for name,div in [('eligible',den),('all',np.full(len(w),n))]:
        series=num/div[:,None]
        close(name+' 2000 draws+point 8 columns',np.max(abs(series-z[name])))
        check(name+' count Q1,Q2 nonzero',(abs(series[1:,[2,5]])>1e-8).sum(0).tolist(),[1996,0])
        check(name+' bound columns',np.count_nonzero(series[:,6:]),0)
        print(name,'first total mm point',series[0,2],'draws >0, <0, unresolved',*[int(sum(x)) for x in (series[1:,2]>1e-8,series[1:,2]<-1e-8,abs(series[1:,2])<=1e-8)])
# Administrative re-expression of the 29P checks. Do not infer completion.
for code,hrs in [('AB29K01','10:18'),('WF29K01','10:11')]:
    rows=[l.split() for l in read(7077).splitlines() if l.startswith(code+' launched_ns ')]
    prev,last=({t[i]:float(t[i+1]) for i in (5,7,9)} for t in rows[-2:])
    dt=last['seconds']-prev['seconds'];dc=last['cpu']-prev['cpu']
    print(code,'wall seconds',last['seconds'],'delta CPU/delta elapsed',dc,dt,dc/dt,'worker GiB',last['VmHWM']/2**30)
    check(code+' elapsed hh:mm floor','%02d:%02d'%(int(last['seconds']//3600),int(last['seconds']//60%60)),hrs)
src=ast.parse(read(6343))
params={a.targets[0].id:ast.literal_eval(a.value) for a in src.body if isinstance(a,ast.Assign) and isinstance(a.targets[0],ast.Name) and a.targets[0].id in ['ALPHA','LAMBDA','RHO']}
check('CG special grid',len(params['ALPHA'])*len(params['LAMBDA'])*(len(params['RHO'])+2),480)
auth=json.loads(json.loads(read(6391))['original']['content'][0]['text'].splitlines()[1])[0]
check('separate approval',auth['answer'],'同意按此范围，核齐后逐颗执行')
check('authorized window visits, not sample size',3*2915,int(re.search(r'共 ([0-9,]+) 窗次',auth['question'])[1].replace(',','')))
print('END | fixed synthetic results only. No new model run. No truth access.')
