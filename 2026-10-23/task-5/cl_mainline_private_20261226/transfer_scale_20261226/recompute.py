"""WOMD, displayed cells only. No connection or evaluation records. Standard library."""
from pathlib import Path
from hashlib import sha256
import re,statistics,sys,ast
from decimal import Decimal as D
print(sys.version)
root=Path(__file__).resolve().parents[2]
refs={"B":["cl_mainline_board_dense_20261222/codex_science_20261226/MAINLINE_BOARD_6_20261226_r6.md","3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258"],"b2a":["cl1329_keyan11/b2_1226/deliv/B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md","c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9"],"dp1":["cl1329_keyan11/deep_1225/deliv/DELIV_DEEPEN_B1_20261225_r2.md","8697b91d81cda55430df8358894a3c4fd7c68e27e8fc25acf2460b8d3f284463"],"u2cross":["cl1329_keyan11/b2_1226/deliv/B2_BATCH1_NULL_SEC2_ANSWERS_20261226.md","b37f7d35c815eee92b291cdba9d053735224c3f2de0f3fe47ba6fa5ab6282dd1"],"r259":["cl259_direction_prior_selection_controls/REPORT_CL259.md","0704f6c6d00fc6920986f97abd2e89a294503786270033a348566a30b95cfb37"],"mpr2":["cl_mainline_private_20261226/menu_signal_20261226/TRANSFER_AND_SIGNAL_20261226_r2.md","a87da40e0fc53e39b5433391e8dcd1cbb7848c392942d2c6fa8de8afeb546ac4"],"u2new":["cl_mainline_threeway_20261226/JUDGEMENT_CODEX_TRANSFER_AND_SIGNAL_20261226.md","f711bb574d2b102bb47cdcdf3430b850da7c5d06d8b5de0630353606306fc529"]}
def check(n,v,e):
    print('check',n,'observed',v,'expected',e)
    if v!=e:raise ValueError(n)
raw={}
for k,(f,h) in refs.items():
    b=(root/f).read_bytes()
    check(k,sha256(b).hexdigest(),h)
    raw[k]=b.decode('utf-8-sig').replace('−','-').replace('，',',').splitlines()
def cols(k,i):return [a.strip() for a in raw[k][i-1].strip().strip('|').split('|')]
def vals(s):
    return [D(x) for x in re.findall(r'[+-]?\d+(?:\.\d+)?',s)]
def avg(a):
    a=list(a)
    return sum(a)/len(a)
def report(title,*seq):
    print(title,*(v if isinstance(v,str) else ('%.7f'%v) for v in seq))
def table(k,i,x):
    return [vals(a) for a in cols(k,i)[x:]]
def armlabel(m,n,k):
    check(m+' arm '+str(n),cols('b2a',n)[0],k)
