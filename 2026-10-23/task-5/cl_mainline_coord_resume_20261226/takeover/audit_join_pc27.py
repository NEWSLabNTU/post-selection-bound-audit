"""Pure PC audit: no execution of the programs being audited or station ingress."""
from pathlib import Path
import ast, sys, hashlib, json, math
from fractions import Fraction as F
import numpy as np
pins={"C700":["cl_mainline_coord_resume_20261226\\takeover\\CONNECT_MTR_SPEED_ONCE_PC_20261227.md","dea9a3319bc809e2917ab40de0411301b61ed22a3f1cdc640517c535de49e3d2"],"C660":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\HANDOFF_SPEED_PC.md","9e71edefb059f3b14dc43c20dff0269d4ce8702d527f74e5d660e857b8c63830"],"C701":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_CONNECT_MTR_SPEED_ONCE_PC_20261227.txt","9becf7b14cabcdae3668eaea9c77bf6458a31f0264951f8f0106abc3029e5d78"],"C702":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_join_pc_1227\\records\\step0_join.py","d8142f12017be573c5e26c55dfe352928a32227db323762930ce4664ae538ed7"],"C703":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_join_pc_1227\\records\\step0_join.txt","17a5b668e640608ccb83a694644cd4e87548de9bbbc333b63ed45adcea810d73"],"C630":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\speed27.py","40d4044f6ed4c6001d7718afef8bfa6860f496820e91ad359cbb3c7c5e4eafb0"],"C640":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\segments01\\segments.py","2a99058cf594401b0f79d17d203096f3fd54cb0509b9130aa2af84d926253e09"],"C505":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\postjoint_pc_1227\\post27.py","527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af"],"C216":["cl1329_keyan11\\b2_1226\\pc_fallback_folds_1226\\fallback.py","409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046"],"C704":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_join_pc_1227\\records\\build_join.py","d25f76c5f5737255ccaefc95095ccc06f826338d165687630cef3f4bf988351f"],"C705":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_join_pc_1227\\records\\build_join.txt","f4e7dbfdd3b786e4991fe9f61fc42a2d343cee4c838964e822569026e17deeb6"],"C706":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_join_pc_1227\\reduce_join.py","1deacf02b8945df96654d2b7e52a79e94a626953beb49937bdaa8d1780b8a29f"],"C707":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_join_pc_1227\\records\\reduction.diff","6d88dcadc0fcbf53b0cf13b1b2a8103b9e049b7ce863112a3d28da2874769414"],"C709":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_join_pc_1227\\records\\check_join.py","51ca82b463aea7df246927bb53e6ce2b367f68306febc5256dff303e4dc94e97"],"C708":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_join_pc_1227\\join27.py","ced961086992e4bfd9d5887b623d532d075e183f16beab7b97577035e1d37e13"],"C74":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md","bf9ab52f0fef2209c4a9a4e9c33dc3f8367431f8c88d2a1d430e4d40b146a952"],"C18":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\staged_r11.py","8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4"],"C13":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"C19":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\common41.py","afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38"],"C27":["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],"C92":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\RELEASE.json","c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9"],"C301":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12741_10.4.42.241\\stdout.txt","8d448727bf4ea631f062a849c7bcddd85fefe8c81baf83f9b0d2fb188c2df4b7"],"C331":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\rehearsal\\read54.py","7873a386b7cf5e2f8fcbcf59def1269f39c9053c9b6e86154a919dc461c800fb"],"C332":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md","104ce8a1026d4b2e2bc6ec219f1861d5a8e27580c5439252fb3abc21793e53ec"],"C560":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_MTR_SPEED_20261227.json","4b593b62aa08e891fbcc9f23256d1ff482549d2fa9c1c3860dc1056a8a2fd080"],"C600":["cl_mainline_threeway_20261226\\NOTE_TO_COORDINATOR_MTR_SPEED_SEGMENTS_20261227.md","669e149db333ed828645131323c3c5a42ac302526b03716ac6144d6213c15e3d"],"C615":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_MTR_SEGMENTS_20261227.json","ae055be8b06688021fd719d229c3c3d81ea575b95c64f3f710a146122b808d85"],"C690":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\seed41.py","19a0a0d1b144eb0c2cb31f83a6b011029002f0159a5775314099b05f061eab76"],"C691":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\store41.py","a99c7dd7132c0119c2e1b1f82c6744007ac4a3966e923923e216690c5f57a669"],"C692":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\three_r3.py","2c4fe68a642d48f90eb33d36923db20a8570bb67cb66a217a8c5d50102da8d38"],"C693":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\dual.py","0f6c503067c2e9e82c1621e43816efcfaa1ca060cd946bc8a8b0ca697304a66e"],"C710":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_join_pc_1227\\PLAN_JOIN_PC.md","31936c26003913b10f21997c4e9610c2703f665bcc4d794db53eead7aa831b4f"],"C711":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_join_pc_1227\\CLAIMS_PLAN_JOIN_PC.txt","b53e0b721faaec1f138fbc3fce35efcc39f49190cf91851fe656f451c2298a42"],"C712":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_join_pc_1227\\records\\check_join.txt","dbf73e828e36ef826123724b5ceb0d9f4cd0831ef092d57bd2cab9188f65c441"],"C680":["cl_mainline_coord_resume_20261226\\takeover\\REVIEW_SPEED_SEGMENTS_20261227.md","7690bc5ea1b0b247b00627777c5b68ad6ebe9739378ca3fe989d4ba2a508d7b8"],"C681":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_REVIEW_SPEED_SEGMENTS_20261227.txt","ac4478f47d421074d6ab0c4fabc70c205a2c0a8e83f6be44e85b259fd7cfc1a1"],"C713":["cl_mainline_coord_resume_20261226\\takeover\\records\\join_turn27.json","f816722e639999b61ca3daec24b649a9993246b9b8cca92c6ff320bd3cd268ca"]}
def ck(tag, got, want):
    print(tag,'observed',got,'expected',want,flush=True)
    if got!=want: raise SystemExit(1)
