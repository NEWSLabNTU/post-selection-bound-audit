from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[6]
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
 "3202": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "3203": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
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
 "3228": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/common_link.py",
  "78c7ab85c6584dd2a6d46350d4db0847595bd79c4e61b42a458f1fdd2b35c3ae"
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
 "3235": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/sample28c.py",
  "19e13011b500fe07774a45f125cb255634926594034ce9306aad220d5c6f2365"
 ],
 "3237": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/student28c.py",
  "e4814ed48b685c015bcdf598c08e0b24fdaded62c9a659d0cc882d6ac23007ca"
 ],
 "3239": [
  "cl1329_keyan11/primary_29a/block_29g/reduce_29g.py",
  "596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa"
 ],
 "3242": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/autobot_fit_h.py",
  "b0d6405338eaa225d6f9c94584ba22aad86311fba32730674b5ea5daf90e1a49"
 ],
 "3243": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/original_math.py",
  "f1efcd2ee9fc85b5c9091179686e0a2f4e83ebb13fa5d6793b76116ea116e717"
 ],
 "3247": [
  "cl1329_keyan11/primary_29a/p12_bridge.py",
  "d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d"
 ],
 "3248": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/book16.py",
  "6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83"
 ],
 "3250": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/worlds_i.py",
  "86b142b20631eb9e070728ebeb2b745f18a0d0ab5f37436f371bbd373e89de2a"
 ],
 "3259": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/weights_i.py",
  "08c4adff64cc61b38f6a0bdfd7719a7dbead65eb75b9dbeb43e3fdecb9dc4906"
 ],
 "3260": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/chain_i.py",
  "91026305205d4f1fe458332b9da1985035d5e1870948fba9b40511cdcdf76949"
 ],
 "3266": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/autobot_i.py",
  "a6b853f4e3b3030055d6302f7638fe6a9cca3e8e608aa96d6511f68ab1d6682f"
 ],
 "3275": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/autobot_f0_supports.py",
  "975ceb0639106b93cb53f55f5571ec441d0a459812715e6c2b2c810307f9d284"
 ],
 "3278": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/autobot_p12.py",
  "491c2e24c3e9db752ea0a43b7bd7742f17b64ae05486bab8bc7c12d9f9d5d365"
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
 "3307": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/custody_i.py",
  "771c4273f6e1fb41dbd95d15306e0f689e5b458aba846beb98b173926fbaa7d6"
 ],
 "3308": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/autobot_actions_29i.py",
  "96b31e4d3e78b380c98e68c8386c9c937c91ac057f3bd6ab97263b5f962af2b0"
 ],
 "3313": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/original_selection.py",
  "cf165c9e143ced55fa2ecada535bcbb35ab85309ac196a5f772e645bb8556bb2"
 ],
 "3318": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/gate_next.py",
  "2d14abf45f9c076c2be93a2bf0c83c5e59e962bb02113cdf42039a28fbcfbf16"
 ],
 "3319": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/measured_next.py",
  "6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b"
 ],
 "3321": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/wait_next.py",
  "48653486d0f1d9bd5b6c5293542fc7a440953d702c585aeb7dde2781c122551f"
 ],
 "3325": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/wait_next.txt",
  "2da2667fa770a68cb64ba37633ee81a58e2487d2d55da07d52d480dba31e9322"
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
 "3352": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/stage_r2/ab_collect_r2.py",
  "9cc86888907f7f932c53e1bd7b12ddb9089edbd0697d79c97c0c2ae425de2e33"
 ],
 "3353": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/stage_r2/autobot_next_r2.py",
  "241d0b7074afa11e3921f2125296d4752d2e7f8fd5f038a4e8c22468a295c82c"
 ],
 "3365": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/deps_next.tsv",
  "4c7e7ada176354f2fd2a99a6c589f794feda57b57f5c7cada7dbaa9c5bd99d01"
 ],
 "3371": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/HANDOFF_FULL_NEXT.md",
  "a3ca0be1a7e206e6f5a2099b93bdd3ce397496d109dc1dca3320494c934fe29e"
 ],
 "3372": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/CLAIMS_HANDOFF_FULL_NEXT.txt",
  "db5675fbcc081cdb9337931799f6972d14523589846cbdd680c80b64a92360a1"
 ],
 "3374": [
  "cl_mainline_coord_resume_20261226/takeover/P12_SUPERVISOR_29I.md",
  "6526072681b558be9a5c4d28a2b7613b41c3f46c8b19e614d1360a7ae4350eaa"
 ],
 "3375": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_SUPERVISOR_29I.txt",
  "af3b989ee4edb7acd0c38f95f561dbeaad7950105f52c6d22ad1252aa4b31516"
 ],
 "3376": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/zero_sup.py",
  "3790dd777e1367daac3dbbb5aaa42b636d16a8b018be160f646503f25b8f70a6"
 ],
 "3377": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/zero_sup.txt",
  "307347ea54f402976e66828e499ad387ffc297eb64b22f7b44096b28f3e04feb"
 ],
 "3378": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/scope.txt",
  "01940030392a89c83b2681f0e77ad92debef5e3f0b8a94a326eff6d51a2b7d93"
 ],
 "3379": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/HANDOFF_AB_LIVE_AND_S0_29I.md",
  "7990e4f716b205954ce37a3e960ee2dd68c341ebf82a39670b48f1d062249b0f"
 ],
 "3380": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/scope_sup.py",
  "2c12a28b0609674b6631fb048f35b530f3cdd1efe1e0581bbda3580827969659"
 ],
 "3381": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/scope_sup.txt",
  "4739c54b1db585d7a32f6b67883e4cd6cd2b2f40f46ac6fb4c54f34941a325d0"
 ],
 "3382": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/autobot_source_29i_r2.py",
  "d1531c99765a691e1dc28168a5a71d82fde532e1802c097f8da89f1a1acca065"
 ],
 "3383": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/rebuild_s0_29i.py",
  "79deaa1cb487e2f09ff4793592397e88b00de0c06a5e33727bcd5ed0f1d1e3b3"
 ],
 "3384": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/adapters.py",
  "3e3383f56c7bec8f6c9d7f9d8b02c2e69d5b063ec130808bd0b1107dc1b5e481"
 ],
 "3385": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/autobot_parent_s0_29i.py",
  "bdac8bcf33b0d79e572e8c4e695100b876ac469686a0f57d08f7fb911a002100"
 ],
 "3386": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/features.py",
  "3f5a04e2c8c6d16cb525d99a9da9b64a596d2dc4186195397d11decfde4346e3"
 ],
 "3387": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/autobot_parent_29i.py",
  "35503c677dbbabbc54726e10d77cf5123ea57123d1c08bb005e67f26131a3d7f"
 ],
 "3388": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/parents_sup.py",
  "99aa2ccdf14b51db16d4df61b020b646122f0762ca37d5e812b5008272340d06"
 ],
 "3389": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/parents_sup.txt",
  "7a8e9271f8be9ae0a00e3397b935a97dbdaca34f2e4f7b15c3a8a351c0a82fd7"
 ],
 "3390": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12.py",
  "1c156cde22c97b74b9c5410ffdaa94ef8990a3bf6d917a132050e6779debfaad"
 ],
 "3391": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/gate_sup.py",
  "2fe436de7dfc992158ec960021830ce28fcb53cc73cc80a092533d5ec27c5382"
 ],
 "3392": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/manifest_sup.py",
  "d9fa2db6f257984bda79ab87dd524de6b094951aee7cb53ad544d49c59e05fbb"
 ],
 "3393": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/manifest_sup.txt",
  "90df76eb17fd9f03d13e01630ad14c4344912daffd43db2900d72081be30708d"
 ],
 "3394": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/runtime_sup.tsv",
  "d6e513fd80cc0ad9fb77eceb40d0908b17ece22d3dd0531c4e8c7fd40d2c7a22"
 ],
 "3395": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/added_sup.diff",
  "79c9cfba17346bcb00810129840c9c565f9f6be15a0c8ed72608f1bb457e6ab2"
 ],
 "3396": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/PORT_SUP.md",
  "92c38c34cf009f10d3909398738e2dc2a389e54449ab125ad260504c87fc2cd4"
 ],
 "3397": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/CLAIMS_HANDOFF_AB_LIVE_AND_S0_29I.txt",
  "35ce2664aa455616f3ea3b370d6c16b9ae83258670fa28d0fe745c56829d0d8b"
 ],
 "3398": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/zero_port.py",
  "f37c7d25da26b3f88b6d207acfbe318d331bae22cb038bbac3482dbb9c374167"
 ],
 "3399": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/zero_port.txt",
  "60454c2ecc8c4e77ab6f5af594ec9ae23a3535fa5067c551e945bad801f30dfb"
 ],
 "3400": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/PORT_SUP_FIXED.md",
  "21f9199d5b57c7ff5ce4ff5ec5854eda62fdc2ca221c5776a6c385c91e0f342b"
 ],
 "3401": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/CLAIMS_PORT_SUP_FIXED.txt",
  "642f31ddf023f644742a2e1ecb399b35cf8b548e41c76ce2d8b55ec262030084"
 ],
 "3402": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/gate_port_sup.txt",
  "97a5db44229d45f3a840545ce27f40fb3417809c305edd21274b3a876f8a84e7"
 ],
 "3403": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/standin_sup.py",
  "f88c3d965875be22c141ce0bb0fded1b7fc73fd79a4a4816ab6998d6af34fd5b"
 ],
 "3404": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/next/owner_next_r2.py",
  "c55c529788c4d52638dc1a7d188ab50b1a9f3b5943e4458e976c21778b650ba8"
 ],
 "3405": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/zero_hook.py",
  "497823d9e00da59319b04bd54a2a9aeb42912b523e950b97884f8b0e595d5bab"
 ],
 "3406": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/zero_hook.txt",
  "b3a2effdfe74562dcdde26228ad5d1ca56fbf195c2ba26a11f312aad3d8564c5"
 ],
 "3407": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/wf_shape.py",
  "8c1f728ce32bd35e86e2d26b1fbb691b64ed83be9c3b29b37d542eee7939b2f9"
 ],
 "3408": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/wf_shape.txt",
  "711867fecd9d063160caec7b3e8255b7bd8fb1884a7d2acd9a39f82c974897ee"
 ],
 "3409": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/audit_child.py",
  "140be58b6d9c200181addf94e0b60dd782b417c756464dceb30be81300dec9b9"
 ],
 "3410": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/probe_hook.py",
  "5cfe6933e7fa2341f08ec94b167affd0aecf64456b9558b26960cfda2591436c"
 ],
 "3411": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/PLAN_HOOK_SUP.md",
  "29f5ec20df7789166c4c5c8d920397ccf6e56d647015bc722b5549851b67574a"
 ],
 "3412": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/CLAIMS_PLAN_HOOK_SUP.txt",
  "d315355c2d4c0eab22e38c6d0b2737c22f9c02a4f63f18a1bc20abbf5062ad5f"
 ],
 "3413": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/gate_hook_sup.txt",
  "a906c1d4f6a904744df68642f0d3b564b7e8d1e7ef7cb14c18ad35d2970e7022"
 ],
 "3414": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/probe_hook.txt",
  "9b50ad573c0bd9b1c7364ac7672a3b1c1c8fd52fe4aaf82795be9a0bb01c9ef7"
 ],
 "3415": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/editor_first.txt",
  "a018573e2712470745379d12e0ce68633f62926dbfcbe2d4eafc32008018204e"
 ],
 "3416": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/editor_shape.py",
  "c9358d11e18ad11214d94deafad5e2f6ecee48f950cbdfb3af747a22ff5ec16c"
 ],
 "3417": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/editor_shape.txt",
  "948a0887efcaebd2721de45c797f756079667eafbbec2fe541b79f6d9c9d30c9"
 ],
 "3418": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/OPEN_ORDER.txt",
  "b4095ea240c4149409d506a355b317a99844f0baa4259661390eaed78cd5b414"
 ],
 "3419": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/editor_fixed.js",
  "bdfb5ba86c41def66b647fb27d5c4639ef3e8f3a1ca1c692eeda4ff2e800de21"
 ],
 "3420": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py",
  "ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e"
 ],
 "3421": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/audit_child_open.py",
  "cb1a88ac50e50c72c55866711e74c5606f11b3a724ef45a109c504eff7eaf3c1"
 ],
 "3422": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/standin_sup_open.py",
  "b653a4d3584690a610ffafef45229c375c1bdcb41fb194d3df4af2e4ac6e90e1"
 ],
 "3423": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/diff_open.py",
  "df8e9f81bbaaae941ba9af08c51f6e89225b8c5536c9ccdacf7f2019a0960f85"
 ],
 "3424": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/diff_open.txt",
  "acdda5ec0eb0622863128c96f35951e25aede3589ff2a530db6bfd0a2a680a04"
 ],
 "3425": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/open_order.diff",
  "832cecd84b04ffa3c243d5fd71972ee397c7cabaf20560cbd0d91a521a0d5086"
 ],
 "3426": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/runtime_open.tsv",
  "bf3f4c1e7d95d035240cabd4998026e9c778f14c0bf745070f7510ca14e5af33"
 ],
 "3427": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/check_sup.py",
  "6f8bd804280ffba9335b81f747f191f1c36cddd4069434bf0b1c5bf5b2cc8d74"
 ],
 "3428": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/PLAN_SUP_OPEN.md",
  "8d771baa170a1176795c8f022f0ac0ca0c8028fe796b2009dd77159265a59081"
 ],
 "3429": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/CLAIMS_PLAN_SUP_OPEN.txt",
  "2f99eea312ab5e21f791f2d3171dc5af0b3e2964b569a54914cbf4c55c3b5dcc"
 ],
 "3430": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/gate_plan_sup.txt",
  "6b6e94c785cba3923923d588bc3544534028398e32e873575e4d81562f5f1ab4"
 ],
 "3431": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/check_sup.txt",
  "702da5bd4c0b9758609b5180c04ba7e01bd91421446fef4a53cd783e79dfe7cc"
 ],
 "3432": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/pages_supervisor.js",
  "77fb6bd3b21de2918ea62e388e31fb75a37402cb40155bddb91b09ebbb56cde6"
 ],
 "3433": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/session_sup.json",
  "20f8d96bb5f6b1569f3a9a76da2d42dec43cbf83564fe1cddcb2892d6f3fc643"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import re,json,ast,platform,sys,importlib.metadata as md
