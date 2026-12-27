"""Offline reconstruction with aggregate tables and code only. Run python -IB verify.py.
No evaluation rows, models, ledger databases, credentials or network access."""
from pathlib import Path
from decimal import Decimal as D, ROUND_FLOOR, ROUND_CEILING
from math import comb, ceil, isclose
from itertools import combinations, product
import json, hashlib, sys, re, zipfile
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
assert __debug__ and sys.version_info >= (3,9)
pins={
  312: ('cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1148_ctrain/ref_dense/run03/densetnt/formal/densetnt.yaml','b441206f7d45ec9c4158bd74f349c678b64a4ee8660c29f3809cbade8b53737d'),
  419: ('cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/joint_main.py','e2547ec8907933bf18fec7f066ecb37785a5c6919312cb0f0102242a87973710'),
  420: ('cl999_heldout_protected_build_prep/exec_glue/cl999g/s04/code/join_registered.py','7072f8834f0eb65525be55c8f80fa5e8a4585c7685172765cf9113f854cb2fa7'),
  421: ('cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1148_ctrain/ref_dense/run03/densetnt/formal/native/modeling/vectornet.py','7fa94037aa2226fcb83f60705bdf47a920e1f166c7be63cd34061bfbbbab26eb'),
  422: ('cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1307_dense118/r1/sources.json','51dccb6d2ed55f6a5de2d408b60d095509d44a4ae53be96b9bc42a9fa4e997b6'),
  425: ('cl131_post_seed2_tools/phase_b/ssh_log/10296_10.4.42.241/stdout.txt','ece0d6ea00049849b028bfe34b6b2633f037aaa1555aaa11c044dbb840ca6f66'),
  426: ('cl131_post_seed2_tools/phase_b/ssh_log/10297_10.4.42.241/stdout.txt','29cb3027f450eda8f047b8d51c02ee9c8ecc7e0d5d4428edd4da8c0e0b8b22e1'),
  47: ('cl989_keyan3_dispatch_womd_open_readings/exec/READINGS.json','1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6'),
  158: ('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/difficulty.json','be286a704b1f18e1a7337bb55afcfea8e9fc3345d62febe6d05ba3bf830de6cc'),
  338: ('cl197_womd_probe_stage1/REPORT_CL197.md','dc6f0316094190e9903fd52666224f7863f055db6d26bac43ef5de96c1896836'),
  339: ('cl197_womd_probe_stage1/statistics_core.py','ccbc5d38e21f17b7d03b563e7ace0a07f89acc030aa72b652e2041317b538d1c'),
  340: ('cl197_womd_probe_stage1/NUMERIC_TABLES_CL197.md','d46ceb55c63734046052b77c49a25692cc6412e24a7e8229e255d363f2d90237'),
  342: ('cl197_womd_probe_stage1/score_and_analyze.py','6ea7478d606f39a66ac384f98ca1ceef09d4385aeaf1f7af2ecbd04d65e22589'),
  344: ('cl428_womd_addendum04_freeze/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md','73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff'),
  345: ('cl436_womd_reader_implementation/s12/records/cl436_formal_presign/FORMAL_CODE_MANIFEST.json','c5b0a5cacfd94e18d1373f7d57d777783b05312c3140e1c4f0c87b9f39d25987'),
  346: ('cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/seed_main.py','c53e6535ce7602fc125ea339818069db215e3cf4b25d6b6c4c6d158b7fdc231a'),
  347: ('cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/items18.py','0d06e9c3d0bf69a2d6643596bd19456eee9ead89a7b390dab67e021122a1cb3a'),
  350: ('cl1328_keyan10/wf/cpu28/wf24/WF21_tree.zip','eb3acc7df12c3aecb36641156a791922e5615cbbaa0489c70e029b717cd60871'),
  351: ('cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl436_womd_reader_implementation/k31_cl1027/cl1084_g/candidate/reader_r2.py','520f92d4f31bf653d0872ed0b2630c73815e634de444cbfebb7ae8f64d48ca5e'),
  352: ('cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main_candidate_CL1318.py','76f42e625658c69535c9ed8fdc28584e843221fd9e3da1945c3e0dffd8e36968'),
  354: ('cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp/tree/cl436_womd_reader_implementation/k31_cl1027/cl1084_g/candidate/reader_r2.py','1201d3d09145ccc3246f1a40233f230f4171d30547502c36fcfb78860a501bcd'),
  355: ('cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main.py','9b8a0f7507b62f51b6a1ee7480e460da2121d653c9e72c4769632689f7aaffa6'),
  357: ('cl829_mtr_formal_training_entry/exec/cl1324_mt/fitted/native.py','93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d'),
  363: ('cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1148_ctrain/ref_dense/run03/densetnt/formal/native/modeling/decoder.py','e51830e628c73fac020f81a26636379f6be38b746c68bae4d23f10310c2ba589'),
  314: ('cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1148_ctrain/ref_dense/run03/densetnt/formal/native/utils.py','a0ea9e5e252b1071388a568f0d97a06981cc7642da7209d27bf9695d4ca122b9'),
  170: ('cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md','e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd'),
  59: ('cl1330_keyan10/t1/REQUEST_r4.md','8c9b02032ac90c6bda062a7ed012996f49eec9acced6e15ceb388037fba31946'),
  60: ('cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/outer30_r2/summary30.py','16f6c8e833527202c158fbc595e1b4fad443e5027d87d9ce23faf32df94a5dac'),
  401: ('cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/arms.py','acdae238b5a855b1fe33fb16c459f98e7734fc0885dc76a437516819662f8bb7'),
  402: ('cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/readings.py','b21747f48262a55359320a14e701b647f20c0b31e146774fdffc6dd8474b2bdd'),
  403: ('cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/draws.py','526e1b3dfff77039b788549c89ddf8bb434d821c0dbb253629118506928d2b85'),
  404: ('cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/common.py','01b2b80b24dc0d1bfb981467c123847af9479d42db87cd63c4cc9db2284fb4f4'),
  405: ('cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl298_core.py','a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6'),
  406: ('cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl240_core.py','00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40'),
  407: ('cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl243_core.py','5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8'),
  408: ('cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl248_core.py','2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de'),
  409: ('cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl253_core.py','e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2'),
  410: ('cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl259_core.py','1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68'),
  411: ('cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/features.py','3f5a04e2c8c6d16cb525d99a9da9b64a596d2dc4186195397d11decfde4346e3'),
  412: ('cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1307_dense118/r1/cl1306_keyan10/dense/b12.py','77782cd9c89bc153ab6e7001336997184daa9f86c966315fb1a6b7dc45992411'),
  413: ('cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1322_dense/linked22/package/cl1306_keyan10/dense/b12.py','eb516e4b12b84715528458b16e5376fc1753d21ffd20464798aa8bea36da199e'),
  414: ('cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1307_dense118/r1/n0_ledger_r4.py','b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461'),
  415: ('cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl298_core.py','86a21dc86c56e60a3065a674b97ef1758e834a86cc1b1b23cbd851f6accc9707'),
  416: ('cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl298_core.py','a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6'),
  417: ('cl829_mtr_formal_training_entry/exec/cl1324_mt/fitted/cl298_core.py','9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468'),
  418: ('cl829_mtr_formal_training_entry/exec/cl1324_mt/fitted/dual.py','0f6c503067c2e9e82c1621e43816efcfaa1ca060cd946bc8a8b0ca697304a66e'),
}
def path(k): return ROOT/pins[k][0]
def read(k): return path(k).read_text(encoding='utf-8-sig')
log=[]
def put(*a): log.append(' '.join(map(str,a)))
for k,(name,h) in pins.items():
    assert hashlib.sha256(path(k).read_bytes()).hexdigest()==h, name
