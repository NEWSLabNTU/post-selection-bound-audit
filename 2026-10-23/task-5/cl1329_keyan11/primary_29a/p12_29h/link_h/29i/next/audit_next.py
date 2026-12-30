from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[5]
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
 ],
 "3261": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/verify_chain.py",
  "2be616c7383f9734f77f22c069206e7d25b57080d571f116e5a143e3df2bafed"
 ],
 "3262": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/PLAN_CHAIN_I.md",
  "4eb71c751c23f885c191988cb99aeecd4ddc472eefbc6d5ce2bb96178ae3ac2b"
 ],
 "3263": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/CLAIMS_PLAN_CHAIN_I.txt",
  "c57645a3c511af99dc4e64470ac9b9ca981238c6a62da4553bae906785b49223"
 ],
 "3264": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/records/gate_chain_i.txt",
  "ca2d282a48c5a3bf881bc82f285caa232ccc5c531fc5a315b9106d50f7586c52"
 ],
 "3265": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/records/verify_chain.txt",
  "c067133fe4d34452a7206b2b9c384bac85f7afe2fc033e608e79fd74e65700c9"
 ],
 "3266": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/autobot_i.py",
  "a6b853f4e3b3030055d6302f7638fe6a9cca3e8e608aa96d6511f68ab1d6682f"
 ],
 "3267": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/check_autobot_fit_h.py",
  "9c4e734d21a11f294489863e5f1a6d7f110e5970b0766c40b5e3f761218c2374"
 ],
 "3268": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/ab_source_i.py",
  "5d3dc8f3ef9c76e743e26027a46c434233cae8ef7c506172fc4b551d5dd2921a"
 ],
 "3269": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/records/ab_source_i.txt",
  "ecb79f17c59153df3ab1d026311f118028a11fbc7341c53ac685ece88a39dec8"
 ],
 "3270": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/HANDOFF_AB_P12_F0_SPLIT_29H_r2.md",
  "e1f79f70bf9e206d9a233879fc0c887bec2ec7c0af605807b5c8c2cf1d7a6ffa"
 ],
 "3271": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/CLAIMS_HANDOFF_AB_P12_F0_SPLIT_29H_r2.txt",
  "0dac5a691484ef7e2aa8786b2c38f1af331c7f10990a252f29cda0a733954c4e"
 ],
 "3272": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/ab_views_i.py",
  "1937b1e40e779ffd3806e5202b94fe6c0106b2b9a4e381db260bc2eeb0b4e7fd"
 ],
 "3273": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/records/ab_views_i.txt",
  "6e4612afb909e68515588debb072cb76cbfed71abdd9a980df1074820175a51b"
 ],
 "3274": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/HANDOFF_AB_P12_29H.md",
  "2cfd093645709ea712a01cc58f413a453304985e6adfff5649adf2cbb6d1c98b"
 ],
 "3275": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/autobot_f0_supports.py",
  "975ceb0639106b93cb53f55f5571ec441d0a459812715e6c2b2c810307f9d284"
 ],
 "3276": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/ab_binding_i.py",
  "b964eb1b407d3ac90bedb3d2fa21178a84feec7a9dc1393e6009a76fe5670659"
 ],
 "3277": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/records/ab_binding_i.txt",
  "00e8cd50bbc05c2f961c5fd865a9f74fa05c2436f46d2492a8bf154646db768b"
 ],
 "3278": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/autobot_p12.py",
  "491c2e24c3e9db752ea0a43b7bd7742f17b64ae05486bab8bc7c12d9f9d5d365"
 ],
 "3279": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/verify_ab_i.py",
  "5296f05c73d2421fc0115b38778b3728265112343c984173feb24143b509155f"
 ],
 "3280": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/PLAN_AB_I.md",
  "0d31a68619c83f4794b2e28e4c30de075cd638cdb2020c5b21aecfb9cb42418f"
 ],
 "3281": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/CLAIMS_PLAN_AB_I.txt",
  "9b9dd34c4725d0fdf2d9493d0813e4f50b6874cb0bcb1cf2cc509b2a768358dd"
 ],
 "3282": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/records/gate_plan_ab_i.txt",
  "dcca3370bfa6f8807906f935d6681a2699d59e72f612895653962ea5a9b2e8c4"
 ],
 "3283": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/records/verify_ab_i.txt",
  "5ec1f8e566943b6360c1c098f0451c701c7a1e43db6dd10deae89ab040d3811c"
 ],
 "3284": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/pages_i.js",
  "56ccac87498d5e1ede5f2f4db0be898003c0d412b0bd3f69d3703da793b3b322"
 ],
 "3285": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/records/session_i.json",
  "0098a9823dcdf944164cbabd3bb05109e5112b85b793ec05d87ef9ad28f3062e"
 ],
 "3286": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/exact16.py",
  "377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc"
 ],
 "3287": [
  "cl1329_keyan11/primary_29a/shared/shared_target.py",
  "1d8c5994041b056cddb6510615a5f78bb9982a71b65b0aa1cf21b98f3edd7361"
 ],
 "3288": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/plane_29d.py",
  "2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71"
 ],
 "3289": [
  "cl1329_keyan11/primary_29a/p12_29h/r4/reduced_h.py",
  "6904fd4f76ad5d0f93dd4dd6e10ae1624941a16e573771655640bc69ea492b3d"
 ],
 "3290": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl240_core.py",
  "00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40"
 ],
 "3291": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl243_core.py",
  "5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8"
 ],
 "3292": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl244_core.py",
  "97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c"
 ],
 "3293": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl245_core.py",
  "d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb"
 ],
 "3294": [
  "cl279_womd_analysis_port/port/analysis_core.py",
  "7f1d6e0349f81cf6af88cc50285bd141653e4ee1f1f3b572018a802ecba66267"
 ],
 "3295": [
  "cl958_reviewer_tools_v6/r3/commit_gate.py",
  "784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb"
 ],
 "3296": [
  "cl958_reviewer_tools_v6/r3/review_rules.py",
  "1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505"
 ],
 "3297": [
  "C:/Users/12254/.codex/skills/research-core/SKILL.md",
  "2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
 ],
 "3298": [
  "C:/Users/12254/.codex/skills/research-analysis/SKILL.md",
  "c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
 ],
 "3299": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/audit_i.py",
  "7243ceb850b4c3e0fb1c7df8151026fee1a02bf4f29129d1dab27a9a5166d4fa"
 ],
 "3300": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/records/audit_i.txt",
  "c9fd07d4d9eacb288d5f202dfbed6cb4ea6bb1e1f78f5975bee12c9cf1b9f5f8"
 ],
 "3301": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/records/premises_i.tsv",
  "ba4bfd0081d43a2cbc79873250e1a785d2ee2eeb74294befcf9901c712ed4f97"
 ],
 "3302": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/HANDOFF_COMMON_29I.md",
  "1f57b3fa297f3af4c91b5fb7198d56a892ddbcd09a9ac13b80ff78618b95b04d"
 ],
 "3303": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/CLAIMS_HANDOFF_COMMON_29I.txt",
  "204567afc85419080c5bc49a50e2294aa85653922cc2f70cbd52d58cbcce788f"
 ],
 "3304": [
  "cl_mainline_coord_resume_20261226/takeover/P12_COMMON_FULL_29I.md",
  "519c86dcd90cf432cc8892f370e41ddac9bd4aa86b84af46185067e99b4af439"
 ],
 "3305": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_COMMON_FULL_29I.txt",
  "c53d595d0724e724c8958038d197ad57a1edd44497b206ea9d8a556d23efc4f9"
 ],
 "3306": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/HANDOFF_AB_ACTIONS_29I.md",
  "5e50deaf5285be75112327bbf8a9ee3fedc2cce8b91800efd5c5254f7970f2b8"
 ],
 "3307": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/custody_i.py",
  "771c4273f6e1fb41dbd95d15306e0f689e5b458aba846beb98b173926fbaa7d6"
 ],
 "3308": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/autobot_actions_29i.py",
  "96b31e4d3e78b380c98e68c8386c9c937c91ac057f3bd6ab97263b5f962af2b0"
 ],
 "3309": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/zero_next.py",
  "4b60fba63cab71b660ba1f14f38304907be8865477063e29bb982e1c4b464060"
 ],
 "3310": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/zero_next.txt",
  "4e1bd559f389b71d7cf20024d8f157059cc8ae9a16f604b542213644fefa8deb"
 ],
 "3311": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/CLAIMS_HANDOFF_AB_ACTIONS_29I.txt",
  "aedab41bfd75663297f8f947d8a1c5444a381bdcfcd9fa411611787d725a6faf"
 ],
 "3312": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/port_i.py",
  "327040f12837c77ba4f56154c6d0945e01831bc08646522fe49332e8e27ed98c"
 ],
 "3313": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/original_selection.py",
  "cf165c9e143ced55fa2ecada535bcbb35ab85309ac196a5f772e645bb8556bb2"
 ],
 "3314": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/ports_next.py",
  "06d4145cceadcc20f95d657667f9824392356250a9cff928b3b9d6cb49bdee6b"
 ],
 "3315": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/ports_next.txt",
  "9d05cb92f0cbc7852ad4139efa9ba0ce56d3dcf04f1f00b861f99d604798f1d9"
 ],
 "3316": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/boundary_next.py",
  "caca22f832333b30d8046c5384bea4702955ebc9a31afd371bdeae64ac959b9b"
 ],
 "3317": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/boundary_next.txt",
  "5878cc967cddb89209fee49ba768e3be0276a20224e9eaf99944951a4e0cd0e2"
 ],
 "3318": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/gate_next.py",
  "2d14abf45f9c076c2be93a2bf0c83c5e59e962bb02113cdf42039a28fbcfbf16"
 ],
 "3319": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/measured_next.py",
  "6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b"
 ],
 "3320": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/new_world_test.py",
  "5f64f84ddc8e31c14805fa13f7c102f9bcee0a2748ee44a5bef3dfd293355f5a"
 ],
 "3321": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/wait_next.py",
  "48653486d0f1d9bd5b6c5293542fc7a440953d702c585aeb7dde2781c122551f"
 ],
 "3322": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/PLAN_PROFILE_NEXT.md",
  "2ecaa70f062cb80a18530e940573dcfcc290f1dca95418c45b66d20f4808fa63"
 ],
 "3323": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/CLAIMS_PLAN_PROFILE_NEXT.txt",
  "59469d73022ac526c1c66a7870b378c9745ae601b490ec05d25a2e8f48273367"
 ],
 "3324": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/gate_profile_next.txt",
  "bd4b4859b952b88e29660470078f30df5c3b7e830de56824a24f9aab16e14a66"
 ],
 "3325": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/wait_next.txt",
  "2da2667fa770a68cb64ba37633ee81a58e2487d2d55da07d52d480dba31e9322"
 ],
 "3326": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/ab_collect.py",
  "8bc785784ce766080373772c4e79e3d356535b529ae4638a38d70cfbadf6e19d"
 ],
 "3327": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/autobot_next.py",
  "5b2f8e7e1f5959dc88da59e47e54a3b1bf00c98aa75659e0ab55f3b7b70bcc31"
 ],
 "3328": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/verify_packets.py",
  "36bf0a8aae503892056bdd760a07473f4da730ab56d6dc4e1359c65a0ba946df"
 ],
 "3329": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/PLAN_PACKET_NEXT.md",
  "c684a84faa1900dee9f353d0c80ce9b30dc0d80e930252864eeb3e1141872567"
 ],
 "3330": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/CLAIMS_PLAN_PACKET_NEXT.txt",
  "ac30925fd1361e1cf713a8f3529aea56a88f5914bc2ef19d1eb7a9d866feb3e8"
 ],
 "3331": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/gate_packet_next.txt",
  "e1369e21cf83b19dd5fb2a545797d7e1d608ab4996afccd1612eec831d7cecc7"
 ],
 "3332": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/verify_packets.txt",
  "ec7bbe07de523a25f557984d17cfc9bf1e3c456d3bd178656b6923982eb1594d"
 ],
 "3333": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl248_core.py",
  "2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de"
 ],
 "3334": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl253_core.py",
  "e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2"
 ],
 "3335": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl259_core.py",
  "1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68"
 ],
 "3336": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/stand_in.py",
  "98a2b487b196ed68afbcd8db83f0528867b8ee505f4232a2c5e5e48aaa03f814"
 ],
 "3337": [
  "cl162_policy_pipeline_code/code/cl162/core.py",
  "44d0ecd497666e39da15241f794acdd37fc676ac73e54ea621d8b1ce041e1eca"
 ],
 "3338": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/raw_stage.py",
  "ead70bf2d2af69985cf42b914fbe9d90fd28cdeca5750169717d1a3743f25fc3"
 ],
 "3339": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/raw_stage.txt",
  "6147e5e403679552a9060c15aa24b91fe94bb7ece9592d7e04774a92bec9f132"
 ],
 "3340": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/REPAIR_STAGE_NEXT.txt",
  "7433a047253905847323c4c0179c987ca0d3f83dbfcf027e67b7371b0cb26239"
 ],
 "3341": [
  "cl_mainline_coord_resume_20261226/takeover/P12_AB_COLLECT_29I.md",
  "a88fd5e18b1d156022603dea1c3614a6fd18996743cfeecf6715a2321ad77bfa"
 ],
 "3342": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_AB_COLLECT_29I.txt",
  "ee773477ee6860366041d6d8c3a536dfc73afa12e37e595fd9a7488d6b7de1f7"
 ],
 "3343": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/zero_stage.py",
  "17ce104065d6b6259c1dd4916c42c6610874f6d865a814430cb113a4c1f5c78f"
 ],
 "3344": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/zero_stage.txt",
  "ab548d439ee5a90f12a3ee1bfd7d56cf6342b19c24f82f8e7fe706318e18a9bf"
 ],
 "3345": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/counts_stage.py",
  "e878308acdda566a33f75e2686277c5ed1facf5f8bbbcca47740ad64d0e2ad04"
 ],
 "3346": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/counts_stage.txt",
  "52539e80c33fe57019e01a74321576ea04bbbe932f5a40ba96d9fe37eccfebde"
 ],
 "3347": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/raw_for.py",
  "71ebb71dad266bb5d6ab3946d4ddbb21f053321ab3df6cc6d5751708dc928faf"
 ],
 "3348": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/raw_for.txt",
  "a8776c25a4a93f1d2d9d1fa3ca36fbf20bcbed3bfb195526f5b9c822a13231bd"
 ],
 "3349": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/stage_r2/records/repair_reason.txt",
  "c55202696cae95c2888683b0f5cbbd1c31b425d796c54704e949ba0013face8a"
 ],
 "3350": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/stage_r2/counts_stage_r2.py",
  "0843addc1d13e96e1cebac364e764870207579864d90244583430da51787583d"
 ],
 "3351": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/stage_r2/records/counts_stage_r2.txt",
  "8318872a8f72a8ff5eace4993a1ec2eef0d45b8c6a14ecb0b2aa8442d9306ebe"
 ],
 "3352": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/stage_r2/ab_collect_r2.py",
  "9cc86888907f7f932c53e1bd7b12ddb9089edbd0697d79c97c0c2ae425de2e33"
 ],
 "3353": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/stage_r2/autobot_next_r2.py",
  "241d0b7074afa11e3921f2125296d4752d2e7f8fd5f038a4e8c22468a295c82c"
 ],
 "3354": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/stage_r2/verify_packets_r2.py",
  "c7958c8a23b816568dbaeb4c439fc15e99e82de3ed9c80aa81ca841763edfd4d"
 ],
 "3355": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/delta_stage.py",
  "da364b4cbe4cb9811beef68e709f92644cc7446e07296b74dbefb1e0d25f8beb"
 ],
 "3356": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/delta_stage.txt",
  "7e235d3fad0d593b1428c458e5f531fb6f46c3459f0e7dce42066e07eb7dc985"
 ],
 "3357": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/stage_r2/records/changes.diff",
  "b017cadef2141463462042ea0792132ec5f22643addc376cf94d94d27966cbe4"
 ],
 "3358": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/PLAN_STAGE_NEXT.md",
  "5ed4a6e862a7663ea904b5f02f0481f37ae7cad2f140e9c15b5caa39b5220bbf"
 ],
 "3359": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/CLAIMS_PLAN_STAGE_NEXT.txt",
  "7bb0d7e36690d5d1be54343025819c9994c9e4eb69db22aa7085a484a867005a"
 ],
 "3360": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/gate_stage_next.txt",
  "b8d1b36bbcb7aaaaebb0040756258a603837d3441b20f11b773fdfdc00c68134"
 ],
 "3361": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/stage_r2/records/verify_packets_r2.txt",
  "039ff2b0283b18128ef98d1b0b4790028f14d98e6011c5cb9582de5d3faabd30"
 ],
 "3362": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/inventory_next.py",
  "1790971a6da81e8dc6a3bfedaabfc0dd1e5bb82c6b1f8b43b8c3294ca027a716"
 ],
 "3363": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/inventory_next.txt",
  "92ee352e168b899937b87b81f4a284f6efa3fcd8418fb9bcbec157a2977e7b4d"
 ],
 "3364": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/delta_next.diff",
  "0f3c74e90c010ec05ddcb8f69e93bdcdb59bcccae3fe4512d255e823fc33b6f6"
 ],
 "3365": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/deps_next.tsv",
  "4c7e7ada176354f2fd2a99a6c589f794feda57b57f5c7cada7dbaa9c5bd99d01"
 ],
 "3366": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/pages_next.js",
  "f835ae04e6c9306a6416cdc85aafb7b3d9a46d8b4fa0f36163a4b7ad35ce7f96"
 ],
 "3367": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/session_next.json",
  "4c97d7e50f98a0f529edc3cb52ca93a08363d3dd374a5a2bdc74e155b7bc6782"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import re,json,ast,platform,sys,importlib.metadata as md