def digest(b):return hashlib.sha256(b).hexdigest()
ck('self-start',digest(Path(__file__).read_bytes()),sys.argv[1])
raw={}
for k,(filename,h) in pins.items():
    b=Path(filename).read_bytes()
    ck(k,digest(b),h)
    if k in ('C711','C712','C713','C92','C19','C690','C691','C708','C709','C18','C331','C692','C693'):
        raw[k]=b.decode('utf-8-sig')
for k in ('C690','C691','C19','C18','C692','C693'):
    ck('release '+k,json.loads(raw['C92'])['code'][pins[k][0].split('code\\')[-1].replace('\\','/')],pins[k][1])
a,b=json.loads(raw['C713'])['events']
ck('plan first',[a['order']<b['order'],a['rc'],b['rc'],pins['C710'][1] in ''.join(a['tail']),pins['C709'][1] in b['cmd'],raw['C711'].strip().endswith('RESULT: PASS'),pins['C710'][1] in raw['C711']],[True,0,0,True,True,True,True])
src=raw['C712'].splitlines()
ck('lines',(len(src),src[-1]),(63,'RESULT: PASS'))
def col(name):
    return [l.split(' observed ',1)[1].split(' expected ',1)[0] for l in src if l.startswith(name+' observed ')]
def allof(name, n):
    v=col(name)
    ck('observations '+name,len(v),n)
    return [ast.literal_eval(z) for z in v]
def one(name,expect):ck(name,allof(name,1)[0],expect)
def near(name,obs,exp):
    exp=list(map(float,exp))
    print(name,'observed',obs,'expected',exp,'absolute tolerance',1e-12)
    if len(obs)!=len(exp) or not all(abs(a-b)<=1e-12 for a,b in zip(obs,exp)):raise SystemExit(2)
