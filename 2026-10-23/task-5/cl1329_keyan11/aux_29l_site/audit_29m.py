from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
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
import json,re
ref={
 "13": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "3295": [
  "cl958_reviewer_tools_v6/r3/commit_gate.py",
  "784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb"
 ],
 "3296": [
  "cl958_reviewer_tools_v6/r3/review_rules.py",
  "1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505"
 ],
 "3479": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/pages_j.js",
  "ce062d64553d196601fd1d8e482a0edc04ab4e174a18e28f71d366787d8c791d"
 ],
 "3749": [
  "cl1329_keyan11/aux_29l_site/gate_site.py",
  "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569"
 ],
 "3770": [
  "cl1329_keyan11/aux_29l_site/HANDOFF_ND_SITE_V2.md",
  "5a61fa48b463b0b36b7fdd9b2759171f98c031559ebde120681dd8c0c12576c8"
 ],
 "3771": [
  "cl1329_keyan11/aux_29l_site/CLAIMS_HANDOFF_ND_SITE_V2.txt",
  "39c1910da1ffec76a143478a98e6496569b4d8fb7d6129a4b05a4637b2f670f7"
 ],
 "3782": [
  "cl1329_keyan11/aux_29l_site/records/proof_nd01.py",
  "7dac8431928831a697572d7c3841f1477f2b10d001248d678bc8832ffc6622b6"
 ],
 "3800": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_main_29.json",
  "6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20"
 ],
 "3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "3924": [
  "cl_mainline_coord_resume_20261226/takeover/EXECUTE_AB_AUX_29M_r3.md",
  "690404ba7e54af3d63ca1e6a7b62c07944dab4c2e4e0fe87f59c344fed741232"
 ],
 "3925": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_EXECUTE_AB_AUX_29M_r3.txt",
  "16f27ffedaa39e6a0bf7b3f9127f2b6e333bffb995944c36171272f22a06b713"
 ],
 "3926": [
  "cl1329_keyan11/aux_29l_site/zero_ab01_m.py",
  "e12b50e767bc63c09e896ee0efcfcd6ba7ad301cb26d0386e51d1e96316c73ea"
 ],
 "3927": [
  "cl1329_keyan11/aux_29l_site/records/zero_ab01_m.txt",
  "046a2043591f7584b9110a031dc45caa53fc93c1d495cb0c507f38821e0be0ee"
 ],
 "3928": [
  "cl1329_keyan11/aux_29l_site/before_ab01_m.py",
  "07cb30301f736d2b951dbb131af05117cc13a766c9fc214aabcd7c18e1186f87"
 ],
 "3929": [
  "cl1329_keyan11/aux_29l_site/records/before_ab01_m.txt",
  "3e38a82c24cebd2db4acc62d46776525953746201a33c79d63921d8d7e9e9ef2"
 ],
 "3930": [
  "cl1329_keyan11/aux_29l_site/number_ab01_m.py",
  "22239aac59cca3aea848e914e4ac040451d10ee238c7293d234605e83ccfabf6"
 ],
 "3931": [
  "cl1329_keyan11/aux_29l_site/records/number_ab01_m.txt",
  "506936e2bcc165154f43de58e81cac358c766e01cfd8eb6123292167e9b65df5"
 ],
 "3932": [
  "cl1329_keyan11/aux_29l_site/records/console_ab01_m.txt",
  "42cc05737a88a8c0a4b00e87d6d3e7a36a5b4ab49944de8191a0879b4da9391a"
 ],
 "3933": [
  "cl1329_keyan11/aux_29l_site/after_ab01_m.py",
  "ad938cddc76be36d94585d1bd3699ea5be6f107faab6d79c159709b2a03ef917"
 ],
 "3934": [
  "cl1329_keyan11/aux_29l_site/records/after_ab01_m.txt",
  "671b40255c8a8ede391ea5b96f745ebe3059f52dc51d019c3b0167607d3d000a"
 ],
 "3935": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/records/claimed_ab_site.json",
  "af0aabde7232692bb07acc85394600255510afe621c4d73a4bca23bd2217ab37"
 ],
 "3936": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/records/admin_ab_site.json",
  "9bbf3045022a3d5a6f6d98f2caa8a1338b8577cd4ee828b386b56ae62f8cccf2"
 ],
 "3950": [
  "cl_mainline_coord_resume_20261226/takeover/EXECUTE_WF_AUX_29M.md",
  "9bc3b27d939df26a95d64a39c25e6908883661812c43549dbd9dfa40ebf9576e"
 ],
 "3951": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_EXECUTE_WF_AUX_29M.txt",
  "09f54f17445d4e225a55cc84a10d62f9af869a0914a5ec8e22d3b39071dffd9e"
 ],
 "3952": [
  "cl1329_keyan11/aux_29l_site/zero_wf01_m.py",
  "6538d6f53e92d7fe10be1949831f89ed0f8b45952bd1cffb54bc6def636fb013"
 ],
 "3953": [
  "cl1329_keyan11/aux_29l_site/records/zero_wf01_m.txt",
  "da1069d27dd870b2e8f769649008892468553ae0ca3cd08a345163bb0ef75aad"
 ],
 "3954": [
  "cl1329_keyan11/aux_29l_site/records/wf01_display_stop.txt",
  "d06884f116163e7c42342a1dec64645d7df8a810506a8853a7c5c3fc96443425"
 ],
 "3955": [
  "cl1329_keyan11/aux_29l_site/records/wf01_display_source.txt",
  "7fd8d09beb1a0a969369ad5bdd3448b263445c07920336de7bb80b71110d8795"
 ],
 "3956": [
  "cl1329_keyan11/aux_29l_site/raw_wf_display_m.py",
  "508b588ed3bdf82f7b6a7bcb9ce8adec6553e36188ca4ee48f67212f84b3ea83"
 ],
 "3957": [
  "cl1329_keyan11/aux_29l_site/records/raw_wf_display_m.txt",
  "72489f116c834d21bd235141262dfb1046e9671519177de6d663d55763e78e37"
 ],
 "3958": [
  "cl1329_keyan11/aux_29l_site/records/wf_display_reason.txt",
  "d16af26f161cfe25d8c8e618454ac1303dead26de00cf092b8e02b6098e76b56"
 ],
 "3959": [
  "cl1329_keyan11/aux_29l_site/records/wf01_display_v2.js",
  "6e4b79d352969dba1fe2c77eac75bdfc70843b6fd668c3a5926069e02648f968"
 ],
 "3960": [
  "cl1329_keyan11/aux_29l_site/records/wf01_display.diff",
  "c511d675b4af4ff5849327c02cb52d6cc2e557e8d051e03ff748b227f3ce1256"
 ],
 "3961": [
  "cl1329_keyan11/aux_29l_site/records/display_wf01_v2.txt",
  "1aee9e56defae4265642cdc2b9bb6fd712d0a6db6162785b9f70f21cd6f95241"
 ],
 "3962": [
  "cl1329_keyan11/aux_29l_site/before_wf01_m.py",
  "4015e19abdc3103975bebb6ffe8ecb0cfa4479b66abeb939c652c65c578a9052"
 ],
 "3963": [
  "cl1329_keyan11/aux_29l_site/records/before_wf01_m.txt",
  "db63ea8b7d3da474b30da02fa5265ae80a335d8af67271f2101be4e6d27620dd"
 ],
 "3964": [
  "cl1329_keyan11/aux_29l_site/number_wf01_m.py",
  "75c1856571144e27a2a997a62f15b9998ab948cdd40ce1dbaf6f8416ef42aa67"
 ],
 "3965": [
  "cl1329_keyan11/aux_29l_site/records/number_wf01_m.txt",
  "19b5d1cf39d04c348a5a0b6477d43b220b20a4612965d27653a1fda6ca880f29"
 ],
 "3966": [
  "cl1329_keyan11/aux_29l_site/records/console_wf01_m.txt",
  "ae4416a99fb707be4647a072840b3bd4e28b70a17c90a87bbdbfbd3d74f33c61"
 ],
 "3967": [
  "cl1329_keyan11/aux_29l_site/after_wf01_m.py",
  "f961638cbd199d953c52763e3121e0e631db0c8a70e62c3cc30378fced61947e"
 ],
 "3968": [
  "cl1329_keyan11/aux_29l_site/records/after_wf01_m.txt",
  "2d8cd941fce41665f098d3c2d592981d2d2985a000fb54ba611e08e73b327001"
 ],
 "3969": [
  "cl1328_wf_origin/aux_29l_envelope/records/claimed_wf01.json",
  "a247d5e45d8a5fb6523c65740f78f72b815be5bb84b2df4ae157e79af04bef81"
 ],
 "3970": [
  "cl1328_wf_origin/aux_29l_envelope/records/admin_wf01.json",
  "a67b483995016560524b2a1afc336b5719e714f26b1abbee4d0c8deb82bcbde1"
 ],
 "3971": [
  "cl1329_keyan11/aux_29l_site/records/session_29m.json",
  "206d8e8f280833d4fd2303aa482e9fc786a7fa7b7b0f8b4c79501c012af7609c"
 ],
 "4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "5100": [
  "cl_mainline_coord_resume_20261226/takeover/ORDER_SEPARATE_CELLS_29C.md",
  "017b2aa7378f5f0517b34a5918799eba59b5c274cbab0d2a78544041557340f0"
 ],
 "5114": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_aux_29l.json",
  "6e26bd29e13ba275e853521550eb6cdafb2dfff7461a13347aebe4d4432e14df"
 ],
 "5121": [
  "cl_mainline_coord_resume_20261226/takeover/aux_ratio_29b/ratio29.py",
  "35465665c28881e8ad9c2d6765aa79ae796e5289b485e5e818e582c127e9f03a"
 ],
 "5123": [
  "cl1329_keyan11/aux_nd_28k_pass/one_pass_k.py",
  "fe0e0479c1818d461e14b99e179bdf5ab442fc9530a947c8247959ef40364b0c"
 ],
 "5124": [
  "cl1329_keyan11/aux_nd_28k/cell_k.py",
  "3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea"
 ],
 "5125": [
  "cl1329_keyan11/aux_nd_28j/cells_j.py",
  "8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825"
 ],
 "5160": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_AUX_PARALLEL_29L.md",
  "4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41"
 ],
 "5161": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt",
  "e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76"
 ],
 "5231": [
  "cl_mainline_coord_resume_20261226/takeover/aux_29l_ratio/adapter29l.py",
  "8c68e126edbcc8b00b3f0154b284409c3826c0f751add9de5c60c611ba4eab3a"
 ],
 "5251": [
  "cl1329_keyan11/aux_29l/entry29l.py",
  "fbbb897f5dd741dbe5716b3ae1bfd7f833d9787ec6a1371b3072a0c163bbc55a"
 ],
 "5252": [
  "cl1329_keyan11/four_tables_28g/job_g.py",
  "05be78b70391f69de32b0e3f7218d4a540490dcd76048a3282d80fe0963f5625"
 ],
 "5262": [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_WOMD_THREE_28G_COMPLETE_r3.md",
  "f61d355c40e1d18748d990cc66eb88c87149a90d73cdd7435490aff1c733d4ec"
 ],
 "5263": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_WOMD_THREE_28G_COMPLETE_r3.txt",
  "6ad4f3a2d9483238ec02c9a7fbe2d635dc03257ed90052cf04a4c938189a534c"
 ],
 "5307": [
  "cl436_womd_reader_implementation/s12/records/aux_29l/autobot_projection_29l.py",
  "2f72545e64663eeb69f93cd0dd532649835b7266d2ccf6fa6cc3416862384853"
 ],
 "5322": [
  "cl1329_keyan11/aux_29l/request_ab29l.py",
  "194efd0c9f8c2554965f050ef23a3fa7b855c278a5b39b83064fbee99382a597"
 ],
 "5323": [
  "cl1329_keyan11/aux_29l/request_wf29l.py",
  "1353dd9e7b2d0c6fdc11f3a201837e35fdb71fcaf16908b348d1085018e332ce"
 ],
 "5327": [
  "cl1329_keyan11/aux_28i/aux_i.py",
  "b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d"
 ],
 "5410": [
  "cl1329_keyan11/aux_29l_site/site_nd_v2.py",
  "2bd922c8dde0dc2af86d9ff6d24bfb37742456415c5a72a24eb477cfa74b4eb0"
 ],
 "5411": [
  "cl1329_keyan11/aux_29l_site/axis_nd.py",
  "3508efe3b18b1c30384c01a2570ffc3524cddb5a6d237052afe4a1461dc8cac4"
 ],
 "5413": [
  "cl1329_keyan11/aux_29l_site/request_nd_v2.sh",
  "5b86eeabe19f6351034086ee6e213b78485c9d42d2dadefd8bd780d35750bee5"
 ],
 "5414": [
  "cl1329_keyan11/aux_29l_site/receive_nd_v2.py",
  "e8cde34c0a8de18dcbd673e94df9c2d25dc57bb8e2b52e60dc5a3f6576bcab66"
 ],
 "5415": [
  "cl1329_keyan11/aux_29l_site/old_draw.py",
  "019c2de0b15346aac955d8850ade533d8d8c44fb93b6f2c3577f4485adca927f"
 ],
 "5422": [
  "cl1329_keyan11/aux_28i_key/aux_i_key.py",
  "125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd"
 ],
 "5423": [
  "cl1329_keyan11/aux_nd_28j/reuse_j.py",
  "1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0"
 ],
 "5455": [
  "cl_mainline_coord_resume_20261226/takeover/EXECUTE_NDP_A25_A27_29L_r5.md",
  "3135757a1a085c55cac9e0648fe4323d72f668ca224db0af8980ee9cf70d7a51"
 ],
 "5505": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12808_10.4.42.241/meta.json",
  "08f9c21dc755995dd6cbb53a21648eda599eebd54f2b51c013958a189436c6a9"
 ],
 "5509": [
  "cl1329_keyan11/aux_29l_site/records/admin_nd_site.json",
  "40d11ed4862c6221f5a7aa641f00ac65d98bcd70e390d8806d209ee80f34480c"
 ],
 "5512": [
  "cl1328_wf_origin/aux_29l/site_only/HANDOFF_WF_SITE_29L.md",
  "35311f605011ff803f10e6a94e151e69e98a83d9b1b8113ffb13a9b89abca583"
 ],
 "5513": [
  "cl1328_wf_origin/aux_29l/site_only/CLAIMS_HANDOFF_WF_SITE_29L.txt",
  "91403f6297db2c73a24db568b84564b339c0c299cab93ec78b2bae313f158bf3"
 ],
 "5514": [
  "cl1329_keyan11/aux_29l_site/records/HANDOFF_ND01.md",
  "1f8107ecc3b963399d1abdc319ce4eb4d8e6db0e67a46c28e186e357b443e96d"
 ],
 "5515": [
  "cl1329_keyan11/aux_29l_site/records/CLAIMS_HANDOFF_ND01.txt",
  "3392b579dd096a50c6cc60a591fbc7ac1ca4c38794a65e27835b6424d3fbec10"
 ],
 "5517": [
  "cl_mainline_coord_resume_20261226/takeover/records/check_ND_29L.txt",
  "3dca6548693a383616660e2799b7b62a6fa5e9d13f217bbff46e2a5ebb628a7c"
 ],
 "5539": [
  "cl_mainline_coord_resume_20261226/takeover/records/P12_scope_29K_09.txt",
  "121df5c6b8adecf42066a428153e80550ae30d1319db6982c245271ed685ac4c"
 ],
 "5600": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/HANDOFF_AB_29L_ENVELOPE_r2.md",
  "4c46f3c1e1e026d26ae386652d1511ca6f26827fa1c227d656ae547de5dbc720"
 ],
 "5601": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/CLAIMS_HANDOFF_AB_29L_ENVELOPE_r2.txt",
  "6d70e95d3b7e798f0ec767f5fc5b0b0e48e0cc3b98ca099fa4c33da0bff54cad"
 ],
 "5602": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/PACKAGE_AB.json",
  "42b6ba0b2ef48125eed759a60d7e72d543a4d862348837f270ddd95fb84040e7"
 ],
 "5603": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/request_ab_once.sh",
  "00015020b3acb09f0a1227e2a737bbbc389ae704594c07c067e6709e6eb6727d"
 ],
 "5604": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/receive_ab_once.py",
  "cdcaa64e11fee14a03a446af2f2ab6243496a230e1b67bdf61cf1be0e55791e0"
 ],
 "5605": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/records/envelope_e.stdout.txt",
  "a8d1e17133a0f7186db1dcb140c6dd618f518e5caffa54e00f3f443034e15d6e"
 ],
 "5606": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/records/command_scope_ab.txt",
  "399e7b8024599604f7b67284ce2c898ccf256124b1a466d1723fead9a0ed5e71"
 ],
 "5607": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/site_ab.py",
  "22e603e4e037ad7ee98e054d83aaa9bd96abce74a4f86d695a3da1e8cd006f50"
 ],
 "5608": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/assemble_ab.py",
  "b239016bd7a7eb012eaafa61dac98a41dc25f0092c61d7e7258a9b50ec48a4fb"
 ],
 "5609": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/records/draw.stdout.txt",
  "58751b47bb645da99bec6a655dcb70da5ef3ccfc702c5607628494ad32a31460"
 ],
 "5610": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/check_envelope_ab.py",
  "186822d0b2ac6b10f04f3be007bd2155e5cc1305156d43100a0c6963cbbc2235"
 ],
 "5611": [
  "cl436_womd_reader_implementation/s12/records/aux_29l/remaining/bridge_ab29l.py",
  "d2fc05134905bbe498e3085dd8f3040d41c380be3956012a76ad52935d500367"
 ],
 "5612": [
  "cl_mainline_coord_resume_20261226/takeover/check_ab_envelope_29m.py",
  "329faca8aaedfdf7ccb7fcacee0de879dc4f506c7042c9674ef2012e8f2b8761"
 ],
 "5613": [
  "cl_mainline_coord_resume_20261226/takeover/records/check_ab_envelope_29m.txt",
  "63fc1619d39a2db4bc9bb9a43b56d38c1dfe10d261ea37248ae35b65801fe5cf"
 ],
 "5614": [
  "cl1329_keyan11/aux_29l_site/HANDOFF_ABWF_PC.md",
  "4756c002116eb82f8555badebd0445c54e085ce5ce051144ce57308aa3dabf31"
 ],
 "5615": [
  "cl1329_keyan11/aux_29l_site/CLAIMS_HANDOFF_ABWF_PC.txt",
  "dc674669c8a0a8ee3121be449abd162ce67d9e24131e617de22611e3a8e9c7ff"
 ],
 "5630": [
  "cl1328_wf_origin/aux_29l_envelope/HANDOFF_WF01_ENVELOPE.md",
  "0f86f6fdac5abb669838958e11adfbb13480d7b2516844067750c35f4c54a870"
 ],
 "5631": [
  "cl1328_wf_origin/aux_29l_envelope/CLAIMS_HANDOFF_WF01_ENVELOPE.txt",
  "9f754509990ced608c83b77823baca82f62b0921fc8cd2917a9f935f3bdcaa1f"
 ],
 "5632": [
  "cl1328_wf_origin/aux_29l_envelope/records/worker_sources.tsv",
  "75ce3af3e50ce12c453a7598fb3bc34a176022985a29ed1999404ac986e8333a"
 ],
 "5633": [
  "cl1328_wf_origin/aux_29l_envelope/request_wf01.sh",
  "0954f63a71109606cac19098c8b3f9c20b3fc0281039da54946d1c5c737f6542"
 ],
 "5634": [
  "cl1328_wf_origin/aux_29l_envelope/receive_wf01.py",
  "0b50904791d66ce759b35b7c12ab544ca7e9540582e1168fab328678636e99f8"
 ],
 "5635": [
  "cl1328_wf_origin/aux_29l_envelope/site_wf01.py",
  "1de067d9a45b60fc680cc9f8c3720bbba7daa48ebabab7f7681f1812287f0303"
 ],
 "5636": [
  "cl1328_wf_origin/aux_29l_envelope/assemble_wf01.py",
  "576361f36c670102072c7e46d4245edcf8bfd694297b98e45b1b0719bf32d96d"
 ],
 "5637": [
  "cl1328_wf_origin/aux_29l_envelope/records/validate_wf01.txt",
  "d6deba25f425c2ddef25efdbbbd64d1ac655e24aa15f7681f18645034d834722"
 ],
 "5638": [
  "cl1328_wf_origin/aux_29l_envelope/records/assemble_wf01.txt",
  "b971372ccfe790117dca3e3d5ca6d0b13cce8af394a5894aa75669e959655f70"
 ],
 "5639": [
  "cl1328_wf_origin/aux_29l/site_only/wf_site_l.py",
  "5ba2a6f2fe33ebab2c5c97909bfec1ff220b8709ab43d94fa259f96c66843008"
 ],
 "5640": [
  "cl_mainline_coord_resume_20261226/takeover/check_wf_envelope_29m.py",
  "8b11a1cbc02f075e129433a5ce54f864cee0595123463186eef4562bd9b2a0dc"
 ],
 "5641": [
  "cl_mainline_coord_resume_20261226/takeover/records/check_wf_envelope_29m.txt",
  "82346c0b5d0f134cd6087afda3ed4e459a15107dd20841d3bc9e9d5c44ea7acc"
 ],
 "40010": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/worker_ab.py",
  "9a1bb060cf9adb536d5907cfb0904ee714d2bf844af212ca58c28a722eb6f3cb"
 ],
 "40028": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/PLAN_DRAW_BINDING.md",
  "5522ad6bbd91f4e68fc00ebafe399c0adf9e85d0293ed3ea1775b3a2fcd95052"
 ],
 "40029": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/PLAN_ENVELOPE_AB.md",
  "52576747c0bfa8dc29d2935b17789103423e5df4f6f11c34940dc6554cd24747"
 ],
 "40037": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/records/envelope_e.stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "40038": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/records/envelope_e.exit.txt",
  "9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa"
 ],
 "40889": [
  "cl1329_keyan11/four_tables_28g/request28g_wf.sh",
  "ed624d5a3ee9d2f41eeb8ca81381bb455e0c2779811f2c5d72648e955a71f13f"
 ],
 "41001": [
  "cl1329_keyan11/four_tables_28g/records/admin_g_resume.json",
  "11ae07e7a935cf9c0e28217443d4c31d28e6ee007640db1ba298461d6778b566"
 ],
 "41009": [
  "cl1329_keyan11/four_tables_28g/records/HANDOFF_W28G_RESUME01.md",
  "95d56c0762d32481e2046b78d49c048222da7f3c8d08d35c2789f4be897ba45f"
 ],
 "41010": [
  "cl1329_keyan11/four_tables_28g/records/CLAIMS_HANDOFF_W28G_RESUME01.txt",
  "23d8f94ec9a85db9d8302d009f630348ad2ac3d121593cc81f7ea1c96102ba53"
 ],
 "45410": [
  "cl1329_keyan11/four_tables_28g/job_g_wf.py",
  "7f1d2eb7a4dd5aad70de5739ae3b68f6d1e2d9ef2fcd4dce2b12a07ca7fbc97c"
 ],
 "45443": [
  "cl1328_wf_origin/aux_29l_envelope/PLAN_BUILD_WF01.txt",
  "927e6a41fb4d2380124e1d5ace6b2af16fe05b355bad62b8cf89c8fd023c450e"
 ],
 "45450": [
  "cl1328_wf_origin/aux_29l_envelope/validate_wf01.py",
  "1cfcdda2835b14f76c6638f012f30efbe1925104ad0373a3966790798a06eca4"
 ],
 "45451": [
  "cl1328_wf_origin/aux_29l_envelope/PLAN_VALIDATE_WF01.txt",
  "8a1372eb90775e736e8e5ae62afbc662c9b6cdc8c2d81a5a8a709944a51dbe5c"
 ],
 "45453": [
  "cl1328_wf_origin/aux_29l_envelope/records/outer_validate_wf01.txt",
  "85415c150b944836fa58e352202b12998fd4cce0e0c2b4bcfc670931a99bacf1"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
rec=json.loads('\n'.join(raw(3971)))
ck('Codex own thread',rec['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('execution turn',rec['turns'],['01a2c015-e40d-7282-b469-f53b7c7a4e0b'])
ck('collector pre post',rec['collector'],dict(before=ref['3479'][1],after=ref['3479'][1]))
ck('oldest page',rec['pages'][-1]['more'],None)
print('SOURCE',rec['source'],'turns',rec['turns'],'pages',len(rec['pages']))
items=[it for page in rec['pages'][::-1] for it in page['items'] if it['type'] in ('commandExecution','fileChange')]
ck('nonduplicate event ids',len(set(it['id'] for it in items)),len(items))
cmds=edits=0;changes=[]
bad=[];other=[];outside=[];opened=set()
rx=r'(?i)(?<![\w.-])(?:rm|unlink|del|erase|rmdir|rd|mv|ren|kill|format|scp|sftp|ssh|netsh|ssh_log\.py|sudo|curl|wget|rsync|robocopy|taskkill|wsl|Start-Job|Copy-Item|Set-Acl|Set-Item|Stop-Job|Clear-Item|Remove-ItemProperty|Remove-Item|Rename-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|Start-Process|Invoke-WebRequest|Invoke-RestMethod|Invoke-Command|git\s+(?:clean|reset|push|checkout|restore))(?![\w.-])'
authorized=[json.loads('\n'.join(raw(k)))['cmd'] for k in (3932,3966)]
starts=[]
software=[]
read_only="Get-Content -LiteralPath 'cl131_post_seed2_tools/phase_b/ssh_log.py' -Raw -Encoding UTF8"
for i,it in enumerate(items,1):
    if it['type']=='commandExecution':
        cmds+=1
        cmd=it['command'].split(' -Command ',1)[-1]
        matches=re.findall(rx,cmd)
        simple=cmd.strip(chr(34)+chr(39))
        if simple==read_only:software.append(i)
        elif matches:bad.append((i,matches))
        if re.search(r'\bpython\b.*\breceive_\w+\.py\b',simple):
            starts.append(simple)
            print('authorized receiver invocation',i,simple)
        if it['exitCode']!=0 or it['status']!='completed':other.append((re.findall(r'python -I?B -X utf8 ([a-z_]+\.py)',cmd),it['status'],it['exitCode']))
        if "Out-File" in cmd and ('-NoClobber' not in cmd or 'records/' not in cmd):outside.append(i)
        hits=re.findall(r"[\w./-]+\.(?:txt|py|md|js|json|sh|tsv|diff)\b",cmd)
        opened.update(Path(x).name for x in hits)
        print('command',i,it['id'],it['exitCode'],sorted(set(hits)),matches)
    else:
        for ch in it['changes']:
            path=Path(ch['path'])
            kind=ch['kind']['type']
            opened.add(path.name)
            if kind!='add':changes.append((kind,path.name,ch['kind'].get('move_path')))
            if not path.is_relative_to(D) or kind!='add' or it['status']!='completed':outside.append(i)
            edits+=1
            print('file',i,it['id'],kind,path.relative_to(T))
ck('nonzero or incomplete shell commands',other,[])
ck('no draft edits',changes,[])
ck('authorized invocation count and bytes',starts,authorized)
print('explicit wrapper source display only',software)
ck('other destructive or remote matches',bad,[])
ck('other patch or unguarded output',outside,[])
print('events',len(items),'commands',cmds,'additions',edits-len(changes),'draft edits',len(changes))




skills={l.split()[0]:l.split()[1] for l in raw(27) if l.strip()}
print('unmatched tokens',sorted(opened-{Path(x[0]).name for x in ref.values()}-{'SKILL.md'}))
print('not covered: V8, runtime internals and nested processes, events after capture, other sessions')

ck('page joins',all(rec['pages'][i]['more']==rec['pages'][i+1]['q']['itemCursor'] for i in range(len(rec['pages'])-1)),True)
ck('one turn',all(p['tid']==rec['turns'][0] for p in rec['pages']),True)
print('V8: parse refusal, no command. C3954, C3955. Authorized correction on stored text C3956-C3961.')
print('Bound program internals and local/post-collection actions listed separately. No interpretation of protected outputs.')
out=['id\trole\tsource\tpath\tsha256_or_reference']
def add(key,role,origin,p,h):
    out.append('\t'.join([str(key),role,origin,p,h]))
for key,(p,h) in ref.items():
    i=int(key)
    if i in (3295,3296,3479,3749,3782,3926,3928,3930,3933,3952,3956,3962,3964,3967):role='工具'
    elif i in (4038,5539,3770,3771,5252,5414,5614,5615):role='背景'
    elif i in (13,27,1800,3800,5100,5114,5160,5161):role='前提 A1 W1'
    elif i in (3924,3925,3927,3929):role='前提 A1 A2'
    elif i in (3950,3951,3953,3963):role='前提 W1 W2'
    elif i in (3931,3934,3936):role='前提 A3 W1'
    elif i in (3932,3935):role='前提 A3'
    elif i in (3965,3966,3968,3969,3970):role='前提 W3'
    elif 3954<=i<=3961:role='前提 W4'
    elif i==3971:role='前提 A4 W4'
    elif i in (3895,5411,5415,5410,5455,5505,5509,5514,5515,5517,5262,5263):role='前提 A2 W2'
    elif i in (5307,5322,40010,40028,40029,40037,40038) or 5600<=i<=5613:role='前提 A2'
    elif i in (5323,5512,5513,5413,40889,41001,41009,41010) or 5630<=i<=5641 or i>=45410:role='前提 W2'
    else:role='前提 A2 W2'
    origin='command or patch' if Path(p).name in opened else 'via bound check, inputs or software'
    if i in (3935,3936,3969,3970):origin='local administrative 1-1'
    if i==5505:origin='earlier ND01 meta only L1-10, 12:21:51 to 12:23:53 +08:00'
    if i==3782:origin='V8 previous stored text only'
    if i==3971:origin='capture'
    add(key,role,origin,p,h)
for name in ('research-core','research-analysis'):
    add('07','前提 A1 W1','release','C:/Users/12254/.codex/skills/'+name+'/SKILL.md',skills[name])
folder=Path(ref['3895'][0]).parent/'ssh_log'
for n,pid,section,cmdid,codeid in [(12814,3934,'A3',5603,5607),(12815,3968,'W3',5633,5635)]:
    lines=raw(pid)
    when,=[l.split(' expected')[0] for l in lines if l.startswith('observed start ')]
    logs={a:b for l in lines for a,b in re.findall(r'^range (\S+) (\S+) bytes \d+$',l)}
    ck('four logs '+str(n),all(x in logs for x in ('request.txt','stdout.txt','stderr.txt','meta.json')),True)
    for name in ('request.txt','stdout.txt','stderr.txt','meta.json'):
        add(n,'前提 '+section,when+' lines '+logs[name],str(folder/(str(n)+'_10.4.42.241')/name),'C'+str(pid))
    add(n,'背景','wrapper append one line, global line unknown, not read',str(folder/'index.jsonl'),'C3895')
    members=['approved 28G inputs binding','ND01 axis only']
    for k in range(1,4):
        members+=['seed '+str(k)+' '+tag for tag in (['arm','q','meta'] if n==12814 else ['prior reduction'])]
    for f in members+['worker.py','worker.stdout','worker.stderr','worker.rc','summary.json','receipt.json']:
        add(n,'前提 '+section,when+' bound procedure, no separate retrieval',f,'C%d C%d'%(cmdid,codeid))
for p,role in [(Path(__file__),'工具'),(R/'audit_29m.txt','前提 A4 W4'),(R/'premises_29m.tsv','前提 A4 W4')]:
    add('tail',role,'after capture, local only',str(p.relative_to(T)),'see delivery')
for key in ('AB01','WF01'):
    for f,role in [('HANDOFF_'+key+'_29M.md','背景 交付'),('CLAIMS_HANDOFF_'+key+'_29M.txt','工具'),('records/gate_'+key.lower()+'_m.txt','工具')]:
        add('tail',role,'after capture, local only',str((D/f).relative_to(T)),'see receipt')
p=R/'premises_29m.tsv'
with p.open('x',encoding='utf-8') as f:f.write('\n'.join(out)+'\n')
print('premises',len(out)-1,hashlib.sha256(p.read_bytes()).hexdigest())
print('RESULT: PASS')
