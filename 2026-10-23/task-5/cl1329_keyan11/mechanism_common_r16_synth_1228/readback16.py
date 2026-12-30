from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)


import numpy as np,json,re
R=D/'records'
log=read(R/'first16.txt','6f04ac5ec8c1171bb91adaa6f825c3cbe0636665745acc9f4e77d5c6cab4978f')
read(R/'launch16.txt','daa5de7064d4ecf093bb109d4a666eab453e53a3edcfb9a3f8fe0e151c798bc7')
ids=[*range(1,20),*range(21,38)]
ck('positive numbering',sorted(int(l.split()[1]) for l in log if l.startswith('P ')),ids)
ck('negative numbering',sorted(int(l.split()[1]) for l in log if l.startswith('property ') and l.endswith('accepted False expected False')),ids)
sha={s.split()[1]:s.split()[-1] for s in log if s.startswith('created ')}
ck('saved',len(sha),17)
for name,h in sha.items():
    ck('local',Path(name).name,name)
    ck(name,hashlib.sha256((R/name).read_bytes()).hexdigest(),h)
tables=json.loads((R/'tables16.json').read_bytes())
ck('chains',len(tables),16)
# Raw truth model at unit seed. D = direct prototype, +/- = menu twins.
# No saved intermediate is used to derive any reference.
draw=np.random.default_rng(20261228).integers(0,50,size=(2000,50))%10
mass=np.vstack([np.full(10,5),np.array([np.bincount(x,minlength=10) for x in draw])])
def check(name,got,ref):
    v=np.asarray(got,float);u=np.asarray(ref,float)
    err=np.max(abs(v-u))
    print(name,'max deviation observed',err,'expected <= 1e-9')
    if not err<=1e-9:raise SystemExit(1)
def endpoints(x):return [x[0],*np.percentile(x[1:],[2.5,97.5])]
tot=0
for cell in ['AutoBot','Wayformer','DenseTNT','NDPNet']:
    for world in ['blank','direct','move','both']:
        label=cell+'_'+world
        reports=tables[label]
        ck('support '+label,sorted(reports),sorted(['replace','all']+(['common'] if cell=='AutoBot' else [])))
        for scope,obj in reports.items():
            m=mass.copy()
            if scope=='common':m[:,6:9]=0
            den=np.full(len(m),50) if scope=='all' else m[:,:9].sum(1)
            unit=1.125/den
            direct=world in ('direct','both')
            move=world in ('move','both')
            mixed=world=='move'
            d=m[:,0]+m[:,3]+m[:,6]
            lo=m[:,1]+m[:,2]; mid=m[:,4]+m[:,5]; hi=m[:,7]+m[:,8]
            # V fills both twins with unit S coefficient on each group in motion worlds.
            # Only motion without direct signal pays an unavoidable D cost.
            V=d*mixed
            baseline=(lo+mid+hi)*move
            # In the high pair N6 can choose either sign. All off-block pG are zero.
            high=2*np.minimum(m[:,7],m[:,8])*move
            off=(lo+mid)*move
            b2=(off+high-V)*unit
            b2on=high*unit
            b2off=(off-V)*unit
            # Donor on low twins is identical. In middle: reversed or missing,
            # with only nonnegative donor coefficients. On high it spans both.
            b3off=(mid*move+np.minimum(m[:,0]*mixed,lo)-V)*unit
            zero=den*0.
            model={'b1':b2,'b2':b2,'b2off':b2off,'b2on':b2on,'b3':b3off,'b3off':b3off,'b3on':zero}
            errors=[];oracle=[]
            for k,x in model.items():
                errors.extend([obj[k]['point'],obj[k]['bound'],obj[k]['left']])
                oracle.extend([x[0],x[0],np.percentile(x[1:],2.5)])
            for k,x in {'rA':(baseline-V)*unit,'O':(off-V)*unit,'H':(baseline+d*direct)*unit,
                        'HR':(hi*move+m[:,6]*direct)*unit,'A0':2*m[:,4]*move*unit,
                        'offmissing':m[:,5]*unit,'onmissing':zero}.items():
                errors.extend(obj[k][:3]);oracle.extend(endpoints(x))
            check(label+'/'+scope,errors,oracle)
            ck('student state',obj['studentRead'],'withheld')
            tot+=len(oracle)
ck('endpoints',tot,36*42)
print('RESULT: PASS')
