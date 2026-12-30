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


import numpy as np,json
R=D/'records'
read(D/'DERIVE_28B.txt','96c6e4525fe9f49d830ea9400fa592b13f0a6a41ac234d0b74517b07a246c08d')
read(D/'readback16.py','0d68f8ec7321641e5edfe7cada466946cdf7a0a4aecbce1946241117567a3d41')
read(R/'readback16.txt','211e2045ca86e67245626a6f40c22f2abd981975d43a20566a908026a0c8af9b')
read(D/'book16.py','6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83')
read(D/'account16.py','0ef43c0977cde01e0bb7e64dc78f5722b620b13e864f4b3f712ec5f4c8c93cde')
raw=read(R/'first16.txt','6f04ac5ec8c1171bb91adaa6f825c3cbe0636665745acc9f4e77d5c6cab4978f')
ck('original tables pin',next(l.split()[-1] for l in raw if l.startswith('created tables16.json ')),'2ac91cfe64459d3d69adf3accc57c34b4dd6b3080bf9598ba52def8ed5d8f29b')
# Independent construction precomputed before loading any result values.
positions=np.random.Generator(np.random.PCG64(20261228)).integers(0,50,(2000,50))
rows=np.vstack((np.arange(50),positions))
factors=np.array([8,9,10])/8
def geometry(scope,world):
    j=rows%10
    use=j<(6 if scope=='common' else 9)
    denom=(np.ones_like(use) if scope=='all' else use).sum(axis=1)
    nd=lambda i:((j==i)&use).sum(axis=1)
    travel=world in ('move','both')
    cal=world in ('direct','both')
    cost=(nd(0)+nd(3)+nd(6)) if travel and not cal else 0*denom
    ll,mm,hh=[(nd(i)+nd(i+1))*travel for i in (1,4,7)]
    high=np.minimum(2*nd(7),2*nd(8))*travel
    low=np.minimum(nd(0),ll) if travel and not cal else 0*denom
    # Evaluate the actual finite scalar possibilities, not saved intermediate results.
    high2=np.min([np.abs(int(travel)-s)*nd(7)+np.abs(-int(travel)-s)*nd(8) for s in (-1,0,1)],axis=0)
    low2=np.min([(ll*(1-s)+nd(0)*s*int(travel and not cal)) for s in (0,1)],axis=0)
    as_mm=lambda x:np.mean(np.array([x*a for a in factors]),axis=0)/denom
    z=0*denom
    expected={'b1':ll+mm+high2-cost,'b2':ll+mm+high2-cost,'b2off':ll+mm-cost,'b2on':high2,
              'b3':low2+mm-cost,'b3off':low2+mm-cost,'b3on':z,'rA':ll+mm+hh-cost,'O':ll+mm-cost,
              'H':ll+mm+hh+cal*(nd(0)+nd(3)+nd(6)),'HR':hh+cal*nd(6),'A0':nd(4)*2*travel}
    ref={k:as_mm(v) for k,v in expected.items()}
    ref['offmissing']=nd(5)/denom
    ref['onmissing']=z/denom
    # Prior readback L37-83, old definition only. Never imported or executed.
    m=np.array([np.bincount(v,minlength=10) for v in j])
    if scope=='common':m[:,6:9]=0
    den=np.full(len(m),50) if scope=='all' else m[:,:9].sum(1)
    unit=1.125/den
    d=m[:,0]+m[:,3]+m[:,6]
    lo=m[:,1]+m[:,2];mid=m[:,4]+m[:,5];hi=m[:,7]+m[:,8]
    V=d*(world=='move')
    baseline=(lo+mid+hi)*travel
    upper=2*np.minimum(m[:,7],m[:,8])*travel
    off=(lo+mid)*travel
    b2=(off+upper-V)*unit
    b3=(mid*travel+np.minimum(m[:,0]*(world=='move'),lo)-V)*unit
    old=dict(b1=b2,b2=b2,b2off=(off-V)*unit,b2on=upper*unit,b3=b3,b3off=b3,b3on=z,
             rA=(baseline-V)*unit,O=(off-V)*unit,H=(baseline+d*cal)*unit,HR=(hi*travel+m[:,6]*cal)*unit,
             A0=2*m[:,4]*travel*unit,offmissing=m[:,5]*unit,onmissing=z)
    info={'offabsent':as_mm(nd(5)*travel),'onabsent':as_mm(z),'missing':ref['offmissing']}
    return ref,old,info
all_ref={(world,scope):geometry(scope,world) for world in ('blank','direct','move','both') for scope in ('replace','all','common')}
tables=json.loads(''.join(read(R/'tables16.json','2ac91cfe64459d3d69adf3accc57c34b4dd6b3080bf9598ba52def8ed5d8f29b')))
def ends(x,model):
    if model:return [x[0],x[0],np.quantile(x[1:],.025)]
    return [x[0],*np.quantile(x[1:],[.025,.975])]
def each(label,scope,obj,ref,old,info):
    vals=[]
    for k,x in ref.items():
        model=k.startswith('b')
        tags=['point','bound','left'] if model else ['point','q025','q975']
        data=[obj[k][v] for v in tags] if model else obj[k][:3]
        for key,obs,before,want in zip(tags,data,ends(old[k],model),ends(x,model)):
            vals.append((label,scope,k,key,obs,before,want,'fraction' if k.endswith('missing') else 'mm'))
    for k,x in info.items():
        for key,obs,want in zip(['point','q025','q975'],obj[k][:3],ends(x,False)):
            vals.append((label,scope,k,key,obs,None,want,'fraction' if k=='missing' else 'mm'))
    for k in ['offmissing.n','onmissing.n','missing.n']:
        for a,obs in enumerate(obj[k]):
            vals.append((label,scope,k,'seed'+str(a),obs,None,0 if k=='onmissing.n' else 5,'windows'))
    return vals
def report(name,records):
    fields=('chain','support','field','stat','observed','old','independent','unit')
    print('BEGIN',name,*fields,sep='\t')
    for row in records:print(*row,sep='\t')
    source=[r for r in records if r[5] is not None]
    dif=[r for r in source if abs(r[4]-r[5])>1e-9]
    new=[r for r in records if abs(r[4]-r[6])>1e-9]
    max_old=max(source,key=lambda r:abs(r[4]-r[5]))
    print('SUMMARY',name,'observations',len(records),'original',len(source),'old deviations',len(dif),
          'old fields',sorted(set(r[2] for r in dif)),'independent deviations',len(new),
          'max independent',max(abs(r[4]-r[6]) for r in records),'original max',abs(max_old[4]-max_old[5]))
    print('FIRST OLD',name,dif[:1],'MAX OLD',max_old,'FIRST INDEPENDENT',new[:1])
    print('SUPPORT',name,[(s,key,sum(r[1]==s and r[3]==key for r in dif)) for s in ('replace','all','common') for key in ('point','q025','q975')])
out=[]
for cell in ('AutoBot','Wayformer','DenseTNT','NDPNet'):
    for world in ('blank','direct','move','both'):
        label=cell+'_'+world
        for scope,obj in tables[label].items():
            items=each(label,scope,obj,*all_ref[world,scope])
            if label=='AutoBot_blank' and scope=='replace':report('original_group',items)
            out.extend(items)
report('all_groups',out)
print('Diagnostic only. No acceptance decision.')