put("Static inputs checked",len(pins),"Python",sys.version.split()[0])
mc=json.loads(read(345))['files']
for k in [346,347,419,*range(401,412)]:
    name='/'.join(pins[k][0].split('/')[-2:])
    found=[v for f,v in mc.items() if f==name or f.endswith('/'+name)]
    assert pins[k][1] in found,(k,name)
put("AutoBot formal manifest confirms all 14 code files")
assert 'R = M.shape[0]' in read(419) and '2000, 20000' in read(404)
assert 'R, delta_w, P)' in read(419)
assert 'GROUP_MARKERS 44' in read(425) and 'COMMITTED 1500 38109' in read(426)
put('admin snapshots only',read(425).splitlines()[0],read(426).splitlines()[0])
for k in [312,314,363,421]:
    assert json.loads(read(422))['densetnt/formal/'+pins[k][0].split('/formal/')[-1]]==pins[k][1]
put('Dense B1 four source pins match. Visible order violation is one-sided evidence, not a padding rate.')
for k in [405,415,416,417]:
    assert all(s in read(k) for s in ["TOT['CG|F0']", "K5.select_joint3(cG", "K5.select_joint3(cs", "BASEB", "Ridge("]), k
    put(k,'CG in evaluation source, paired official S-CG output not assumed')
