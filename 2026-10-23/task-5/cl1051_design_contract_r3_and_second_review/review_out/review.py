from intake import *
from decimal import Decimal
from fractions import Fraction as F
from itertools import zip_longest
src={k:p for k,p in f.items() if int(k[1:])<=16}
src.update(DIS=d.relative_to(Path.cwd()),M=f['C04'],R=f['C05'],D=f['C15'],A=f['C18'])
for k in ('DIS','M','R','D','C07'):
    p=src[k]
    rc=p.with_name('CLAIMS_'+p.stem+'.txt')
    src['receipt'+k]=rc
    check(k+' gate','RESULT: PASS',lines(rc)[-1])
    check(k+' receipt',lines(rc)[1].split()[-1],sha(p))
for k,n,t,old,digest,want in [
 ('M','C08','C11','WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md','e914be0656e8ae70d225c8424dfc956b211d4d32b2e60fea8ec0d65b741c7d1c',[7,11,61,71,73,84,101,102,103,104,107]),
 ('R','C09','C13','R1_READER_SPEC_CANDIDATE_CL1043.md','42d864987074835096c6865ea9764568376f9ce66a061db80035045d71a8e189',[9,11,12,13])]:
    p=src[k]
    prev=src['old'+k]=p.with_name(old)
    check(k+' baseline',digest,sha(prev))
    check(k+' headers',['--- '+old,'+++ '+p.name],lines(f[n])[:2])
    def body(x):
        ll=lines(x)
        return [re.sub(r'\[[CN]\d+\]','',s) for s in ll[:ll.index(chr(96)*3+'claims')]]
    dif=[]
    for i,(v,u) in enumerate(zip_longest(body(prev),body(p)),1):
        if v!=u:
            print(k,i,'before',v,'after',u)
            dif.append(i)
    check(k+' changed',want,dif)
    check(k+' vs CL1050',[int(s.split()[1]) for s in lines(f[t]) if re.match(r'^LINE \d+ DIFFERS',s)],dif)
    check(k+' C449 locations',[84,103,104] if k=='M' else [12],[i for i,s in enumerate(lines(p),1) if '[C449]' in s])
mc={s.split(' | ')[0]:s.split(' | ') for s in lines(src['M']) if re.match(r'^C\d+ \| ',s)}
for k in ('C320','C327','C328'):
    _,_,fn,i,pat,val,*_=mc[k]
    s=lines(Path(fn[3:]))[int(i)-1]
    print(k,fn,i,s)
    check(k,[Decimal(val)],list(map(Decimal,re.findall(pat,s))))
for k in ('57','58','210','217','219','220','450','458'):
    src['B'+k]=Path(mc['C'+k][2][3:])
w=Path('cl436_womd_reader_implementation')
for k in ('readings','arms','scoring','items18','step1a'):
    src[k]=w/'code/womdr'/(k+'.py')
g=w/'s12/stage/dev33/governing/projection_sign'
src['P']=g/'ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md'
src['H']=g/'SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md'
for k in ('SCIENTIFIC_SOURCES','CONSULTATION_DECISIONS'):
    src[k]=Path('cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/analysis_spec')/(k+'.md')
ranges={'DIS':'9-56','C01':'8-46','C02':'5','C06':'24-64','C07':'11-15','C10':'16-54','C16':'9-25',
'M':'1-11 45-120 305-316','R':'1-16','D':'9-106','A':'209-217 218-234 238-255 262-270 280-301 390-400 405-411 413-423 429-460 463-485 529 553 557-559 564 574',
'B57':'5-19','B58':'5-19','B210':'9-36','B217':'92','B219':'40-46','B220':'5-18','B450':'16 42','B458':'60-66 87-90 111 128-148',
'readings':'172-182 331-335','arms':'122-133','scoring':'68-73','items18':'187 228','step1a':'140 159 196',
'P':'72 76 82 86-90 123-126 132 144-148 190','H':'37-40 138 142 154','SCIENTIFIC_SOURCES':'19 21','CONSULTATION_DECISIONS':'10'}
for k,p in src.items():
    print('SRC',k,p)
    print('DIGEST',k,sha(p))
    if k not in ranges: continue
    ll=lines(p)
    print('TEXT expected governing or candidate clauses for human comparison',k,ranges[k],'observed below')
    for rg in ranges[k].split():
        a,*b=map(int,rg.split('-'))
        for i in range(a,min((b or [a])[0],len(ll))+1):
            if ll[i-1].strip(): print('REF',k+':'+str(i),ll[i-1])
