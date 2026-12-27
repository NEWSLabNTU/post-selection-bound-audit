"""Reconcile published aggregate contrasts. Run with python -IB -X utf8 check_board.py."""
from pathlib import Path
import hashlib, json, math
base = Path(__file__).resolve().parent.parent
files = {258: ('cl999_heldout_protected_build_prep\\exec_glue\\cl999h\\summaries\\registered\\difficulty.json', 'be286a704b1f18e1a7337bb55afcfea8e9fc3345d62febe6d05ba3bf830de6cc'), 605: ('cl989_keyan3_dispatch_womd_open_readings\\exec\\READINGS.json', '1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6'), 606: ('cl_mainline_next_after1328_20261218\\WF_SUMMARY_ONLY.txt', '75deda6498d5c7d62c7941f14b6a9633f0481aed856e5adc1e4e5b51bab86964'), 607: ('cl999_heldout_protected_build_prep\\exec_glue\\cl999h\\summaries\\registered\\contrasts_theta.json.indexed', 'bfbb88ccc73c875710ef6eec1da6f3c554b1417180c54793c687f67f1f77b6ce'), 609: ('cl1324_keyan10\\AUTOBOT_MAIN.tsv', '748e54c6f6055651ea37b327bb23aab696728bb72f7d14184796404aabe4e090'), 610: ('cl1323_keyan10\\AUTOBOT_WOMD.tsv', '4e160f8749c6b2256e95cef9e564c40af141e7ce924a844f55e01669d3372701'), 612: ('cl131_post_seed2_tools\\phase_b\\ssh_log\\10200_10.4.42.241\\stdout.txt', 'd1c7204221701ca54e766b1e4648907a2783a023b7ba6103a7bb3f78da09bfdf')}
def txt(i):
    name, h = files[i]
    b = (base/name).read_bytes()
    assert hashlib.sha256(b).hexdigest()==h
    return b.decode('utf-8-sig')
def eq(x,y):
    assert abs(x-y)<1.e-8,(x,y)
def fmt(*vals):
    return ' '.join(f'{x:.6f}' for x in vals)
def tsv(i):
    return [x.split('\t') for x in txt(i).splitlines()[1:]]