for k in [352,355]:
    assert 'other_totals' in read(k) and 'key+" minus C_eval"' in read(k)
with zipfile.ZipFile(path(350)) as z:
    for f,words in [('wf16/readers39/native.py',['score_ext','fit=result']),('wf16/contrast.py',['CG|F0','def keep','def comparison']),('wf16/readers39/cl298_core.py',["TOT['CG|F0']"])]:
        assert all(w in z.read(f).decode('utf8') for w in words)
        put(f,hashlib.sha256(z.read(f)).hexdigest())
assert "S_F0_action_row" in read(401) and "Rout, c6_out, **_" in read(401)
assert 'np.random.randint(0, len(goals_2D))' in read(314)
assert '# predict_trajs[:, -1, :] = pred_goals_batch[i]' in read(363)
for k in [412,413]:assert 'np.random.seed(seed)' in read(k) and 'xy.shape==(6,60,2)' in read(k)
def outward(x,n=3):
    return '['+ ', '.join(str(D(str(v)).quantize(D(1).scaleb(-n),rounding=r)) for v,r in zip(x,[ROUND_FLOOR,ROUND_CEILING]))+']'
def data(line,seed):
    cell=read(340).splitlines()[line-1].split('|')[seed-5]
    assert 'n=2061' in cell,(line,cell)
    return [D(s) for s in re.findall(r'-?\d+(?:\.\d+)?',cell.replace('n=2061',''))]
put('CL197: unweighted stable support L>=32; 2061 rows per seed')
for seed in (7,8):
    for i in [38,40,42,45,47,49]:
        v,lo,hi=data(i,seed)
        put(seed,'line',i,'estimate',v,'CI95 outward',outward([lo,hi]))
    Du,Us,Ut,Uall=[data(i,seed)[0] for i in (43,44,46,48)]
    med_e,q1_e,q3_e=data(124,seed)
    assert med_e<0 and q1_e<0
    put(seed,'fixed-slot upper bounds: >=1031 windows at or below',med_e,'and >=516 at or below',q1_e,'to table precision')
    assert all(abs(a-b-data(i,seed)[0])<D('.000001') for a,b,i in [(Us,Du,45),(Ut,Us,47),(Uall,Ut,49)])
    put(seed,'Uall-D',Uall-Du,'deterministic maximum over slot => mean at best deletion slot minus D <=',data(45,seed)[0])
    # n=2061, ascending ranks 516,1031,1546 are the quartiles. Top group size 515.
    # Outward slack even on the coarsest displayed cell (1e-7 mm).
    eps=D('0.000001')
    n=2061
    low={}
    for i in (47,49):
        med,q1,q3=data(i+79,seed)
        bot=516*(q1+eps)+515*(med+eps)+515*(q3+eps)
        mean=data(i,seed)[0]
        low[i]=n*(mean-eps)-bot
        put(seed,'line',i,'mean',mean,'q25,50,75',q1,med,q3,'sum_bottom1546<=',bot,'share_top515>=',low[i]/(n*(mean+eps)))
    # Y=Uall-U32 >=0 on every row. Z=X+Y=Uall-U1. Top515(Z) >= sum_Z(top515(X)) >= top515(X).
    den=n*(data(47,seed)[0]+data(49,seed)[0]+2*eps)
    put(seed,'top515 share of Uall-U1 >=',low[47]/den, 'using only X=U32-U1')
    assert low[47]/den>D('.50')
    # Alternative same-support bound on total advantage Uall-D, not necessarily nonnegative row by row.
    # Mean concentration is established on Uall-U1; never assign identities across supports or seeds.
