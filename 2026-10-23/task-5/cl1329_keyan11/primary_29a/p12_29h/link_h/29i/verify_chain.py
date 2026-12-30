from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[4]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "3200": [
  "cl_mainline_coord_resume_20261226/takeover/RESUME_PRIMARY_29I_r2.md",
  "28d154b6a7a86cbee459adc097e85544790422bf3e38aed36c1df5100f9e5180"
 ],
 "3201": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RESUME_PRIMARY_29I_r2.txt",
  "97bbd1b5dcec7d0675c3dcb70203f94b2c77f777609f766851ae3b21f98ca460"
 ],
 "3202": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "3203": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "3204": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_resume_29i.json",
  "1c4b42cccadab2712de105a5409ee88cdf4b39cef7305fd37670d5a1b1574e02"
 ],
 "3205": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/HANDOFF_LINK_29H.md",
  "ee7c8f9c1a56a561d0971d531c69a8b563b3e7ba251042e7a4b331213c144c33"
 ],
 "3206": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/CLAIMS_HANDOFF_LINK_29H.txt",
  "cc19321f52422d26484dd4cd3fd705a3ca71901c51cfbb8320c423a44d87280f"
 ],
 "3207": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/p12_source_29h/HANDOFF_P12_SOURCE_29H.md",
  "80f049233b3e3229879eac08142919a1f904cfa5a629d869165d923dbbb331aa"
 ],
 "3208": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/p12_source_29h/CLAIMS_HANDOFF_P12_SOURCE_29H.txt",
  "4c8e96ed4b159603281e829ecb68d9e4601f0cc94dd4bbc4fad11b2ecfbb20df"
 ],
 "3209": [
  "cl1328_wf_origin/p12_29h/fit_h/HANDOFF_WF_FIT_29H.md",
  "73d44a406f975319c387d584cd8da7c6a408b4ef7a4e960af524069e9c3ed872"
 ],
 "3210": [
  "cl1328_wf_origin/p12_29h/fit_h/CLAIMS_HANDOFF_WF_FIT_29H.txt",
  "d7302456da2939bc501d8f0eec1a9fe72bf685c3f24e38c6710b557ff8d09b81"
 ],
 "3211": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/HANDOFF_AB_SIM_FIT_29H_r2.md",
  "98a8761d5b49ddfb0d8c9603d721263b35cb5803e15f917ba1d930a3dd883ce4"
 ],
 "3212": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/CLAIMS_HANDOFF_AB_SIM_FIT_29H_r2.txt",
  "9a455b5b7b5d13347009fb296bfb45363b7b9b1acf904ae5d0a23645832dc6dc"
 ],
 "3213": [
  "cl1329_keyan11/range_a04_28e/CONDITIONAL_REGISTER_28E.md",
  "2914da6d920d6e769f4d2513ca764968dc332cc3228e2a442a638b92a9d70328"
 ],
 "3214": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_pre06/DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md",
  "104ce8a1026d4b2e2bc6ec219f1861d5a8e27580c5439252fb3abc21793e53ec"
 ],
 "3215": [
  "cl1329_keyan11/primary_29a/zero_29i.py",
  "b1b98305df8788b76f1917431f29fa6182574912585dd61b9c99e6d36e7d8364"
 ],
 "3216": [
  "cl1329_keyan11/primary_29a/records/zero_29i.txt",
  "d7b284627951394c570363fe5018459f3d63da2eb2fd5f951334e628ea76f352"
 ],
 "3217": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_pre06/rehearsal/truths53.py",
  "f8a24cbced751d840d6975f2a76c9a3f97d2dfb9fba04fab1de784756c8cbe2b"
 ],
 "3218": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_pre06/rehearsal/try53.py",
  "881603808cdfaa912b755bd8712c93a2f72d39d2efc44408303618bcd58cd6d9"
 ],
 "3219": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_pre06/rehearsal/gate54.py",
  "79624d16dd36377794e303732588769fb1ec3b42679fbb9978d6607e6a0be7a7"
 ],
 "3220": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_pre06/rehearsal/cut53.py",
  "ff231f7de04baeb04d8a6dc29c8746dbd3841cd2605ec911c85e6be0907a5248"
 ],
 "3221": [
  "cl1328_wf_origin/p12_29h/fit_h/kernels.py",
  "2a4c242db5a662925edef40396f05ff8aba94cfc1697649e0e769f5d1dc4eba9"
 ],
 "3222": [
  "cl1328_wf_origin/p12_29h/fit_h/prepare_h.py",
  "bc2b8967fd29d454370f4093b01d3fddb2f1425fd022114a6b39228244d0ea75"
 ],
 "3223": [
  "cl1328_wf_origin/p12_29h/fit_h/choose_h.py",
  "e3fb02498a43adce10c34e4521acaf30537f11f8fbfc3f87a252839e924d7d28"
 ],
 "3224": [
  "cl1328_wf_origin/p12_29h/wf29h.py",
  "9248866451221e91371a317767aad9471fd6f260e9839745b52af7147d6fb85f"
 ],
 "3225": [
  "cl1328_wf_origin/p12_29h/wire29h.py",
  "b382422f40fe5c7412f467861f8bad19a5566bc87201fc6acc067c0a6fa8853d"
 ],
 "3226": [
  "cl1329_keyan11/primary_29a/p12_29h/intake_h.py",
  "6fc0c1417b226d50b2d924c97a7ab8020e61695eae4dc2c803992d355b5a34bf"
 ],
 "3227": [
  "cl1328_wf_origin/p12_29h/fit_h/verify_h.py",
  "d3c772ee0be500047459d00831eeb77f71c8af66e8e219e74d2a390e58f62caf"
 ],
 "3228": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/common_link.py",
  "78c7ab85c6584dd2a6d46350d4db0847595bd79c4e61b42a458f1fdd2b35c3ae"
 ],
 "3229": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/gate_link.py",
  "8a4e7d03cf71baf05b5d6737f1faef64a65be7dba165d7cb4ad631edbe3d715d"
 ],
 "3230": [
  "cl1329_keyan11/primary_29a/p12_29h/r4/entry_h.py",
  "d8e7301d671fb131f8cf878c5a9b182fa3a6c7e97b9df6b7be8186618f24163c"
 ],
 "3231": [
  "cl1329_keyan11/primary_29a/p12_29h/meter_h.py",
  "d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce"
 ],
 "3232": [
  "cl1329_keyan11/primary_29a/p12_29h/paired_h.py",
  "27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b"
 ],
 "3233": [
  "cl1329_keyan11/primary_29a/block_29g/blocks_29g.py",
  "f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4"
 ],
 "3234": [
  "cl1329_keyan11/primary_29a/p12_29h/CONTRACT_P12_29H.md",
  "9c3cc4afb200d7ad3a3cbc116c3542cc02dc19796b7bc67e122e2c0f8aa24b4c"
 ],
 "3235": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/sample28c.py",
  "19e13011b500fe07774a45f125cb255634926594034ce9306aad220d5c6f2365"
 ],
 "3236": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/pages_link.js",
  "208237703785c27b875429b1f6d598f6292b2bea62916519334cc845ed8bf6e2"
 ],
 "3237": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/student28c.py",
  "e4814ed48b685c015bcdf598c08e0b24fdaded62c9a659d0cc882d6ac23007ca"
 ],
 "3238": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md",
  "f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"
 ],
 "3239": [
  "cl1329_keyan11/primary_29a/block_29g/reduce_29g.py",
  "596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa"
 ],
 "3240": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/sources_i.py",
  "50dcdc66f1b762340ccc6873027f95e18d279f964c04337d83c8389a800fc5bb"
 ],
 "3241": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/records/sources_i.txt",
  "6b73e35f4b0ff80f87a6665c7f8b2763e018e2c165812a728c8f7ec3c4ed4300"
 ],
 "3242": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/autobot_fit_h.py",
  "b0d6405338eaa225d6f9c94584ba22aad86311fba32730674b5ea5daf90e1a49"
 ],
 "3243": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/original_math.py",
  "f1efcd2ee9fc85b5c9091179686e0a2f4e83ebb13fa5d6793b76116ea116e717"
 ],
 "3244": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md",
  "7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752"
 ],
 "3245": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md",
  "5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9"
 ],
 "3246": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md",
  "437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"
 ],
 "3247": [
  "cl1329_keyan11/primary_29a/p12_bridge.py",
  "d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d"
 ],
 "3248": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/book16.py",
  "6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83"
 ],
 "3249": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/gate_i.py",
  "1a796b7d135fb5421cfaa0890407a254b5cd7cef49bf276bf96071cf5b80aea7"
 ],
 "3250": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/worlds_i.py",
  "86b142b20631eb9e070728ebeb2b745f18a0d0ab5f37436f371bbd373e89de2a"
 ],
 "3251": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/port_sources.py",
  "82114ae7a0f54e425fc76d15cd9eca24deedce17c22c7bf5cc4d8dca00c4127f"
 ],
 "3252": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/records/port_sources.txt",
  "2e08609780a3bb0e125ddf3905ef97cfc6aa76cfad32663bafa16f653c2791c4"
 ],
 "3253": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/artificial_i.py",
  "993a976f67d8259aff808ec8e89f8daf78c2c7616b0a926fd5566f0859082b11"
 ],
 "3254": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/verify_worlds.py",
  "8a1a20aa6a8fc78b55cd9ff0d39196da5073d045d5389d44f2e86a4520b66068"
 ],
 "3255": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/PLAN_WORLDS_I.md",
  "38e8cf4e42ab2e4109aec3a3bf5d898714ed4dfa93da8025357a64b98eb4e0e7"
 ],
 "3256": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/CLAIMS_PLAN_WORLDS_I.txt",
  "3f966c662c5d3f759d0060fcc5f9d9ef59334a93a97ba376f6e2279df28560a8"
 ],
 "3257": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/records/gate_plan_i.txt",
  "6f917b61d8b7a9c3079eb4696457a6effb35892c4132d46ab1c82db950287090"
 ],
 "3258": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/records/verify_worlds.txt",
  "1436e21fdc3d3be23efc3526413a951c9ec6cceac81abee76ff8dd3d60f92ef4"
 ],
 "3259": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/weights_i.py",
  "08c4adff64cc61b38f6a0bdfd7719a7dbead65eb75b9dbeb43e3fdecb9dc4906"
 ],
 "3260": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/chain_i.py",
  "91026305205d4f1fe458332b9da1985035d5e1870948fba9b40511cdcdf76949"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)

