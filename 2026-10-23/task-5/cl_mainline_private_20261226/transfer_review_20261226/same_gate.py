"""Read only named aggregate observations and frozen documentation. All units mm; exact printed decimal inputs. No RNG or model reads."""
import re,hashlib,sys,statistics,math,itertools
from decimal import Decimal as D,getcontext
from pathlib import Path
getcontext().prec=45
print(sys.version)
base=Path(__file__).resolve().parents[2]
pins={"zin":["cl_mainline_threeway_20261226/JUDGEMENT_CODEX_TRANSFER_SCALES_20261226.md","1965b59bbbd5c16a27c8a8ee4b96896e3f3786af9b00877c21b9c062884f278f"],"zcin":["cl_mainline_threeway_20261226/CLAIMS_JUDGEMENT_CODEX_TRANSFER_SCALES_20261226.txt","a6d7f8f34df100ad6e4b5f4743f242666fbdbf171d849f2b3f5e5a957bdd60a3"],"zt":["cl_mainline_private_20261226/transfer_scale_20261226/TRANSFER_SCALES_20261226_r2.md","679b391b16fd130e7abc50d8d7c89815bbc94dfb0f67ba6b3de3499be44cc1ae"],"zct":["cl_mainline_private_20261226/transfer_scale_20261226/CLAIMS_TRANSFER_SCALES_20261226_r2.txt","a7d2edc6fca4b8e468061d3f8ca688c15e6cfab50cc4c64d083f91fded47d96e"],"B":["cl_mainline_board_dense_20261222/codex_science_20261226/MAINLINE_BOARD_6_20261226_r6.md","3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258"],"zcb":["cl_mainline_board_dense_20261222/codex_science_20261226/CLAIMS_MAINLINE_BOARD_6_20261226_r6_3.txt","708b1dd7beb15ad03b035d755d69e21e66deec1878168d165816044996517657"],"dp1":["cl1329_keyan11/deep_1225/deliv/DELIV_DEEPEN_B1_20261225_r2.md","8697b91d81cda55430df8358894a3c4fd7c68e27e8fc25acf2460b8d3f284463"],"dpcode":["cl1329_keyan11/deep_1225/deep_02.py","72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2"],"b2a":["cl1329_keyan11/b2_1226/deliv/B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md","c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9"],"b2code":["cl1329_keyan11/b2_1226/b2_item4_03.py","890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30"],"Wsup":["cl_mainline_meeting_20261223/SUPPLEMENT.txt","78b4d9aa3ead0f26318004b6dd3fcd74462ce12932d9b00190f928410c0c7edc"],"R3":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md","e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd"],"WA":["cl428_womd_addendum04_freeze/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md","73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff"],"AB":["cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md","9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd"],"ust":["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/staged_r11.py","8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4"],"zchk":["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/check_records42.py","8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510"],"z298":["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/fit29/cl298_core.py","9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468"],"K":["cl_mainline_coord_resume_20261226/takeover/NOTE_COORD_STATIONARY_BEFORE_06_20261226.md","efaa0a8ba0c70e9f6579976e6a38313e9db6d0daddb8bba1923636a654dc9402"],"zp":["cl_mainline_threeway_20261226/PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md","ad1a6f1bdce08fda1571989c30d3696b421a069919ba28e2576dded7ec6ccc62"],"P":["cl_mainline_threeway_20261226/PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP01_READINGS.md","1a2bc207471e8770ec7ed02fbc65f43831d1e0473660b176b160ca8627ae7d82"],"uled":["cl_mainline_private_20261226/transfer_scale_20261226/records/ledger.txt","bf90621bb8766be212cb8b0477ae8a9a473987aed0ea3060e82146bf97296f63"]}
d={}
def test(label, actual, expected):
    print(label,'observed',actual,'expected',expected)
    if actual!=expected:raise ValueError(label)
for key,(p,h) in pins.items():
    b=(base/p).read_bytes()
    test('digest '+key,hashlib.sha256(b).hexdigest(),h)
    d[key]=b.decode('utf-8-sig').splitlines()
def lines(part,which):
    with (base/part).open(encoding='utf-8-sig') as f:
        val={i:s.rstrip() for i,s in enumerate(f,1) if i in which}
    test('selected lines '+part,len(val),len(which))
    return val
P=lines('cl1329_keyan11/deep_1225/l241/deep_read_02_call03.txt',{i for m in [569,763,957] for i in range(m,m+9)})
Q=lines('cl1329_keyan11/b2_1226/look_item4_03_done.txt',{103,104,105,106,114,115,116,117,210,227,228,235,238,245,248,252,254,255,256,258,260,261,263,305,345,346,353,356,363,366,370,372,373,374,376,378,379,381,425,475,476,483,486,493,496,500,502,503,504,506,508,546})
def digest_obs(k,v):
    orig='\n'.join('%d %s'%(i,v[i]) for i in sorted(v))
    print(k,'indexed LF canonical selection sha256',hashlib.sha256(orig.encode()).hexdigest())
digest_obs('batch1',P);digest_obs('batch2',Q)
def check_text(k,index,needle):
    test('token '+k+' '+str(index),needle in d[k][index-1],True)
for k,idx,token in [('dpcode',583,'if g[b] > 0 else None'),('dpcode',590,'0.0, 0.0, 0.0'),('dpcode',597,'gs[t][bd]'),('dpcode',860,'g / ht'),('b2code',156,'g.mean()'),('b2code',158,'np.maximum(g, 0.0).mean()'),('b2code',672,'pos_h = own'),('b2code',749,"p['G:' + k]"),('b2code',831,'SIM95=NA'),('z298',301,"TOT['Sdonor|F0']"),('zchk',77,"'Sdonor'"),('ust',194,'return head,{}'),('ust',199,'t[k]')]:
    check_text(k,idx,token)
def number(s,x):
    return D(s.split(' '+x+'=')[1].split()[0])
def band(s):return list(map(D,s.split(' A95=')[1].split()[0].split(',')))
def mean(v):
    w=list(v)
    return sum(w)/len(w)
n=5858
summ=[]
arm=[]
deltas=[]
for model,start,own,header,g,matched in [('AutoBot',763,4972,114,345,425),('Wayformer',957,3247,210,475,546),('NDPNet',569,3247,103,227,305)]:
    print('\n#',model)
    test('window support '+model, P[start],f'C_WINDOWS {model} valid=5858 of=5858 valid_repl={own}')
    test('same support & 3 seeds',Q[header].startswith(f'I4_CELL {model} gates=111 own={own} '),True)
    H=number(P[start+1],'separate_mean')
    rows={}
    for ell in range(start+2,start+8):
        q=P[ell];pair=q.split()[2]
        test('model '+pair,q.split()[1],model)
        i,j=map(int,pair.split('->'))
        h=number(q,'H_t_mean')
        f,t,p=[number(q,x+'_mean') for x in ['id','dp','pa']]
        rows[i,j]=h,f,t,p
        for x,y in zip(['id','dp','pa'],[f,t,p]):
            test(pair+' '+x+' ratio tolerance 1e-12',abs(y/h-number(q,x+'_ratio'))<D('1e-12'),True)
        print('direction',pair,'H I D P',*(str(x) for x in rows[i,j]),'D-I',t-f,'P-D',p-t,'P-I',p-f)
        deltas.append([t-f,p-t])
    test('all directed pairs',sorted(rows),list(itertools.permutations([6,7,8],2)))
    h,F,T,Pm=[mean(r[k] for r in rows.values()) for k in range(4)]
    test('target means H tolerance 1e-10',abs(H-h)<D('1e-10'),True)
    rat=[mean(r[k]/r[0] for r in rows.values()) for k in [1,2,3]]
    for key,a in zip(['id','dp','pa'],rat):
        test('ratio '+key,abs(a-number(P[start+8],key+'_ratio_mean'))<D('1e-12'),True)
    print('mean amounts H id dp pa',H,F,T,Pm)
    print('ratios mean over six',*rat)
    print('D-I,P-D,P-I,(P-I)/(H-I),(D-I)/2',(T-F),(Pm-T),(Pm-F),(Pm-F)/(H-F),(T-F)/2)
    print('minimum steps',min(t-f for h,f,t,p in rows.values()),min(p-t for h,f,t,p in rows.values()))
    print('all positive steps',sum(t>f for h,f,t,p in rows.values()),sum(p>t for h,f,t,p in rows.values()))
    print('min/max ID',min(r[1] for r in rows.values()),max(r[1] for r in rows.values()))
    U,V=number(Q[g+31],'r1m'),number(Q[g+33],'r1fl')
    test('V raw vs 1, tol 1e-12',abs(V-number(Q[g+27],'rm1'))<D('1e-12'),True)
    print('uniform U',U,band(Q[g+31]),'V',V,'F-U',F-U,'F-V',F-V,'general gap upper',F-U+V)
    print('even across three chosen target sources, worst F minus U and V',*[mean(min(rows[i,j][1] for i in [6,7,8] if i!=j) for j in [6,7,8])-x for x in [U,V]])
    print('V3,V7',number(Q[g+28],'rm3'),number(Q[g+29],'rm7'))
    if model!='Wayformer':
        misses=[own-int(number(Q[header+r],'winners')) for r in [1,2,3]]
        k=sum(misses)
        print('missing by seed, total and share in source on all windows',misses,k,D(k)/(3*n))
        print('mean omitted target uniform change required for gap 0.1 and 1',D(3*n)/k/10,D(3*n)/k)
        if k==1:
            print('1 miss exact worst loss/gain range gap lower, upper',F-(U+V)/2,F-U+V/2)
            r=[(rows[7,6][1]+rows[8,6][1])/2,rows[8,7][1],rows[7,8][1]]
            test('07 08 never abstain on nonempty menus',misses[1:],[0,0])
            print('secondary, full gate sources, targets equal 06,07,08',*r,'mean',mean(r),'exact excess over same mask uniform',mean(r)-U)
    for r,x in [(g,'S|F0'),(g+1,'Sdonor|F0'),(g+8,'N6|F0'),(g+11,'CG|F0')]:
        test('arm '+x,Q[r].startswith('I4_ARM '+model+' all '+x+' '),True)
    A,B,C,E=[number(Q[r],'inc_vs_cal') for r in [g,g+1,g+8,g+11]]
    for idx,col,y in [(g+18,'N6|F0',C),(g+21,'CG|F0',E),(g+25,'Sdonor|F0',B)]:
        test('pair '+col,Q[idx].startswith('I4_SMINUS '+model+' all '+col+' '),True)
        z=number(Q[idx],'diff')
        test('increment diff tolerance 1e-10',abs(A-y-z)<D('1e-10'),True)
        print('S minus',col,z,band(Q[idx]))
    print('S,donor,CG,N6 v C & CG/S; CG-donor, N6-donor',A,B,E,C,E/A,E-B,C-B)
    print('own donor',number(Q[matched],'diff'),band(Q[matched]))
    test('support scaling tolerance 1e-10',abs(number(Q[matched],'diff')*own/n-(A-B))<D('1e-10'),True)
    arm.append((A-B,band(Q[g+25])[0],band(Q[g+25])[1]))
    summ.append((F,U,V,T,Pm))
print('directions',len(deltas),'counts for strictly positive D-I P-D both',sum(a>0 for a,b in deltas),sum(b>0 for a,b in deltas),sum(min(a,b)>0 for a,b in deltas))
print('F T P ranges across 3',*[max(row[j] for row in summ)-min(row[j] for row in summ) for j in [0,3,4]])
print('min of three point estimates and min of three marginal lower endpoints',min(a[0] for a in arm),min(a[1] for a in arm))
print('Gaussian approximation only')
for i,j in [(379,378),(381,378),(260,261)]:
    def io(k):
        val=Q[k].split()[3].split('=')[1]
        return float(val),list(map(float,band(Q[k])))
    a,(l,r)=io(i);b,(ll,rr)=io(j)
    z=statistics.NormalDist().inv_cdf(.975)
    print('normal lower z by sum of width-SE only',i,j,(a-b)*2*z/(r-l+rr-ll))
a,l,r=map(float,arm[-1])
z=statistics.NormalDist().inv_cdf(1-.05/6)
s=(r-l)/(2*statistics.NormalDist().inv_cdf(.975))
print('NDP three Bonferroni normal proxy only',a-z*s,a+z*s)
p=D('.1');k=900;loss=D('.12')
h=1-(1-p)**k
all3=1-(1-p**3)**k
pair_only=1-all3-(1-(3*p**2-2*p**3))**k
common=all3+pair_only*(2-loss)/3
u=p-loss*(1-p)
print('iid synthetic expected H,U,F,V,C,C/H,3C-2H,3V',h,u,h*u,p,common,common/h,3*common-2*h,3*p)
print('RESULT: PASS')