def run(m,n,upper,a,b,one,winner,same,nu,claim):
    print('\nMODEL',m)
    top=cols('dp1',upper)
    check('name',top[0],m)
    check('support',top[1],f'5858（{nu}）')
    c,Hprint=map(D,top[2:4])
    M={}
    for l in range(n,n+6):
        rr=cols('dp1',l)
        s,t=map(int,re.findall(r'\d+',rr[1]))
        check('source',rr[0],m)
        check('diagonal '+str(t),D(rr[2]),M.get((t,t),D(rr[2])))
        M[t,t]=D(rr[2])
        M[s,t]=vals(rr[3])[0]
    nums=(6,7,8)
    check('full',len(M),9)
    H=avg(M[i,i] for i in nums)
    F=avg(M[i,j] for i,j in M if i!=j)
    T=avg(M[i,j]/M[j,j] for i,j in M if i!=j)
    R=(H+2*F)/3
    Q=max(avg(M[i,j] for j in nums) for i in nums)
    check('diagonal versus H table abs under .0011',abs(H-Hprint)<D('.0011'),True)
    check('retention rounded',abs(T-D(top[6]))<D('.0006'),True)
    check('joint >=Q incl source >=R >=F and <=H',H>=c>=Q>=R>=F,True)
    report('H from M | F | T | F/H | C | C/H | R | Q | C-Q',H,F,T,F/H,c,c/H,R,Q,c-Q)
    report('H-C | H-F | H-R | (H-C)/(H-F) | (H-C)/(H-R)',H-c,H-F,H-R,(H-c)/(H-F),(H-c)/(H-R))
    oo=cols('b2a',one)
    check('one action '+m,oo[:2],[m,'全部 5,858 窗'])
    v,l,u=vals(oo[2])[:3]
    U=vals(oo[6])[0]
    cyc=[avg(M[i,j] for i,j in zip(nums,order)) for order in ((7,8,6),(8,6,7))]
    low=avg(min(M[i,j] for i in nums if i!=j) for j in nums)
    report('U | V | F-V | worst rounding F-V | F-U+V | F/V | F-V/H as (F-V)/H',U,v,F-v,F-v-D('.001'),F-U+v,F/v,(F-v)/H)
    report('cycles 1,2 | min cycle -V | worst rounding | worst independently fixed sources - V',*cyc,min(cyc)-v,min(cyc)-v-D('.001'),low-v)
    report('one-source choice F_ij varying target min, mean, max',min(M[i,j] for i,j in M if i!=j),F,max(M[i,j] for i,j in M if i!=j))
    armlabel(m,a,'S')
    armlabel(m,a+1,'Sdonor')
    armlabel(m,a+8,'N6')
    armlabel(m,a+11,'CG(F0)')
    dd=table('b2a',a+1,1)
    n6=table('b2a',a+8,1)
    cg=table('b2a',a+11,1)
    x=table('B',b,1)
    base=cols('B',b)
    check('exact model',base[0],m+' WOMD')
    w4,w2,w1=x[1],x[2],x[3]
    check('W2 point & A95 from two publications',n6[2][:3],w2)
    gap,gl,gu=dd[2][:3]
    check('memo donor gap point and band',vals(cols('u2new',claim)[1])[:3],[gap,gl,gu])
    check('same denominator scaling printed points abs under .0011',abs(gap-dd[3][0]*nu/5858)<D('.0011'),True)
    check('S-donor versus rounded native arm means tolerance .0016',abs(table('b2a',a,1)[0][0]-dd[0][0]-gap)<D('.0016'),True)
    report('S minus donor all & A95 and own & A95',*dd[2][:3],*dd[3][:3])
    report('S minus CG, A95, SIM95',*cg[2][:5])
    report('S minus N6, A95, SIM95',*n6[2][:5])
    report('W1 | W4 | donor vs C | CG vs C | CG minus donor | N6 minus donor | CG/W1 | donor/W1 | CG minus half W1',w1[0],w4[0],w1[0]-gap,w1[0]-cg[2][0],gap-cg[2][0],gap-w2[0],1-cg[2][0]/w1[0],1-gap/w1[0],w1[0]/2-cg[2][0])
    report('endpoint projection (NOT original band) donor vs C | N6 vs donor | CG vs donor | CG minus half W1',w1[1]-gu,w1[2]-gl,gl-w2[2],gu-w2[1],gl-cg[2][2],gu-cg[2][1],w1[1]/2-cg[2][2],w1[2]/2-cg[2][1])
    if winner:
        q=table('b2a',winner,2)
        sel,fix,menu=(a[:3] for a in q[:3])
        report('native selected,V,sel-V,fix-V,sel-menu,fix-menu,sel-fix',sel[0],v,sel[0]-v,fix[0]-v,sel[0]-menu[0],fix[0]-menu[0],sel[0]-fix[0])
        report('endpoints sel minus V | fix minus V | S picked vs native fixed-out',sel[1]-u,sel[2]-l,fix[1]-u,fix[2]-l,sel[1]-fix[2],sel[2]-fix[1])
        r=table('b2a',same,2)
        report('changed mode share of H | same-mode reopt retained AT LEAST using rounded-down arithmetic',r[0][0]/Hprint,(r[1][0]-D('.0005'))/(Hprint+D('.0005')))
run('AutoBot',138,127,77,26,145,134,166,4972,64)
run('Wayformer',144,128,95,27,147,0,0,3247,65)
run('NDPNet',132,126,59,29,143,132,164,3247,63)
print('\nTUNING')
v=[]
for i in range(204,219):
    z=cols('b2a',i)
    s,g=z[2].split(',')
    t,h=z[6].split(',')
    v.append((s==t,g==h))
print('S / Sdonor AB 15 folds equal displayed scale, equal displayed gate, equal both',sum(a for a,b in v),sum(b for a,b in v),sum(a and b for a,b in v))
print('cross-model six directional mean on different pair intersections',avg(D(cols('u2cross',i)[2].split('（')[0]) for i in range(113,119)))
print('AB nuPlan dev S minus borrowed, nominal daily point and limits',cols('r259',28)[2])
print('H, F, Q, Q/H, T, F/H from shown developer matrix')
M=[[D(x) for x in cols('mpr2',i)[1:4]] for i in range(61,64)]
H=avg(M[i][i] for i in range(3))
F=avg(x for i,row in enumerate(M) for j,x in enumerate(row) if i!=j)
Q=max(map(avg,M))
report('dev rounded',H,F,Q,Q/H,avg(x/M[j][j] for i,row in enumerate(M) for j,x in enumerate(row) if i!=j),F/H)
print('RESULT: PASS')