"""Internal numerical audit of explicitly delivered aggregate tables only.
Run python -IB -X utf8 recheck26.py. No station, private data, simulation or resampling.
"""
import hashlib, json, re, statistics, subprocess, sys
from pathlib import Path
base=Path(__file__).resolve().parents[1]
pins={1902: ('cl_mainline_board_dense_20261222\\REVIEW.txt', 'dfc373ea50c0421697143503dce0f3c30aeee4fa0d0672d3f414fa4917dc8038'), 1903: ('cl_mainline_board_dense_20261222\\review.py', '0a46fa03cf205649efd53eb8adeb0ffc4a21406406e62f80ddcd93cd4f27d7d2'), 1904: ('cl_mainline_operations_20261222\\records\\dense_board_ii_delivery01.txt', '57abf597f9f1a5279c031cda757ee4c11dfaa71e11b14906c9ea18d57dfd5a57'), 1931: ('cl_mainline_operations_20261222\\dense_board_ii_20261222\\DENSE_WOMD_SCIENCE.json', '1754e1062ab38d88ee5ecc8231d4048ce2d3c958fe20106612a0157b9df1fabe'), 1945: ('cl1329_keyan11\\prow_1225\\MAINLINE_NDP_T1_PRIMARY_ROWS_20261225.md', '7f2a4848d2bffa696e91ba43167468a1192e5affff22258a1a8731a0e4991e42'), 1942: ('cl1329_keyan11\\deep_1225\\deliv\\DELIV_DEEPEN_B1_20261225_r2.md', '8697b91d81cda55430df8358894a3c4fd7c68e27e8fc25acf2460b8d3f284463'), 1944: ('cl1329_keyan11\\ruler_1225\\deliv\\MAINLINE_RULER_SHEET_20261225_r3.md', 'a494ab8112ef2bd7df71f3528368a0cc2938c568940d30f136936e9ed0256b1c'), 1957: ('cl1329_keyan11\\deep_1225\\sec4\\deliv\\DELIV_SEC4_20261226_r4.md', 'd89388875b31763a09f91fcb7fbbe91cd49a1a4342097dab4fbf200faef2e013'), 734: ('cl_mainline_five_models_20261222\\COMPARE.txt', '53cfaa19494edb67897d4a04b54845b6a3676dbe24a718d750f6ae66ec6d61fc'), 736: ('cl_mainline_five_models_20261222\\ELIGIBLE.txt', 'b834000b88048e9aed55f984b0d5fc7d8fb52709b3ea88a02e20ed3e630b2bb3'), 754: ('cl_mainline_difficulty_20261222\\COMPARISONS.txt', '9227ea786e783b0a98e618120ecd7cdfe375b39c17c0da194ce7ef054db5c28c')}
def path(n):
    p,s=pins[n]
    p=base/p
    assert hashlib.sha256(p.read_bytes()).hexdigest()==s,n
    return p
def lines(n):return path(n).read_text(encoding='utf-8-sig').splitlines()
def cols(n,i):return [x.strip() for x in lines(n)[i-1].strip('|').split('|')]
def log(*a):print(*(format(x,'.9f') if isinstance(x,float) else x for x in a))
def eq(a,b):assert abs(a-b)<1e-10,(a,b)
for i in pins:path(i)
replay=subprocess.check_output([sys.executable,'-IB','-X','utf8',str(path(1903))]).decode('utf-8').splitlines()
assert replay==lines(1902)
log('Pins OK. Reproduction of REVIEW.txt exactly equal by line.', replay[-1])
keys=('20261006','20261007','20261008','joint')
W={k:{} for k in keys}
for i in range(76,108):
    k,h,x,l,u,b,t,status,d,src=cols(1945,i)
    assert l and float(l)<=float(x)<=float(u) and b=='0' and status=='available'
    assert h not in W[k]
    if k=='joint':
        assert abs(float(d)-2.4649374477877397)<1e-12
        if h in ('W4','W2','W1','W3'):assert t==dict(W4='D',W2='C',W1='C',W3='D')[h]
    W[k][h]=float(x)
def check(table,model):
    for k,z in table.items():
        assert len(z)==8
        eq(z['W4'],z['N6_S0']-z['B'])
        eq(z['W1'],z['S_S0']-z['B'])
        eq(z['W2'],z['S_S0']-z['N6_S0'])
        eq(z['W2']+z['W4'],z['W1'])
        eq(z['B_minus_W3'],z['B']-z['W3'])
        if k=='joint':
            for h in z:eq(z[h],statistics.mean(table[j][h] for j in keys[:3]))
        log(model,k,'W4 W2 W1 N-train S-train',*(z[h] for h in ('W4','W2','W1')),z['N6_S0']-z['W3'],z['S_S0']-z['W3'])
check(W,'NDP')
q=json.loads(path(1931).read_text('utf-8-sig'))
r=q['primary']['rows']
D={k:{v[7]:v[8] for label,v in r[8*i:8*i+8]} for i,k in enumerate(keys)}
check(D,'Dense')
ar=q['groups']['arms']
for k,m0 in zip(keys,q['supplement']['rows']):
    m=dict(zip(q['supplement']['fields'],m0))
    X,Y=D[k]['W1'],D[k]['W4']
    a=m['D_A_mm'];u=m['u_off_mm'];v=m['v_off_mm']
    eq(X-Y,a+v-u)
    yplus=Y+m['h_N_mm']; xplus=X+m['h_S_mm']
    best=yplus+m['p_mm']
    eq(best,xplus+m['cost_improve_mm'])
    cf=ar[k]['C|F0']['point']; cg=ar[k]['CG|F0']['point']
    n=sum(d['point']>X for t,d in ar[k].items() if t not in ('M2','Sdonor|F0','S|F0'))
    assert a+v<0 and best<cf<cg
    log('Dense',k,'fallback_low high maxCNS C-max CG-max S-CG direct_beating_S',a-u,a+v,best,cf-best,cg-best,X-cg,n)
    if k=='joint':
        z=m['T_off_mm']/(m['T_off_mm']+m['absY_A_mm'])
        log('Dense joint T_off/GY and 0.5 abstain all/eligible',z,(1-9270/17574)/2,(1-9270/9741)/2)
        assert z<(1-9270/9741)/2
for model,start in (('NDP',130),('AutoBot',136)):
    counts=[int(cols(1957,i)[3].split('（')[0]) for i in range(start,start+6)]
    ns=sum(counts[::2])
    ni=sum(min(a,b)for a,b in zip(counts[::2],counts[1::2]))
    log(model,'S I_max U_min U_min/S',ns,ni,ns-ni,(ns-ni)/ns)
comp=cols(1942,163)
assert 'CG(F0)' in comp[0]
for j,(model,size,w2) in enumerate([('NDP',3247,W['joint']['W2']),('AutoBot',4972,float(re.findall(r'-?\d+\.\d+',lines(1902)[82])[2])),('Wayformer',3247,float(re.findall(r'-?\d+\.\d+',lines(1902)[85])[2])),('Dense',3247,D['joint']['W2'])]):
    scg=float(comp[1+j].split()[0]) if j<3 else D['joint']['W1']-ar['joint']['CG|F0']['point']
    log('Point only, all to eligible',model,'W2 S-CG',w2,w2*5858/size,scg,scg*5858/size)
log('PASS only for stated sources, point identities, counts and bounds. No new intervals.')