ab=json.loads(txt(605))
wf=json.loads(txt(606).splitlines()[2].split(' ',3)[3])
held=json.loads(txt(607))['tables']
q=json.loads(txt(612))
aw,an=[{r[2]:float(r[3]) for r in tsv(609) if r[1]==k and r[3]} for k in ('pool','average')]
wp={dict(B_minus_W3='B-W3',N6_S0='B+W4',S_S0='B+W1').get(r[4],r[4]):r[5] for r in wf['core'] if len(r[3])==3}
for key in ('W1','W2','W3','W4'):eq(aw[key],ab['endpoints'][key]['point'])
for key,alt in [('W4','N6-C-med'),('W2','S-N6'),('W1','S-C-med')]:eq(an[key],held[alt]['average']['point'])
supp=q['supplement']
tab=supp['gain21_tables']
print('All means in mm. V=W1, U=W4. Ratios as fractions.')
for name,r,g in [('AB-W',aw,list(map(float,tsv(610)[-1][3:]))),('WF-W',wp,wf['W2_side_mm'][-1][3:]+wf['gain_appendix_mm'][-1][3:]),('AB-H',an,tab['W2_side_mm'][-1][3:]+tab['gain_appendix_mm'][-1][3:])]:
    B,V,U,D=(r[i] for i in ('B','W1','W4','W2'))
    eq(V,U+D);eq(B+V,r['B+W1']);eq(B+U,r['B+W4'])
    w,a,b,hs,hn,p,m,ca,cb,R=g
    P,N=p+m,ca+cb
    for x,y in [(w,D),(P-N,D),(a+b,D),(a,p-ca),(b,m-cb),(b,hn-hs),(R,D-hn)]:eq(x,y)
    Ls,Ln=V+2*hs,U+2*hn
    print(name,'B W4 W2 W1 N6total Stotal ratios',fmt(B,U,D,V,U+B,V+B,U/V,(U+B)/(V+B)))
    print('a b hS hN P N R LS LN Qs Qn Qd ratioTerm amountTerm',fmt(a,b,hs,hn,P,N,R,Ls,Ln,(V+hs)/Ls,(U+hn)/Ln,P/(P+N),(V/Ls-U/Ln)*(Ls+Ln)/2,(V/Ls+U/Ln)*(Ls-Ln)/2))
    if 'W3' in r:
        h=B-r['W3'];eq(h,r['B-W3'])
        print('B-W3 N6_train S_train',fmt(h,U+h,V+h))
    if name=='AB-H':
        caa=supp['contribution_mm']['average']
        da,o,z=[caa[i] for i in ('D_A','off_signed','T_off')]
        eq(da+o,D)
        ba=b-(z+o)/2
        print('DA off u v aA bA W2+u Z1 Z2 Jx1 Jx2',fmt(da,o,(z-o)/2,(z+o)/2,a+(z-o)/2,ba,D+(z-o)/2,V-da/2,V-D/2,D/2-ba,da/2-ba))
        for k in [2,3,5]:
            l,r0=[q['mm'][f'S_{k}-'+v] for v in ['N6','S']]
            x,y=l['average'],r0['average']
            eq(x['point']-y['point'],D)
            assert (k in q['positive_k'])==(x['point']>=q['delta_mm'] and min(x['day'][0],x['cluster'][0])>0)
            print('k',k,'vs N6, vs S; point day cluster',fmt(*[v for u in [x,y] for v in [u['point'],*u['day'],*u['cluster']]]),'threshold margin',fmt(x['point']-q['delta_mm']))
        print('vs S negative count',sum(c[s]['point']<0 for k,c in q['mm'].items() if k.endswith('-S') for s in c if s!='average'))
for key,items in held.items():
    m=items['average']
    print(key,fmt(m['point'],*[m[k][c] for k in ['day','cluster'] for c in ['low','high']]))
for k in ['S','N6']:
    f=lambda name:held[k+'-'+name]['average']['point']
    eq(f('W-'+k+'-system')-f('W-'+k+'-recording'),f('allocation'))
    print(k,'W vs C',fmt(f('C-med')-f('W-'+k+'-system'),f('C-med')-f('W-'+k+'-recording')))
data=json.loads(txt(258))
for split in ['P_diff','actual_J']:
    exceed=set()
    up=[0,0,0,0]
    for seed in ("20261006","20261007","20261008"):
        grid=data[split][seed]
        assert len(grid['cells'])==15
        assert sum(z['counts']['windows'] for z in grid['cells'].values())==4081
        for i in range(1,6):
            rows=[]
            for j,b in enumerate(['1-26','27-52','>=53']):
                z=grid['cells'][f'Q{i}|L'+('' if j==2 else '=')+b]
                def v(k):
                    r=z[k].get('day_equal',z[k])
                    for u in ['windows','days','recordings']:eq(r[u],z['counts'][u])
                    return r['value']
                J,H,B,U,D,T=[v(k) for k in ['J_native','H_native','C-med - S0','N6 - C-med','S - N6','S_rate']]
                rows.append((H/J,H,T,D))
                for arm,gain in [('N6',B+U),('S',B+U+D)]:
                    if gain>H:
                        exceed.add((seed,i,j))
                        print(split,seed,i,b,arm,'J H B U D total excess',fmt(J,H,B,U,D,gain,gain-H))
            for m,(x,y,z0) in enumerate(zip(*rows)):up[m]+=int(x<y<z0)
    print(split,'distinct cells beyond H',len(exceed),'increasing H/J H Srate W2',up)
print('Reconciled. No resampling or new endpoint.')