one('positive stages',['acquire','admin-planted','confirmation-planted','admin-blank','confirmation-blank','admin-formal','confirmation-formal'])
one('one source + fifteen latest',(1+50+3*5,1+50+3*5,True))
one('one matrix',1)
one('same matrix on all two-mask, donor, and appendix calls',(3*5, True))
one('same acted bytes in support and analysis',(10,5,[2]*10))
ck('swap',col('negative one field, reordered delta'),['column-pin'])
for fault,reason in [('W2','calculation'),('ack','confirmation')]:
    one('negative '+fault,dict(status='STOP',role='blank',phase=reason))
    one('no formal admission '+fault,['acquire','admin-planted','confirmation-planted','admin-blank']+(['confirmation-blank'] if fault=='ack' else []))
    one('no formal read '+fault,(57,57,True))
# Control only. Each of 5 folds has exactly one row of each speed.
d=[-1,0,1,-5,-4,-2,-1,1,3,8]
g=[i%2 for i in range(10)]
s=[x+y for x,y in zip(d,g)]
def avg(v):return F(sum(v),len(v))
def quant(y,x):
    pos=x*(len(y)-1)
    k=int(pos)
    return y[k]+(y[k+1]-y[k])*(pos-k)
q=quant(sorted(list(range(10))*4),F(7,10))
# Independent, generate the full unchunked stream, no call to production reduction.
picks=np.random.Generator(np.random.PCG64(20261115)).integers(0,50,1000000).reshape(-1,50)%10
for lo,hi,label in [(3,7,'v3_v6'),(7,10,'v7_v9')]:
    one_kind=d[lo:hi]
    counts=allof('count '+label,3)
    obs=allof('point '+label,3)
    bands=allof('paired band '+label,3)
    picked=np.zeros(10,dtype=np.int64)
    picked[lo:hi]=1
    count=picked[picks].sum(axis=1)
    total=(np.array(d)*picked)[picks].sum(axis=1)
    ck('all draws occupied '+label,int((count>0).sum()),20000)
    order=sorted(F(int(x),int(c)) for x,c in zip(total,count))
    interval=[quant(order,z) for z in (F(1,40),F(39,40))]
    for i,m in enumerate([1,2,avg([1,2,3])]):
        ck(label+' support '+str(i),counts[i],(5*(hi-lo),None))
        near(label+' mean,contribution '+str(i),obs[i],[m*avg(one_kind),m*F(sum(one_kind),10)])
        near(label+' band '+str(i),bands[i],[m*x for x in interval])
for i,m in enumerate([1,2,avg([1,2,3])]):
    near('cut '+str(i),allof('cuts '+str(i),1)[0],[q]*5)
    low,other=avg(d[:3]),avg(d[3:])
    near('low,rest,I,R,fixed,donor '+str(i),allof('P10, I, R, fixed, paired donor '+str(i),1)[0],
         [m*z for z in (low,other,low-other,avg(s[:3]+d[3:]),d[0],avg(s)-2,avg(s)-2)])
    mid=allof('point v3_v6',3)[i][1]
    high=allof('point v7_v9',3)[i][1]
    near('contribution '+str(i),[mid+high],[m*F(sum(d[3:]),10)])
closed=F(sum(s[::2]),10)
for t in ['all','own']:
    near('fallback '+t,allof('fallback '+t,1)[0],[2*(closed-x) for x in [0,1,F(1,2),avg(s),F(1,2)]])
for key,part in [('C19','records_%d'),('C690','new = fresh(base,'),('C690','return Sink(new, log), new'),('C690','folders=[str(f) for f in self.folders]'),('C691','to = self.folder / name'),('C331',"['folders']"),('C708','need(folder.name == "records_%d" % seed)'),('C709','folder=s.ROOTS[k]+"/records_%d"%seed')]:
    ck('code literal '+key+' '+part,part in raw[key],True)
print('scope: synthetic calculations only. Candidate flat folder differs from producer stage folder. REAL NOT CLEARED.')
ck('self-end',digest(Path(__file__).read_bytes()),sys.argv[1])
print('END')
