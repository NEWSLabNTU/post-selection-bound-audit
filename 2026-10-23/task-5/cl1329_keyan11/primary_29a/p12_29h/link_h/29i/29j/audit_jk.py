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
 "3202": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "3203": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "3205": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/HANDOFF_LINK_29H.md",
  "ee7c8f9c1a56a561d0971d531c69a8b563b3e7ba251042e7a4b331213c144c33"
 ],
 "3206": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/CLAIMS_HANDOFF_LINK_29H.txt",
  "cc19321f52422d26484dd4cd3fd705a3ca71901c51cfbb8320c423a44d87280f"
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
 "3238": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md",
  "f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"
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
 "3244": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md",
  "7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752"
 ],
 "3245": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md",
  "5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9"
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
 "3265": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/records/verify_chain.txt",
  "c067133fe4d34452a7206b2b9c384bac85f7afe2fc033e608e79fd74e65700c9"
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
 "3283": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/records/verify_ab_i.txt",
  "5ec1f8e566943b6360c1c098f0451c701c7a1e43db6dd10deae89ab040d3811c"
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
 "3302": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/HANDOFF_COMMON_29I.md",
  "1f57b3fa297f3af4c91b5fb7198d56a892ddbcd09a9ac13b80ff78618b95b04d"
 ],
 "3303": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/CLAIMS_HANDOFF_COMMON_29I.txt",
  "204567afc85419080c5bc49a50e2294aa85653922cc2f70cbd52d58cbcce788f"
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
 "3361": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/stage_r2/records/verify_packets_r2.txt",
  "039ff2b0283b18128ef98d1b0b4790028f14d98e6011c5cb9582de5d3faabd30"
 ],
 "3371": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/HANDOFF_FULL_NEXT.md",
  "a3ca0be1a7e206e6f5a2099b93bdd3ce397496d109dc1dca3320494c934fe29e"
 ],
 "3372": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/CLAIMS_HANDOFF_FULL_NEXT.txt",
  "db5675fbcc081cdb9337931799f6972d14523589846cbdd680c80b64a92360a1"
 ],
 "3404": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/next/owner_next_r2.py",
  "c55c529788c4d52638dc1a7d188ab50b1a9f3b5943e4458e976c21778b650ba8"
 ],
 "3420": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py",
  "ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e"
 ],
 "3426": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/runtime_open.tsv",
  "bf3f4c1e7d95d035240cabd4998026e9c778f14c0bf745070f7510ca14e5af33"
 ],
 "3431": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/check_sup.txt",
  "702da5bd4c0b9758609b5180c04ba7e01bd91421446fef4a53cd783e79dfe7cc"
 ],
 "3437": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/HANDOFF_SUP_OPEN.md",
  "9a5c8e4998f2eaf6c33c9c48241c20c6a5525538bfaaf92ffd5b957a7ba2a473"
 ],
 "3438": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/CLAIMS_HANDOFF_SUP_OPEN.txt",
  "9aef29a6b9d10b82ff2fd806b15212c6e284f00ee84b3902a04a8c5dfc710428"
 ],
 "3440": [
  "cl_mainline_coord_resume_20261226/takeover/P12_PER_CELL_29J_r3.md",
  "4304ce4fb78103de7761f95b12bdb7ac6ffa235e7bf4ca9e02f3777006562bfd"
 ],
 "3441": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_PER_CELL_29J_r3.txt",
  "c0d8903e9b139a714a6d20b1002cd610d5e7c508a1bbe6383fbde92048e04437"
 ],
 "3442": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/zero_j.py",
  "50cc9ed6ff3cdaad9909197a34c835fa1b7468527da4d0676255d60d7f50530b"
 ],
 "3443": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/records/zero_j.txt",
  "f1b9f32c0f1b0becdcb5d295ad4e7b06ba39dafbb339bd8846bb79dc1600fc0a"
 ],
 "3444": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/records/scope_j.txt",
  "dad1e90ee10eaaba1bbeda3158b75a79d9f905d3f64b3dc50f46fcafa108bacf"
 ],
 "3445": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/proof_map_j.py",
  "6bc586e1b9e2e9ce8f8dbd2c08f9b14640f0665d04069857f1e124b39e440f7c"
 ],
 "3446": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/records/proof_map_j.txt",
  "d6c9e05e244833f442c364615a858a734327b302fd53067de9724493c0cf0b20"
 ],
 "3447": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/formal_j.py",
  "9b425815b39512932a22defc2f71a4668efe153abb361a11d3ed763162797e0b"
 ],
 "3448": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/records/formal_j.txt",
  "b8b9beaa0214699901df53118d3eb55de5a2de9bbd88593127fd0153d95c1880"
 ],
 "3450": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/HANDOFF_R16_READBACK_28B.md",
  "86b3d938cb804694a9056680b9b2d4c5aa17379eceec990539fdf56c2db6f402"
 ],
 "3451": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/CLAIMS_HANDOFF_R16_READBACK_28B.txt",
  "95889251ba879b5a09e03d12553b38524dd509b5a422d328935b8f57456bb3af"
 ],
 "3452": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/HANDOFF_STUDENT_28C.md",
  "f5bfe271efb69412b6cd7d34485f1ea5668e77272fead6187f86b8aa55309975"
 ],
 "3453": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/CLAIMS_HANDOFF_STUDENT_28C.txt",
  "8aa1993f31c7694e78311f8883d9d9df994e6977994701e2bb19d064097b9c69"
 ],
 "3454": [
  "cl1329_keyan11/primary_29a/HANDOFF_P12_29A.md",
  "8e20bffcaa61e99cefb92b6e4ea62f1dd64d2c3576cfd9cd702776eb0c59f5af"
 ],
 "3455": [
  "cl1329_keyan11/primary_29a/CLAIMS_HANDOFF_P12_29A.txt",
  "c632382aec51019dfe6d7d575ab74cfc36e0d6bf709d2c6ac8b638aea91e07c5"
 ],
 "3456": [
  "cl1329_keyan11/primary_29a/shared/HANDOFF_SHARED_29A.md",
  "ec57da8c266a770838a04339b94b1550b65e4f31fbbaf7f50393f9d220ab2033"
 ],
 "3457": [
  "cl1329_keyan11/primary_29a/shared/CLAIMS_HANDOFF_SHARED_29A.txt",
  "b32fec2beeaeb10aa0c54118fbe1e24889797ba0b556e0dfe75a7eed89aa90f4"
 ],
 "3458": [
  "cl1329_keyan11/primary_29a/block_29g/HANDOFF_BLOCK_29G.md",
  "dfd95c5b685687520fe0f6b519698b055cf0a96a09073148fd8d162178f5a633"
 ],
 "3459": [
  "cl1329_keyan11/primary_29a/block_29g/CLAIMS_HANDOFF_BLOCK_29G.txt",
  "73be61b7e3f5ca7d4fbbfa13a24d2a7f4c57f2f48c851aa9b68587834a600e7a"
 ],
 "3460": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/HANDOFF_PLANE_29D_r2.md",
  "5f204999c1a3d9725ae69f523d7a8bd05ac0fab0ffe19c3ff64ae968928ffcad"
 ],
 "3461": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/CLAIMS_HANDOFF_PLANE_29D_r2.txt",
  "2d54dbf791df2a50a6a6a940450e8257d04d52c606ba526630d40cadd021d622"
 ],
 "3462": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/accept16.py",
  "2c512d7752283bfae11fa8337933849d9b1556e276b6f4744d156acb266ec484"
 ],
 "3463": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/account16.py",
  "0ef43c0977cde01e0bb7e64dc78f5722b620b13e864f4b3f712ec5f4c8c93cde"
 ],
 "3464": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/oracle16.py",
  "e39ec44a650abb231fb5b3dba0d3de2b9866f98c0fcd8ce78e74aea54558e791"
 ],
 "3465": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/check28c.py",
  "56bb667cf512a0f030900c4a9173f78d75c3dd3907dbb63f2c611e09ebe334b3"
 ],
 "3466": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/records/first16.txt",
  "6f04ac5ec8c1171bb91adaa6f825c3cbe0636665745acc9f4e77d5c6cab4978f"
 ],
 "3467": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/records/launch16.txt",
  "daa5de7064d4ecf093bb109d4a666eab453e53a3edcfb9a3f8fe0e151c798bc7"
 ],
 "3468": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/PLAN_R16.tsv",
  "bff20f9d4651d4e005b12690642d667ed84628bdc33cbb00be2cec1c590d9097"
 ],
 "3469": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/records/readback16_28b.txt",
  "bf97588ec15aa017fbd13ad2d5ec4273097d477994b2e5a068d7f68d54e65174"
 ],
 "3470": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/records/run28c.txt",
  "69761f61972aa408da1c8c846af898808087271c1db57c5dda2e50ced82ab729"
 ],
 "3471": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/anchor_j.py",
  "bf33cdf4dd869a249bf569ed24e0d963146f0f5ac9dd6111bd2f5b1d57471d07"
 ],
 "3472": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/records/anchor_j.txt",
  "b1066c47bf53ab8d4e2071dc521e5082774304ae47887c8e79be33659e1e9eea"
 ],
 "3473": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/training_j.py",
  "ae5ff76960defea2eba8bfb6a6a80561ddc87badcd1b6dd3a59293960dee4dde"
 ],
 "3474": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/packet_j.py",
  "b4cfdab1e87efa9a0a2a5660a09a1fa90a948f59f5c613abe5d5fdab8222b118"
 ],
 "3475": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/ledger_j.py",
  "a60596a08348fe06ea19aa4f75cc0577687a3b699bd5a74fee2f7903792742cf"
 ],
 "3476": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/profile_j.py",
  "7f2eb38cadb2fa856437aae637dc8890aa06e4a7aeecdf273a597aff4798b160"
 ],
 "3477": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/menu_j.py",
  "63ceab1dd58fa840eaa0086743a157f7bec2dbb7048258f9347ef247f1d98dac"
 ],
 "3478": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/gate_j.py",
  "2d14abf45f9c076c2be93a2bf0c83c5e59e962bb02113cdf42039a28fbcfbf16"
 ],
 "3479": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/pages_j.js",
  "ce062d64553d196601fd1d8e482a0edc04ab4e174a18e28f71d366787d8c791d"
 ],
 "3480": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/verify_j.py",
  "b2431b9dd599298bba9bebacc224a9c2988cca9df43df0a611e74d506887fb6c"
 ],
 "3481": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/records/before_plan_j.txt",
  "dc76ffc1cc2cc0039be3417e7913f1f901f8e6ded3102efd5905830b2dfe45b0"
 ],
 "3482": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/records/before_ab_j.txt",
  "c899fa73589ec24dceb04ad5e99583363f2fee4f17c179b0d0b9186c1e2eb36f"
 ],
 "3483": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/packet_fields_j.py",
  "7f0c7291d1697621e5db6f1c19267ea63cd415e1cab0d0cf005021d637b54219"
 ],
 "3484": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/ledger_fields_j.py",
  "0ce46d6d774e7a65616c31216834ee89346104037bdd7a6e49219a560759aae1"
 ],
 "3485": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/profile_fields_j.py",
  "cf1e94722592d0fe3bfd77375e65e4c0ff7032e1d83ed035ac53d5aeda7a7fb6"
 ],
 "3486": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/menu_fields_j.py",
  "9cf54852b9f6c037e4e88b3c53c3356686ef44d61c96693a4d09f31adeea0fae"
 ],
 "3487": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/verify_fields_j.py",
  "b817b395febc17c7c4697c72190a9bc43ac4058270a4e4ad27e954c449bdc770"
 ],
 "3488": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/PLAN_FIELDS_29J.md",
  "24d4f1113ef1a0310915239f92c230b0e0a30d63dc7f4926ed2815bb181939d6"
 ],
 "3489": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/CLAIMS_PLAN_FIELDS_29J.txt",
  "b21748e581b3e1707f901212a97dad9ee60235c38b26b4d82cbfd458d2ced6e6"
 ],
 "3490": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/records/gate_plan_j.txt",
  "2de2902d069bff99037ffcd948336722ebd5b3a4d2da6060bfccd3efb9ccb7bb"
 ],
 "3491": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/records/verify_fields_j.txt",
  "45e71461717438d4d268769fcfbffcb0db6e5af74d29bca00eb754d781066651"
 ],
 "3492": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/records/session_j.json",
  "0321575d709a0026c1c5796f493047153726f9c4742d7d418798d114d5a651ff"
 ],
 "3500": [
  "cl_mainline_coord_resume_20261226/takeover/P12_METER_FIRST_29K.md",
  "2a35fca11abba2173159cfda3db9c0596c7967e6ad01dd91f3c72a798bd3785f"
 ],
 "3501": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_METER_FIRST_29K.txt",
  "6f541b36c76c5953641397975a030a6af2b72811266b241cbe7fa126c7277362"
 ],
 "3502": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_29k.json",
  "d71214c20a86139a0b73eda26b78e827433fad3a6558225b796c2f2967587d9f"
 ],
 "3503": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29j/HANDOFF_AB_FIXED_29J.md",
  "36ed61218e2ae4b8881c80e39a3a42c8aa2c65b9afea10ad2230e21ea6409c64"
 ],
 "3504": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29j/AB_29J_STAGE.tsv",
  "3b2d530a3a4b5de812673d130f4851c4314c541a7681bf33423e7c2ccc84d776"
 ],
 "3505": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/zero_k.py",
  "87d5446c01db4b1d9d7aa82d06eed707661b50c5e8a721545e7ad6998139801f"
 ],
 "3506": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/records/zero_k.txt",
  "dcbd5e64114bff82e4257a0e7b210b79411e04b74911039146157fae3dde6c91"
 ],
 "3507": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/autobot_i.py",
  "a6b853f4e3b3030055d6302f7638fe6a9cca3e8e608aa96d6511f68ab1d6682f"
 ],
 "3508": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/deps_next.tsv",
  "4c7e7ada176354f2fd2a99a6c589f794feda57b57f5c7cada7dbaa9c5bd99d01"
 ],
 "3509": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29j/worker_ab_29j.py",
  "92250e76597923fbf8649d81b53c5066b4c2315b2d21dae6d1fef65bf0a84ff3"
 ],
 "3510": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/autobot_actions_29i.py",
  "96b31e4d3e78b380c98e68c8386c9c937c91ac057f3bd6ab97263b5f962af2b0"
 ],
 "3511": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/autobot_c436_owner_r2.py",
  "3ccc6ddeeadb747d71d5ba6b535a7b470cb40fac82cd10ec8280fa43f99e26c3"
 ],
 "3512": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/autobot_source_29i_r2.py",
  "d1531c99765a691e1dc28168a5a71d82fde532e1802c097f8da89f1a1acca065"
 ],
 "3513": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/original_selection.py",
  "cf165c9e143ced55fa2ecada535bcbb35ab85309ac196a5f772e645bb8556bb2"
 ],
 "3514": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/linux_k.py",
  "4d1327866180ab46d66f66fb320d752054b31e6cbb6c22ac7d33bb81d46cb23e"
 ],
 "3515": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/records/linux_k.txt",
  "145f2bed94107f693c17b6629a818b6a7c7c892f5d9dec85dec077a4a62ecf03"
 ],
 "3516": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/closure_k.py",
  "97e3231cb97909ebbb286f6f411f772f2a101750e81c1cbedc948846e7411317"
 ],
 "3517": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/records/closure_k.txt",
  "5881db6d02fe29ca02908a0809f933ea8f665540a8224635e966573760484efe"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import re,json,ast,platform,sys,importlib.metadata as md