rec=json.loads('\n'.join(raw(3433)))
ck('Codex own thread',rec['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('first turn',rec['first'],rec['turns'][0])
ck('collector pre post',rec['collector'],dict(before=ref['3432'][1],after=ref['3432'][1]))
ck('oldest page',rec['pages'][-1]['more'],None)
print('SOURCE',rec['source'],'turns',rec['turns'],'pages',len(rec['pages']))
for pkg in ('numpy','scipy','psutil'):print('library inventory',pkg,md.version(pkg))
print('python',platform.python_version())
items=[it for page in rec['pages'][::-1] for it in page['items'] if it['type'] in ('commandExecution','fileChange')]
ck('nonduplicate event ids',len(set(it['id'] for it in items)),len(items))
cmds=edits=0;changes=[]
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
            if kind!='add':changes.append((kind,path.name,ch['kind'].get('move_path')))
            if not path.is_relative_to(D) or kind not in ('add','update'):outside.append(i)
            edits+=1
            print('file',i,it['id'],kind,path.relative_to(T))
ck('nonzero or incomplete shell commands',other,[])
ck('only one draft edit',changes,[('update','supervise_p12.py',None)])
ck('destructive or remote matches',bad,[])
ck('other patch or unguarded output',outside,[])
print('events',len(items),'commands',cmds,'additions',edits-len(changes),'draft edits',len(changes))


def role(i):
    if i in (3202,3295,3296,3297,3298,3318,3376,3380,3388,3391,3392,3398,3405,3407,3416,3419,3423,3432):return '工具'
    if i in (3321,3325,3378,3396):return '背景'
    if i in (3203,3371,3372,3374,3375,3377,3399,3406):return '前提 §1'
    if i in (3433,3415,3417):return '前提 §4'
    if 3409<=i<=3425 or 3427<=i<=3431 or i==3403:return '前提 §3'
    return '前提 §2'
premises=['id\trole\tsource\tpath\tsha256']
for key,(p,h) in ref.items():
    i=int(key)
    origin='event' if Path(p).name in opened else 'supplement: bound/internal'
    premises.append('\t'.join((key,role(i),origin,p,h)))
    if D in (T/p).parents:
        lines=raw(i)
        if i in (3377,3381,3389,3393,3399,3402,3406,3408,3413,3414,3417,3424,3430,3431):
            ck(str(i)+' exit',lines[-1],'exit observed 0 expected 0')
        if i in (3414,3431):
            ck(str(i)+' result',lines[-3],'RESULT: PASS')
            print('checks',i,sum(' observed ' in x and ' expected ' in x and not x.startswith(('before ','after ','exit ','present ')) and '.py observed' not in x and '.tsv observed' not in x for x in lines))
        if i in (3401,3412,3429):ck(str(i)+' receipt',lines[-1],'RESULT: PASS')
print('manual review: unlisted tokens',sorted(opened-{Path(p).name for p,h in ref.values()}))
print('not covered: V8 editor failure, all internal library and sub-process operations, events after capture. See manual coverage.')
p=R/'premises_sup.tsv'
with p.open('x',encoding='utf-8') as f:f.write('\n'.join(premises)+'\n')
print('premises',len(premises)-1,hashlib.sha256(p.read_bytes()).hexdigest())
print('RESULT: PASS')