for n in (3250,3253,3259,3260):raw(n)
import chain_i as c
import numpy as np
from artificial_i import artificial
from types import SimpleNamespace as NS
w=c.w
def read_fake():
    data,view=artificial(w,live_each=2,shift=1)
    return data,view,None

def measure_handoff(cell,out,ids):
    layout=c.link.blocks.prepare(out.rows)
    ck('rows',len(out.rows),30)
    ck('axis',layout.scenes==cell.keys[:-1],True)
    ck('bad support',layout.scenes==cell.keys,False)
    ck('grouping',tuple(sorted(out.groups)),('high','low'))
    ck('three shared',all(x.window.target is y.window.target is z.window.target
                           for x,y,z in zip(*out.held)),True)
    ck('row alignment',all(x.row.scene==cell.keys[i] and x.row.seed==j and x.row.pick==0
        and np.array_equal(x.row.s,x.window.delta[0] if x.row.s_on else np.zeros((30,2)))
        for j,g in enumerate(out.held) for i,x in enumerate(g)),True)
    ck('wrong winner',out.rows[0].pick==1,False)
    ck('fold stream',tuple(out.traces)==tuple((j,a) for j in range(3) for a in range(5)),True)
    ck('student predictions',sum(len(t.student) for t in out.traces.values()),75)
    ck('student outer excluded',all(a not in r['refit'] and r['f'] not in r['refit']
            for (j,a),t in out.traces.items() for r in t.student),True)
    ck('wrong refit',0 in out.traces[0,0].student[0]['refit'],False)
    ck('weights',all(set(t.weights)=={'B','V','J','W','joint'} and
        all((v>=0).all() and v.shape[0]==2 for v in t.weights.values()) for t in out.traces.values()),True)
    ck('F uses student',all(v.loss['F']==c.link.loss(v.row.u-(v.row.direct+v.row.alpha*v.student))
        for g in out.held for v in g),True)
    ck('schedule',np.array_equal(ids,np.random.Generator(np.random.PCG64(20261115)).integers(0,11,(2000,11),dtype=np.int64)),True)
    ck('one-field bad draw',ids.shape==(2000,10),False)
    fixed=c.fixed_bands(cell,out,ids)
    ck('draw count',len(fixed.paired),2000)
    ck('fixed all',fixed.point.shape,(4,13))
    ck('full-support excluded draws',sum(r is None for r in fixed.paired),int((ids==10).all(axis=1).sum()))
    ck('raw held rows',all(np.isfinite(v.errors).all() for g in out.held for v in g),True)
    return len(layout.blocks)