rec=json.loads('\n'.join(raw(3492)))
ck('Codex own thread',rec['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('first turn',rec['first'],rec['turns'][0])
ck('collector pre post',rec['collector'],dict(before=ref['3479'][1],after=ref['3479'][1]))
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
            if not (path.is_relative_to(D) or path.is_relative_to(D.parent/'29k')) or kind not in ('add','update'):outside.append(i)
            edits+=1
            print('file',i,it['id'],kind,path.relative_to(T))
ck('nonzero or incomplete shell commands',other,[])
ck('no draft edits',changes,[])
ck('destructive or remote matches',bad,[])
ck('other patch or unguarded output',outside,[])
print('events',len(items),'commands',cmds,'additions',edits-len(changes),'draft edits',len(changes))



import difflib
def role(i):
    if i in (3202,3295,3296,3297,3298,3318,3442,3445,3447,3471,3478,3479,3480,3487,3505,3514,3516):return '工具'
    if i in (3444,3474,3475,3476,3477,3454,3455,3456,3457,3205,3206,3258,3283):return '背景'
    if i in (3440,3441,3443,3203,3437,3438):return '前提 J1 / K1'
    if i in (3492,):return '前提 J4 / K4'
    if i>=3500 or i in (3307,3404,3431,3426,3420,3319,3325,3361):return '前提 K1–3'
    if i in (3238,3244,3245,3446,3448,3472,3491):return '前提 J2–3'
    if 3450<=i<=3470 or i in (3302,3303,3371,3372,3265):return '前提 J2'
    return '前提 J3 / K2'
premises=['id\trole\tsource\tpath\tsha256']
for key,(p,h) in ref.items():
    i=int(key)
    origin='event' if Path(p).name in opened else 'supplement: bound/internal'
    premises.append('\t'.join((key,role(i),origin,p,h)))
    if D in (T/p).parents or D.parent/'29k' in (T/p).parents:
        lines=raw(i)
        if i in (3443,3446,3448,3472,3490,3491,3506,3515,3517):
            ck(str(i)+' exit',lines[-1],'exit observed 0 expected 0')
            if i!=3490:ck(str(i)+' result',lines[-3],'RESULT: PASS')
        if i==3489:ck('plan receipt',lines[-1],'RESULT: PASS')
        if i==3491:
            print('substantive checks',[(j,s.split(' observed ')[0]) for j,s in enumerate(lines,1)
                 if ' observed ' in s and ' expected ' in s and not s.startswith(('before ','after ','exit ','present ','origin ')) and '.py observed' not in s])
            ck('observations 74-110',sum(' observed ' in x and ' expected ' in x for x in lines[73:110]),37)
for i in (3466,):
    lines=raw(i)
    cases=[int(s.split()[1]) for s in lines if s.startswith('P ') and s.endswith('observed mismatches 0 expected 0')]
    ck('requested cases',[x for x in cases if x>=16],list(range(16,20))+list(range(21,38)))
    ck('original accept',lines[-1],'RESULT: PASS')
for i,j in ((3474,3483),(3475,3484),(3476,3485),(3477,3486),(3480,3487)):
    print('\n'.join(difflib.unified_diff(raw(i),raw(j),ref[str(i)][0],ref[str(j)][0],n=1,lineterm='')))
print('manual review: unlisted tokens',sorted(opened-{Path(p).name for p,h in ref.values()}))
print('not covered: V8, internal libraries and nested processes, events after capture, other sessions.')
p=R/'premises_jk.tsv'
with p.open('x',encoding='utf-8') as f:f.write('\n'.join(premises)+'\n')
print('premises',len(premises)-1,hashlib.sha256(p.read_bytes()).hexdigest())
print('RESULT: PASS')