rec=json.loads('\n'.join(raw(3367)))
ck('Codex own thread',rec['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('first turn',rec['first'],rec['turns'][0])
ck('collector pre post',rec['collector'],dict(before=ref['3366'][1],after=ref['3366'][1]))
ck('oldest page',rec['pages'][-1]['more'],None)
print('SOURCE',rec['source'],'turns',rec['turns'],'pages',len(rec['pages']))
for pkg in ('numpy','scipy','psutil'):print('library inventory',pkg,md.version(pkg))
print('python',platform.python_version())
items=[it for page in rec['pages'][::-1] for it in page['items'] if it['type'] in ('commandExecution','fileChange')]
ck('nonduplicate event ids',len(set(it['id'] for it in items)),len(items))
cmds=edits=0
bad=[];other=[];outside=[];opened=set()
rx=r'(?i)(?<![\w.-])(?:rm|del|erase|rmdir|rd|mv|ren|kill|format|scp|sftp|ssh|netsh|ssh_log\.py|sudo|curl|wget|Remove-Item|Rename-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|Start-Process|Invoke-WebRequest|Invoke-RestMethod|Invoke-Command|git\s+(?:clean|reset|push|checkout|restore))(?![\w.-])'
base=T/'cl1329_keyan11/primary_29a'
for i,it in enumerate(items,1):
    if it['type']=='commandExecution':
        cmds+=1
        cmd=it['command'].split(' -Command ',1)[-1]
        matches=re.findall(rx,cmd)
        if matches:bad.append((i,matches))
        if it['exitCode']!=0 or it['status']!='completed':other.append((re.findall(r'python -B -X utf8 ([a-z_]+\.py)',cmd),it['status'],it['exitCode']))
        if "Out-File" in cmd and ('-NoClobber' not in cmd or 'records/' not in cmd):outside.append(i)
        hits=re.findall(r"[\w./-]+\.(?:txt|py|md|js|json)\b",cmd)
        opened.update(Path(x).name for x in hits)
        print('command',i,it['id'],it['exitCode'],sorted(set(hits)),matches)
    else:
        for ch in it['changes']:
            path=Path(ch['path'])
            kind=ch['kind']['type']
            opened.add(path.name)
            if kind!='add' or not (path.is_relative_to(D)):outside.append(i)
            edits+=1
            print('file',i,it['id'],kind,path.relative_to(T))
ck('nonzero or incomplete',other,[(['verify_packets.py'],'failed',1),(['counts_stage.py'],'failed',1)])
ck('destructive or remote matches',bad,[])
ck('other patch or unguarded output',outside,[])
print('events',len(items),'commands',cmds,'additions',edits)

used=[3202,3203,3221,3222,3223,3224,3225,3226,3228,3230,3231,3232,3233,3235,3237,3238,3239,3242,3243,3245,3247,3248,3249,3250,3253,3259,3260,3266,3275,3278,3286,3287,3288,3289,3290,3291,3292,3293,3294,3295,3296,3297,3298,3302,3303,3304,3305,3306,3307,3308,3309,3310,3311,3312,3313,3314,3315,3316,3317,3318,3319,3320,3321,3322,3323,3324,3325,3326,3327,3328,3329,3330,3331,3332,3333,3334,3335,3336,3337,3338,3339,3340,3341,3342,3343,3344,3345,3346,3347,3348,3349,3350,3351,3352,3353,3354,3355,3356,3357,3358,3359,3360,3361,3362,3363,3364,3365,3366,3367]
tool={3202,3249,3295,3296,3297,3298,3309,3314,3316,3318,3338,3343,3345,3347,3350,3355,3362,3366}
def section(n):
    if n in tool:return '工具'
    if n in (3302,3303,3312,3340):return '背景'
    if n in (3304,3305,3310,3203):return '前提 §1'
    if n in (3364,3365,3363):return '前提 §2、3、4'
    if n==3367:return '前提 §5'
    if n in (3306,3308,3311,3313,3242,3243,3245,3266,3275,3278) or 3290<=n<=3294 or 3326<=n<=3361:return '前提 §4'
    if n in (3253,3238,3317,3288,3259,3232,3239,3320,3321,3322,3323,3324,3325):return '前提 §3'
    return '前提 §2'
rec_lines=['code\trole\torigin\tpath\tsha256']
for n in used:
    p,h=ref[str(n)]
    origin='session item' if Path(p).name in opened else 'supplement: internal or bound source'
    if n==3367:origin='supplement: collector output'
    rec_lines.append('\t'.join((str(n),section(n),origin,p,h)))
    if D in (T/p).parents:
        lines=raw(n)
        if n in (3310,3315,3317,3324,3325,3331,3332,3339,3344,3346,3348,3351,3356,3360,3361,3363):
            status=1 if n in (3332,3346) else 0
            ck(str(n)+' exit tail',lines[-1],f'exit observed {status} expected 0')
            if n in (3325,3351,3361):ck(str(n)+' result',lines[-3],'RESULT: PASS')
        if n in (3323,3330,3359):ck(str(n)+' receipt',lines[-1],'RESULT: PASS')
print('manual review: unlisted shell tokens',sorted(opened-{Path(ref[str(n)][0]).name for n in used}))
print('uncovered: V8 calls, system libraries, internal program I/O and later events, supplemented by handoff')
with (R/'premises_next.tsv').open('x',encoding='utf-8') as f:f.write('\n'.join(rec_lines)+'\n')
print('premises',len(rec_lines)-1,hashlib.sha256((R/'premises_next.tsv').read_bytes()).hexdigest())
print('RESULT: PASS')