# Independent toy examples. No imports from candidate code.
def probe(k,yes,no,fn,a,b):
    check(k+' control '+str(a),yes,fn(*a))
    check(k+' contrast '+str(b),no,fn(*b))
probe('A T3',True,False,lambda rc,mask,passer:rc==3 and mask==4095 and passer,(3,4095,True),(3,2047,True))
probe('A T4 default',True,False,lambda ok,slots:ok and bool(slots),(True,1),(False,1))
probe('A Step1a','dependency NA','stop',lambda whole:'dependency NA' if whole else 'stop',(True,),(False,))
probe('B CV',True,False,lambda u:u<0,(-1,),(0,))
def state(l,d,u):
    if None in (l,d,u):return 'NA'
    if l>0:return 'A' if d>=10 else ('B' if u>=10 else 'C')
    return 'D-' if u<0 else ('D' if u<10 else 'E')
for x,y,a,b in [('A','B',(1,10,10),(1,9,10)),('B','C',(1,8,10),(1,8,9)),('D','D-',(-3,-2,0),(-3,-2,-1)),('E','NA',(0,2,10),(0,2,None)),('A','C',(1,10,9),(1,8,9))]:
    probe('B W',x,y,state,a,b)
def search(*z):
    if None in z:return 'NA'
    hi=[all(l>50 for l,u in z[i:i+3]) for i in [0,3]]
    return ('both' if all(hi) else 'N1' if hi[0] else 'N1b' if hi[1] else 'low' if all(u<=20 for l,u in z) else 'other')
hi=(51,70)
lo=(0,20)
probe('B search','both','N1b',search,[hi]*6,[(50,70)]+[hi]*5)
probe('B search','N1','NA',search,[hi]*3+[lo]*3,[hi]*3+[lo]*2+[None])
probe('B search','low','other',search,[lo]*6,[lo]*5+[(0,21)])
def retest(ok,*z):
    if not ok:return 'stop'
    if any(b and b[1]<0 for b in z):return 2
    if None in z:return 'NA'
    if min(l for l,u in z)>=80:return 3
    if min(l for l,u in z)>=50:return 4
    return 5 if all(l<=0<=u<=20 for l,u in z) else 6
neg=[(-2,-1),None]+[lo]*4
probe('B retest',2,'stop',retest,[True]+neg,[False]+neg)
probe('B retest',2,'NA',retest,[True]+neg,[True,(-2,0)]+neg[1:])
for a,b,y,z in [(80,79,3,4),(50,49,4,6),(0,1,5,6)]:
    u=90 if a else 20
    probe('B retest',y,z,retest,[True]+[(a,u)]*6,[True,(b,u)]+[(a,u)]*5)
probe('B L',True,False,lambda pool:(F(15,20) if pool else (F(5,5)+F(10,15))/2)>=F(4,5),(False,),(True,))
probe('B K31',True,False,lambda cut:1022<cut,(31*33,),(31*32,))
probe('B keys',True,False,lambda order:list(order)==[1,2] and sum(order)==3,([1,2],),([2,1],))
def orient(swap,sign):
    c,n,s=0,4,1
    if swap:n,s=s,n
    triple=(sign*(n-c),sign*(s-n),sign*(s-c))
    print('triple',triple,'identity',sum(triple[:2])==triple[2])
    return triple==(4,-3,1)
probe('C signed arms',True,False,orient,(False,1),(True,1))
probe('C signed arms',True,False,orient,(False,1),(False,-1))
print('END text and synthetic comparisons')