for value in (3,5):
    deletion=(2,1); G=((0,0),(value,0)); Dmax=max(deletion)
    cols=[max(col) for col in zip(*G)]
    put('abstract payoffs',G,'U1-D',sum(cols)/len(cols)-Dmax,'Uall-D',max(cols)-Dmax,'fixed slot minus D',sum(G[0])/len(G[0])-Dmax)
    assert (sum(cols)/2-Dmax>0)==(value==5)
# A second construction with *identical* column maxima but a very different actual fixed slot mean.
for rows in [((0,0),(5,0)),((5,0),(0,0))]:
    assert sum(map(max,zip(*rows)))/2-2==.5
    put('same U1-D=+0.5; D=2; mean effect',sum(rows[0])/2-2,'at deletion slot 1')

r=json.loads(read(47),parse_float=D)
a=r['arms_pooled']
s=a['S(F0)-C-eval']['point']
for k,cell in sorted(a.items(),key=lambda row:row[1]['point']):
    put(k,'V',cell['point'],'A95',outward(cell['A95']),'S minus arm point',s-cell['point'])
w=r['endpoints']['W2'];m=r['descriptive']['N6-M1'];e=D('1e-10')
diff=s-a['M1-C-eval']['point']
assert abs(diff-w['point']-m['point'])<e
assert abs(w['point']-s+a['N6-C-eval']['point'])<e
put('M1-N6',-m['point'],outward([-t for t in reversed(m['A95'])]))
put('W2',w['point'],outward(w['A95']),w['state'],w['AF_state'])
# Same joint resampling rows. For linear percentiles a quantile q has <=ceil((n-1)q) strict observations below.
assert "DR.mean_draws(D, pooled[nm], R)" in read(402)
assert 'np.quantile(d, [lo, hi])' in read(403)
assert '0.05 / 6' in read(404) and '0.00625' in read(404)
B=20000
counts=[ceil((B-1)*q) for q in (D('.05')/6,D('.00625'))]
assert sum(counts)<int((B-1)*D('.025'))
box=[x+y for x,y in zip(w['AF'],m['companion']['A98'])]
delta=r['thresholds']['delta_W_mm']
put('W2 AF',w['AF'],'N6-M1 A98',m['companion']['A98'])
put('each tail at most',counts,sum(counts),'of',B,'outside',box,'coverage rows >=',B-2*sum(counts),'A95 outer enclosure with numerical slack',outward([box[0]-e,box[1]+e]),'delta',delta)
assert box[1]+e<delta
# nuPlan Q1 published cell means. Delta S from its own calibrated baseline: absolute value never a single-window reconstruction.
q1=[]
for seed,ds in json.loads(read(158))['actual_J'].items():
    if seed=='average_same_name_cells': continue
    for key,row in ds['cells'].items():
        if not key.startswith('Q1|'):continue
        quantities=('J_native','C-med - S0','N6 - C-med','S - N6')
        assert all(row[k]['windows']==row['counts']['windows'] for k in quantities)
        vals=[row[k]['value'] for k in quantities]
        j,c,n,d=vals; jc=j-c; v=n+d
        put(seed,key,'Jnative JC W1 lowerM upperM',*[round(t,6) for t in (j,jc,v,abs(v),2*jc-v)])
        q1.append((j,jc,v))
        if abs(v)>2*jc:
            put('E[(motion-2*Jc)+] >=',abs(v)-2*jc,'at',seed,key)
