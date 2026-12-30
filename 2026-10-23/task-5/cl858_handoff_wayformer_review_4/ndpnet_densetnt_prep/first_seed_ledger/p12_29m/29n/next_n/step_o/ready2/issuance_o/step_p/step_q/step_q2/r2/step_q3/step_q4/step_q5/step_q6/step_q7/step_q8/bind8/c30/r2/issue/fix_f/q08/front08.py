from pathlib import Path
from hashlib import sha256
import sys,os,json,ast,types,subprocess
D=Path(__file__).resolve().parent
def h(b):return sha256(b).hexdigest()
def load(name,raw):
    m=types.ModuleType(name.stem)
    m.__file__=str(name)
    exec(compile(raw,str(name),'exec',dont_inherit=True),vars(m))
    return m
p=D/'startup08.py'
b=p.read_bytes()
assert h(b)=='a79cc4353a6fd5276cd4157cabfff70d3e5923bf97f21e8894e4ff9ffd5465f2'
q=load(p,b)
a,bill,read=q.inputs()
def save(p,b):
    with p.open('xb') as f:assert f.write(b)==len(b)
    assert p.read_bytes()==b
    return h(b)

joinpin='3dde5f030b952a6d1bd2216821322aae71d1e4a22f8408722b3b50bb42d28e8d'
j=load(D/'join08.py',q.get(D/'join08.py',joinpin))
old=j.prior_inventory()
inv=j.inventory()
T=q.T
main=json.loads(q.get(D/'release/ordinary08.json','c9933ff1a64020e01eba885f70e3b1c056fab8950def34539db189d9bd3582d8'))
for k in ['phase','side','bill']:main['old_'+k]=old[k]
def add(k,p,pin):
    q.get(p,pin)
    assert k not in main
    main[k]=[p.relative_to(T).as_posix(),pin]
side,support=j.proposed08(inv)
for lane,group in [('side',side),('support',support)]:
    for k,pin in group.items():add(lane+'/'+k,D/'release'/lane/k,pin)
for row in j.source(inv,'bill').decode().splitlines():
    lane,kind,n,pin=row.split('\t')
    if lane=='software' and a[Path(n).name][1]!=pin:add('change/'+n,D/'rev'/Path(n).name,pin)
assert sum(k.startswith('change/') for k in main)==15
mp=save(D/'image08.json',(json.dumps(main,sort_keys=True,indent=2)+'\n').encode())
def upd(s):
    for x,y in [('29Q07','29Q08'),('29Q_AUDIT07','29Q_AUDIT08'),('08_E30H','08_E30I'),('ND07_','ND08_'),('install07','install08'),('failure07','failure08'),('target07','target08'),('FOREGROUND_07','FOREGROUND_08'),('pack07h','pack08'),('dispatch07h','dispatch08'),('join07h','join08'),('foreground07h','foreground08'),('bind07','bind08')]:
        s=s.replace(x,y)
    return s
def replace(s,x,y):
    assert s.count(x)==1,x
    return s.replace(x,y)
fg='84f25da3b74fc52e36b2ac6fbb085837d5b93c677deddebfb126a9b76e1165c1'
pk='f0dfc0b6eac12da7b24c1780ef3435e27c438cf51f31532c5201599bfc0d1474'
s=upd(q.get(q.W/'foreground07h.py',fg).decode())
s=replace(s,'def install08(F,outer,*,rows,',"""def replace08(image,soft,prior,patch):
    need(set(image)==set(prior)==set(soft) and len(image)==55,'software')
    need(len(patch)==15 and set(patch)=={k for k in soft if soft[k]!=prior[k]},'delta')
    need(all(h(b)==prior[k] for k,b in image.items()),'origin')
    updated={**image,**patch}
    need(all(h(b)==soft[k] for k,b in updated.items()),'revision')
    return updated
def environment08(env,S):
    need(not set(env)-S.ALLOWED_ENV and not env['CUDA_VISIBLE_DEVICES'],'env')
    for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS','OMP_NUM_THREADS','NUMEXPR_NUM_THREADS'):
        need(env.get(k)=='1','thread')
def install08(F,outer,*,prior,patch,rows,""")
s=replace(s,"    image={}\n    dirs=set()","    need(set(prior)==set(soft),'original')\n    image={}\n    dirs=set()")
s=replace(s,"image[name]=F.readback(origin,pin)","image[name]=F.readback(origin,prior[name])\n    image=replace08(image,soft,prior,patch)")
s=replace(s,'9969664,135168,135,11','10063872,0,139,0')
s=replace(s,'10035200,140','10129408,144')
s=replace(s,"    S,side=Y.service(Y.SIDE,a['side_receipt'])", """    oldY,oldF=source('old_side'),source('old_phase')
    oldS,previous=oldY.service(oldY.SIDE,a['side_receipt'])""")