def check_stream(src,bank):
    rows=c.wf_stream(src,bank)
    p=next(rows)
    def bad(label,key,value,reason):
        alt=NS(**dict(vars(p),**{key:value}))
        try:c.check_packet(src.cell,bank,alt,0,0)
        except ValueError as e:ck(label,str(e),reason);return
        ck(label,'accepted',reason)
    bad('foreign tag','tag','07','sequence')
    bad('test becomes full','test',np.ones_like(p.test),'fold')
    bad('changed target','target_mm',p.target_mm+1,'same-bank')
    bad('wrong training support','train_idx',p.test_idx,'train-test')
    yield p
    yield from rows

# Direct analytic inheritance: an added field identically zero, with no active base.
z=np.zeros((4,30,2))
m=np.array([True,True,False,False]); speed=np.array([1,8,1,8])
weights,out=c.weights_i.fit(z,z,z,z,z,z,speed,m)
ck('null inherited',all(not x.any() for x in weights.values()),True)
ck('added wrong coefficient',float(weights['joint'][0,-1])==1.,False)
report={}
try:
    ans=c._job(read_fake,check_stream,report,(('AB','both'),),measure_handoff)
finally:
    print('synthetic measurement',report,flush=True)
ck('job result',tuple(ans),('AB',))
ck('meter',all(row['status']=='ok' and row['tree_peak_rss_bytes']>0 and row['seconds']>=0 for row in report['stages'].values()),True)
ck('wrong meter scope','none/bank' in report['stages'],False)
for n in (3250,3253,3259,3260):raw(n)
print('RESULT: PASS')
