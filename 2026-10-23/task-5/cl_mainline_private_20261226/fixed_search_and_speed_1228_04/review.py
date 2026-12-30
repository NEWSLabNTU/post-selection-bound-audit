from pathlib import Path
from hashlib import sha256
import sys,math,re
import numpy as np
import scipy
print('python -B -u; Python',sys.version,'numpy',np.__version__,'scipy',scipy.__version__,'no RNG')
src=[["cl1329_keyan11\\b2_1226\\deliv\\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md","c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9"],["cl1329_keyan11\\b2_1226\\b2_item4_03.py","890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30"],["cl1329_keyan11\\b2_1226\\deliv3\\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md","bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470"],["cl1329_keyan11\\b2_1226\\b2_item4b_01.py","b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"],["cl_mainline_private_20261226\\cl_dg_1227\\scale_and_mix_check.py","f01b4c28565b15df273758ecc754c8d96123d81069d2262148912bb3b01443b2"],["cl_mainline_private_20261226\\cl_dg_1227\\scale_and_mix_check.txt","a31fa182a54fb8973d76bf9f23cb9f15ec2286e0501c8c6258ffe71529875ae8"],["cl_mainline_private_20261226\\cl_dg_1227\\main_comparator_mix.txt","7eb9f552d23f1ff8038d355177dfd11f386b0c9f6c609ac8609b7bc1fb15827c"],["cl1329_keyan11\\range_a04_28d\\HANDOFF_A04_28D.md","66655272415609e0ed836f4521e795524565cdc182ff261b19d357e7260b45ec"],["cl1329_keyan11\\range_a04_28e\\HANDOFF_COUNTS_28E.md","2286d1bacf22732e6a92c281eec49d5ece95ed9dd7d8fc99d84cae627be005ae"],["cl_mainline_private_20261226\\budget_and_menu_1228_03\\records\\owner_relay30.txt","36eb1f00a1670e458c0df9f4da72ec0baac5529f8b158c74884af33a26f5b4f0"],["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.md","bb0ef784a45d06cd6e2009f9cd1217809023ba74416f712afd366e682cc82b7f"],["cl1329_keyan11\\ORDER_TONGCHOU_B2_GATE_ANSWERS_R4_20261226.md","6efd7aef545a2cc71afdbd47ce2a360c0df90199f4373cbe0c7dbba09f549149"],["cl_mainline_round_20261226\\NOTE_TO_COORDINATOR_B2_BATCH2_GATE_TWO_ANSWERS_AND_DESIGN_R4_20261226.md","c3340fe4bf25f79d2b14db608d09002985baaedb3818c63515e77eea04877295"],["cl_mainline_owner_20261224\\OWNER_REPLY_WORDING_H11_20261224.txt","efe20dff5ce5a160a75e0bf0d744f6ab73a29716d42ab33153f7d91267ae85b4"],["cl_mainline_range_table_20261224\\NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.md","1ba0d3576973573575ca2867fae170ca9f993340ee853397d1b592ab587b00fc"],["cl1329_keyan11\\ndp_s5_port\\nl04\\code\\tree\\cl436_womd_reader_implementation\\s12\\records\\cl885_candidate_and_A\\candidate\\dev35\\cl298\\cl240_core.py","beca066fc2fb5d3f193d3e5d080d1c359fffa7c20d23f235f4ab51027a5ad138"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md","7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752"],["cl_mainline_private_20261226\\budget_and_menu_1228_03\\MENU_BUDGET_AND_SPEED_20261228.md","7986049ba56735014d7dfe11e3ed62daf642929347426ea40ae452b21cb2fb3d"],["cl_mainline_private_20261226\\budget_and_menu_1228_03\\records\\examples.txt","ef102f2f167b8624beaf40973ec9d6296480494fe5abb043933931de0a569158"],["cl_mainline_private_20261226\\budget_and_menu_1228_03\\records\\calc.txt","d28de3503e6daa30864ca0374b597957795573cdb8a3ff6d9144747130c52dc0"],["cl1329_keyan11\\b2_1226\\deliv\\CLAIMS_B2_BATCH2_K115_FSTAT_ITEM4A_20261226_2.txt","7ad69fa6ba0804949300869ff297667c958e920cd9dd7b00b0b5884437ae736f"],["cl1329_keyan11\\b2_1226\\deliv3\\CLAIMS_B3_ITEM4B_SPEED_LAYERS_R2_20261226.txt","ee69e5a650f37a28dbe96cd89880f28521509eadce48f46b5739ac3b07739ea3"],["cl1329_keyan11\\range_a04_28d\\CLAIMS_HANDOFF_A04_28D.txt","42220e862804ba81efec27c8c786d7fcf6c56010a4b2d2a2129f1a8b88542693"],["cl1329_keyan11\\range_a04_28e\\CLAIMS_HANDOFF_COUNTS_28E.txt","ca9fc9cea41acc034aeddee7307cd93a87448dc43648e291702fa7bdad534114"],["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.txt","74570f8737dd50f7b5297316418d0a5ba6ad38dd620e61bbb76a54946101e7a4"],["cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_CODEX_FIXED_SEARCH_AND_SPEED_20261228.md","652959101ad6bcdfc96b323c747059f419391f4287f9faff86d3cd07c53f9bef"],["cl_mainline_private_20261226\\cl_dg_1227\\CLAIMS_JUDGEMENT_CODEX_FIXED_SEARCH_AND_SPEED_20261228.txt","83b412af8ff8c46da1b9c8e8b7b46d663a67e1fe234eb7e26c174de1999018fe"]]
S={}
def check(title,val,ref):
 print(title,'obs',val,'expected',ref)
 if val!=ref: raise AssertionError(title)
for i,(p,h) in enumerate(src,1):
 by=Path(p).read_bytes(); check('doc'+str(i),sha256(by).hexdigest(),h)
 S[i]=by.decode('utf-8-sig').splitlines()
for a,b in [(1,21),(3,22),(8,23),(9,24),(11,25),(26,27)]:
 check('matched receipt '+str(b),[src[a-1][1] in S[b][1],S[b][-1]],[True,'RESULT: PASS'])
def row(t,i):return [s.strip() for s in S[t][i-1].strip('|').split('|')]
def v(s):return float(s.split()[0].replace(',',''))
def V(t,i,j):return v(row(t,i)[j])
def entry(t,i,j):return np.array([float(x) for x in re.findall(r'-?\d+(?:\.\d+)?',row(t,i)[j])[:3]])
check('B2 H subset rule',all(x in '\n'.join(S[4]) for x in ('if m >= N:', 'H = max(0.0, float(g[j]))','np.maximum(np.asarray(g','c.align(canon)','p[\'G:S|F0\'] - p[\'G:\' + k]')),True)
check('published support and P3 check',all(x in '\n'.join(S[3]) for x in ('windows=5858 equal=5858 max_abs_diff=0.0','5858,1963,1439,2456','other=1725 ter0=1725 both=1725 same_set=yes')),True)
check('P3 cuts','SPEED_CUTS = (0.5, 5.0)' in '\n'.join(S[16]),True)
names=['NDPNet','AutoBot','Wayformer']; ratios=[]; xs=[]; edges=[]; widths=[]
print('A. Own eligible windows. Units mm, ratio of sums, m=1,3,7,15,full')
for t,name in enumerate(names):
 b=114+2*t;e=144+2*t;j=188+3*t
 check('labels',[row(1,a)[0] for a in [b,e,j,j+2]],[name]*4)
 n=int(V(1,b,2)); E=V(1,b,3); x=np.r_[[V(1,e,q) for q in range(2,6)],V(1,b,5)]; xs.append(x); ratios.append(x/E)
 print(name,n,'E',E,'Hm',x,'R% (of E)',np.round(100*x/E,5),'H_m as share of H15',np.round(x[:-1]/x[3]*100,4),'H15/H',x[3]/x[4],'extra complete vs 15 pp',(x[4]-x[3])/E*100)
 a,z=entry(1,j,6),entry(1,j+2,6)
 edges.append(z[0]-a[0]);widths.append(np.hypot(a[2]-a[1],z[2]-z[1])/2)
 print('own-small and large sizes',V(1,j,2),V(1,j+2,2),'W2 large-minus-small',edges[-1], 'naive 95 halfwidth',widths[-1])
X=np.array(xs); R=np.array(ratios)
print('max/min Hm',X.max(0)/X.min(0),'max/min R',R.max(0)/R.min(0),'range pp',np.ptp(R,axis=0)*100)
print('WF-NDP paired support (not CI), R difference pp',100*(R[2]-R[0]))
print('AB-NDP at m15: share gap pp',100*(R[1,3]-R[0,3]),'full gap pp',100*(R[1,4]-R[0,4]))
print('AB vs NDP m15 exact additive bridge in pp, first full share then fraction recovered',100*(R[1,4]-R[0,4])*X[0,3]/X[0,4],100*R[1,4]*(X[1,3]/X[1,4]-X[0,3]/X[0,4]))
common=V(1,186,2);abn=V(1,116,2);other=V(1,187,2);h=V(1,186,4)
print('AB common full share exceeds NDP, WF if E_common below',h/R[[0,2],4])
print('outside E in the 1725 needed to make this happen',(abn*V(1,116,3)-common*h/R[[0,2],4])/other)
print('AB H15 common lower', (abn*(X[1,3]-.0005)-other*(V(1,187,4)+.0005))/common)
print('AB common unknown, implied H15 for R15 between the same 2 ratios: H15=c * [NDP,WF]',R[[0,2],3])
print('B. Hypothetical n=930 chord bound, not the real support')
print('last-chord upper %',100*(X[0,4]/(X[0,3]+(X[0,4]-X[0,3])*450/915)-1),'slope using mean size endpoint', (X[0,4]-X[0,3])/math.log2(V(1,114,6)/15))
print('C. Reconstruct eligible means with old zero extension per published convention, use directly reported S-CG pair.')
for t,name in enumerate(names[:2]):
 j=188+3*t; i=103+t; start=[125,140][t]
 n,e=[np.fromstring(row(3,i)[k],sep=',',dtype=int) for k in [1,2]]
 check('v bins '+name,([row(3,k)[0] for k in range(start,start+10)],[V(3,k,1) for k in range(start,start+10)]),(['v'+str(k) for k in range(10)],list(n)))
 print(name,'eligible and non-eligible',e.sum(),n.sum()-e.sum())
 for C in ['N6','CG']:
    d=np.array([V(3,k,8)-V(3,k,6) if C=='N6' else V(3,k,9) for k in range(start,start+10)])
    y=n*d/e
    slices=[slice(0,3),slice(3,10),slice(3,6),slice(3,7),slice(7,10)]
    avg=[np.average(y[t1],weights=e[t1]) for t1 in slices]
    print('S-',C, 'mean',np.average(y,weights=e),'v0:2,3:9,3:5,3:6,7:9',np.array(avg),'effect of ten percentage points in low group',.1*(avg[0]-avg[1]))
    print('10-layer eta eligible',y)
    if C=='N6':
        ns=np.array([int(V(1,k,2)) for k in range(j,j+3)])
        dif=np.array([V(1,k,6) for k in range(j,j+3)])
        def greedy(k,high):
            idx=np.argsort(y)*1
            if high:idx=idx[::-1]
            fills=np.maximum(0,np.minimum(e[idx],k-(np.cumsum(e[idx])-e[idx])))
            return fills@y[idx]/k
        print('H table mean, n, contrasts',ns@dif/ns.sum(),ns,dif,'pure 10-layer greedy upper for top-bottom',greedy(ns[-1],1)-greedy(ns[0],0))
        # Only the binary composition changes; convert all-rounding to worst bounds
        unc=[.001*n[k].sum()/e[k].sum() for k in slices[:2]]
        print('binary-only generous mean envelope (no sampling claim)',min(avg[:2])-max(unc),max(avg[:2])+max(unc),'upper if high given support',avg[1]+min(1.,e[:3].sum()/ns[2])*max(avg[0]-avg[1],0)+max(unc),'observed high at least',dif[-1]-.0005)
        print('possible difference in N6 under binary-only, no high share restriction',abs(avg[0]-avg[1])+sum(unc),'observed large minus small',dif[-1]-dif[0])
print('D. Sensitivity to shared scene correlation under approximation only. Raw old large minus small bins differ.')
w=np.array(widths)
print('old mean',np.mean(edges))
for rho in [0,.3,.6,1.]:
 hw=np.sqrt((1-rho)*np.sum(w*w)+rho*w.sum()**2)/3
 print('rho',rho,'CI approx',np.mean(edges)+np.array([-hw,hw]))
print('corr at 0 lower', (np.sum(edges)**2-np.sum(w*w))/(w.sum()**2-np.sum(w*w)))
print('RESULT: PASS')