assert len(q1)==9
put('Q1 extrema [native, calibrated, W1]',[(min(t),max(t)) for t in zip(*q1)])
# Abstract counterexamples. Same gate, S target hits perfectly even though V difference comes entirely from tuning.
rho=abs
gain=lambda y,h:abs(y)-abs(y-h)
assert gain(3,3)-gain(3,1)==2
put('Both active, y=3, displacement = pS=3, pG=1, bS=0, gap=2, gate=0')
# Gate and action bounds for every sign and both active and inactive cases.
cases=0
for y,p,g,delta_s,ts,tg in product(range(-3,4),range(-3,4),range(-3,4),range(-3,4),(-2,0,1,3),(-2,0,1,3)):
    score=rho(p)-rho(p-delta_s)
    A=int(score>ts); H=int(rho(p)>ts); G=int(rho(g)>tg)
    assert A<=H
    vs=gain(y,A*delta_s); vt=gain(y,A*g); vc=gain(y,G*g)
    vps=gain(y,A*p); vh=gain(y,H*p); diff=vs-vc
    ba=A*rho(delta_s-g); bg=abs(A-G)*rho(g)
    assert max(-bg,diff-ba)<=vt-vc<=min(bg,diff+ba)
    assert abs(vs-vps)<=A*(rho(p)-score)
    assert abs(vps-vh)<=(H-A)*rho(p)
    assert abs((vps-vh)-diff)<=A*rho(delta_s-p)+rho(H*p-G*g)
    cases+=1
put('deterministic geometry checks',cases)
put('counterexample to monotone movement: target=2, small menu displacement=3, expanded menu includes 2.5; score goes from 1 to 1.5, displacement falls.')
assert 2-abs(2-2.5)>2-abs(2-3)>0 and 2.5<3
# Column ordering with ties resolved by original action row; every chosen column includes all its rows.
from fractions import Fraction as F
cases=0
for L in range(1,9):
    for cut in (-2,-1,0,1,2,3):
        for rep in range(5):
            scores=[((j*7+rep*3)%5-1, (j*2+rep*4)%4-1) for j in range(L)]
            # input scores indexed by column then slot, original row = slot*L+column
            rows=[(sc,k*L+j,j,(1+k*3+j*4)%11) for j,col in enumerate(scores) for k,sc in enumerate(col)]
            best=lambda v:max(v,key=lambda r:(r[0],-r[1]))
            ranked=sorted([best(r for r in rows if r[2]==j) for j in range(L)],key=lambda r:(-r[0],r[1]))
            active=sum(r[0]>cut for r in ranked)
            for m0 in range(1,L+1):
                den=comb(L,m0)
                wts=[F(comb(L-j,m0-1),den) for j in range(1,L+1)]
                assert sum(wts)==1 and wts[0]==F(m0,L)
                a=sum(wts[:active],F())
                assert a==1-F(comb(L-active,m0),den)
                pred=sum((w0*row[3] for w0,row in zip(wts[:active],ranked)),F())
                real=[best(r for r in rows if r[2] in subset) for subset in combinations(range(L),m0)]
                assert F(sum(r[0]>cut for r in real),den)==a
                assert F(sum(r[3] for r in real if r[0]>cut),den)==pred
                lower=wts[0]*ranked[0][3]*int(active>0)
                upper=lower+(1-wts[0])*int(active>0)*max([r[3] for r in rows if r[2]!=ranked[0][2]]+[0])
                assert lower<=pred<=upper
                cases+=1
put('exact column submenus checked against enumeration with ties',cases)
put('No source data besides published aggregates and source/registration checks. No trial output from executed models.')
put('PASS')
(HERE/'CHECKS.txt').write_bytes(('\n'.join(log)+'\n').encode())
print(log[-1])