s=replace(s,"    Z=F.fresh(side['deploy_q2.py'],a['support_receipt'])\n    soft=F.verify(Z,F.TARGET)", """    oldZ=oldF.fresh(previous['deploy_q2.py'],a['support_receipt'])
    oldsoft=oldF.verify(oldZ,oldF.TARGET)
    helper=load('original',oldsoft['outer.py'],oldF.OPIN)
    prior,priv=helper.unpack('software').split(software['old_bill'])
    patch={k[7:]:b for k,b in software.items() if k.startswith('change/')}
    side={k[5:]:b for k,b in software.items() if k.startswith('side/')}
    soft={k[8:]:b for k,b in software.items() if k.startswith('support/')}
    Y.exact(side)
    need(side['worker_q3.py']==previous['worker_q3.py'] and Y.PINS==a['side_candidate'],'guard')
    Z=F.load(side['deploy_q2.py'],F.ZPIN,'deploy')
    need(F.expect(Z)==a['support_candidate'] and {k:h(b) for k,b in soft.items()}==F.expect(Z),'support-image')
    need(Y.SIDE.parent==F.TARGET.parent==WORK and a['observer']==str(Y.SIDE/'service_q3.py'),'binding')""")
s=replace(s,"    need(not set(os.environ)-S.ALLOWED_ENV and not os.environ['CUDA_VISIBLE_DEVICES'],'env')","    environment08(os.environ,oldS)")
s=replace(s,'        hold(stack,WORK)',"""        hold(stack,WORK)
        placed=Y.place(WORK,side)
        need(placed==a['side_candidate'],'side-readback')
        S,actual=Y.service(Y.SIDE,placed)
        need(actual==side and S.GUARD==oldS.GUARD and S.ALLOWED_ENV==oldS.ALLOWED_ENV,'guard')
        environment08(os.environ,S)
        placed2=F.place(Z,WORK,{k:soft['parent/'+k] for k in Z.BUNDLE},soft['outer.py'])
        actual2={k:v[1] for k,v in placed2.items()}
        need(actual2==a['support_candidate'],'support-readback')
        Z=F.fresh(actual['deploy_q2.py'],actual2)
        need(F.verify(Z,F.TARGET)==soft and S.DEPLOY==F.ZPIN and S.BILL==h(bill),'installed')
        for folder in (Y.SIDE,F.TARGET,ph):hold(stack,folder)
        K,J=parent('kit','kit_o.py'),parent('join','join2.py')
        need(set(priv)==set(K.slots(bill).values()),'slots')""")
s=replace(s,"install08(F,outer,rows=a['rows']","install08(F,outer,prior=prior,patch=patch,rows=a['rows']")
compile(s,'foreground08.py','exec')
fgpin=save(D/'foreground08.py',s.encode())
s=upd(q.get(q.W/'pack07h.py',pk).decode())
for x,y in [('D=HERE.parent','D=HERE.parents[5]'),('ordinary30a.json','image08.json'),('33ae51c3342e463395cd58f09188e155e08026135a3f29a9c1c7f3fe0a163672',mp),('1d9235a25cd5eafbe03de8a7eb0509073981c3613321c4c13b481c7e500d8ed8',joinpin),(fg,fgpin)]:s=replace(s,x,y)
compile(s,'pack08.py','exec')
ppin=save(D/'pack08.py',s.encode())
s=upd(q.get(q.W/'dispatch07h.ps1','c4d4659f2d5d6c4d6dac15f1c2b8b5e99171b424c4abf26035426b9f69b99b6e').decode())
s=replace(replace(s,pk,ppin),'$i -lt 12','$i -lt 17')
assert D.parents[17]/'preflight'==(T/old['bill'][0]).parent
dpin=save(D/'dispatch08.ps1',s.encode())
for n,pin in [('dispatch08.ps1',dpin),('pack08.py',ppin),('foreground08.py',fgpin),('image08.json',mp),('join08.py',joinpin)]:
    print(n,pin)
