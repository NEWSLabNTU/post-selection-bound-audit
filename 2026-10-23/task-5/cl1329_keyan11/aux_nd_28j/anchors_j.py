from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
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
 "1307": [
  "cl1329_keyan11/range_a04_28d/HANDOFF_A04_28D.md",
  "66655272415609e0ed836f4521e795524565cdc182ff261b19d357e7260b45ec"
 ],
 "1309": [
  "cl1329_keyan11/range_a04_28d_distance/HANDOFF_A04_DISTANCE_28D_01.md",
  "ead42cd66ba4c23cde7087bd0d09f1d692243469d8865295a874e2fc93d8d09c"
 ],
 "1311": [
  "cl1329_keyan11/range_a04_28e/HANDOFF_COUNTS_28E.md",
  "2286d1bacf22732e6a92c281eec49d5ece95ed9dd7d8fc99d84cae627be005ae"
 ],
 "1329": [
  "cl1329_keyan11/range_a04_28h/adapt_h.py",
  "1694b8566fda7dbf14e332a495cb9397dcc681945098aa8abecc73971bb3a206"
 ],
 "1602": [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_AUX_28H_r2.md",
  "e387d046e643b515263bd5f7622bf96a6e66f66ab7a11a8e4fcb46eff3a6a899"
 ],
 "1609": [
  "cl1329_keyan11/aux_b3_map_28h/HANDOFF_B3_STATIC_H.md",
  "ec40732a1a6885c48f4af7468315e1de71d19237059071368e490d6924b8165f"
 ],
 "1611": [
  "cl1329_keyan11/b2_1226/b2_item4b_01.py",
  "b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"
 ],
 "1612": [
  "cl1329_keyan11/range_a04_28h/HANDOFF_ROUTE_H.md",
  "d6bc845d581aa0f1d27cb1f34ea0d67de1df259ffb5e484cad79e1c2a9b86a7e"
 ],
 "1615": [
  "cl1329_keyan11/aux_28i/records/basis_i.txt",
  "00b2b6135bcf60d362699be94b05231a0db681008b998619c7357f9b07498a01"
 ],
 "1616": [
  "cl1329_keyan11/aux_28i/gate_i.py",
  "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569"
 ],
 "1617": [
  "cl1329_keyan11/b2_1226/pc_handover_1226_01/B3_CROSSWALK_20261226.md",
  "e5f9c68d0d85828d6aea0ae58a901362e712ba4895733a45105fcd1cb3d960e0"
 ],
 "1619": [
  "cl1329_keyan11/b2_1226/b2_item4_03.py",
  "890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30"
 ],
 "1620": [
  "cl1329_keyan11/four_tables_28f/extensions.py",
  "92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe"
 ],
 "1621": [
  "cl1329_keyan11/four_tables_28f/table2.py",
  "347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30"
 ],
 "1623": [
  "cl1329_keyan11/aux_28i/records/links_i.txt",
  "072ed716b83fee0326b588af367cb847b369f50ee011ba99c9946c461f3262f6"
 ],
 "1624": [
  "cl1329_keyan11/four_tables_28g/cells_g.py",
  "e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8"
 ],
 "1625": [
  "cl1329_keyan11/four_tables_28g/bridge_g.py",
  "77ec3d2d53de9786bd6173608dde22a78d345fa4e1f869f8b6a158289a617465"
 ],
 "1626": [
  "cl1329_keyan11/four_tables_28g/old_g.py",
  "23dd39c0a8f1c9f1fa8e0c5c5e208c689691963c770135bc509a1f13ef9669ec"
 ],
 "1627": [
  "cl1329_keyan11/four_tables_28g/additions_g.py",
  "6aabb2055a26cb571442b541190b15464400a4ead67a6e9da3176f61b36ad609"
 ],
 "1628": [
  "cl162_policy_pipeline_code/code/cl162/features_v1.py",
  "aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5"
 ],
 "1629": [
  "cl1329_keyan11/ruler_1225/t2_01.py",
  "003ff1d2220dc8cdf1d991cf58d08220a45e1e7c9e78ab133244d7fb6cced5fc"
 ],
 "1630": [
  "cl1329_keyan11/b2_1226/null_core.py",
  "0cdba311b797362a43d70110a53c72cf0468a1aaecf999078e4c6a4380b3ebe6"
 ],
 "1631": [
  "cl1329_keyan11/b2_1226/b2_sec2_01.py",
  "91014508b0067aa1f3616b367db0b20c947aeaab8a25c98002dc0655bc3923b4"
 ],
 "1632": [
  "cl1329_keyan11/da29/r2/collect_01/fit29/cl298_core.py",
  "9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468"
 ],
 "1633": [
  "cl1329_keyan11/da29/r2/collect_01/fit29/cl259_core.py",
  "cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae"
 ],
 "1634": [
  "cl1329_keyan11/da29/r2/collect_01/fit29/cl244_core.py",
  "97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c"
 ],
 "1635": [
  "cl1329_keyan11/da29/r2/collect_01/fit29/cl243_core.py",
  "ffe00148341ee8612e986268d5478116f0e4bbe630a3517702bbe8092921a8f6"
 ],
 "1636": [
  "cl1329_keyan11/da29/r2/collect_01/fit29/cl248_core.py",
  "2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de"
 ],
 "1638": [
  "cl1329_keyan11/aux_28i/records/writer_i.txt",
  "f5aa004f621e02c98128884edf392adba77d3938ef6b87800d8c881f95871a1f"
 ],
 "1640": [
  "cl1329_keyan11/aux_28i/records/fields_i.txt",
  "191d509a95ad269888b75f1338d9aab0546d064a89d0aa57dc8f8cda3fc8f415"
 ],
 "1641": [
  "cl1329_keyan11/aux_28i/aux_i.py",
  "b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d"
 ],
 "1714": [
  "cl1329_keyan11/aux_28i_key/aux_i_key.py",
  "125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd"
 ],
 "1900": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PARALLEL_28J.md",
  "50e2011539102ad3d02f1ae22912b78db26aff5102c9eaee505d04de375160b8"
 ],
 "1901": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PARALLEL_28J.txt",
  "e697e81efcf715ab1a7f1d2e26cc32142fbba352ae413940c068ae0fe7ba2408"
 ],
 "1902": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "1903": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "1904": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_and_pre_28j.json",
  "6a0e140cceaac5d996d55ee28caf4f15974a59d6413a4e79fef7cea313f083e7"
 ],
 "1905": [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_AUX_28I.md",
  "b196adf8f934f7ed1f4fd98c8c6984d11e9de96dbc8f3ea6ec2e9444004796ed"
 ],
 "1906": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_AUX_28I.txt",
  "dade7b868d2a20020048a587162d9272b47f9b9a7b71fc7c653cc879a86ee30c"
 ],
 "1907": [
  "cl_mainline_coord_resume_20261226/takeover/FOUR_DECISIONS_28I_r3.md",
  "6a09a4ffc3f0ab538f15eee76a248e2fd56d1e0f1ea447ad52e64c9e50532d77"
 ],
 "1908": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_FOUR_DECISIONS_28I_r3.txt",
  "7524e1956693caf4ceefa3883a1ca668df2696e8520a11dbec24171dd44f9fb6"
 ],
 "1909": [
  "cl1329_keyan11/aux_28i/HANDOFF_AUX_I.md",
  "5afef24b5a29abb6bb25f7730c3203d7fab1f8c1a0ac986c2a71339dc10a6479"
 ],
 "1910": [
  "cl1329_keyan11/aux_28i/CLAIMS_HANDOFF_AUX_I.txt",
  "45efb737a9262cf8b95aeb7c77241ba0fc62a7b1f1ae9826bf675caeb00b1e0f"
 ],
 "1911": [
  "cl1329_keyan11/aux_28i_key/HANDOFF_A25_KEY.md",
  "6cc334e629fe78bba3af072205c9c581f7cc5546563de567d010f87966a8c497"
 ],
 "1912": [
  "cl1329_keyan11/aux_28i_key/CLAIMS_HANDOFF_A25_KEY.txt",
  "3138afcdf4a3afb9466f6ac9be27c9742486c87d087e80b82a158445c366340a"
 ],
 "1913": [
  "cl1329_keyan11/aux_nd_28j/zero_j.py",
  "b72b637b82f199d748417ff4fae7c3a58ff1b1059ea91e69f8f907e7f21b5f4e"
 ],
 "1914": [
  "cl1329_keyan11/aux_nd_28j/records/zero_j.txt",
  "237db7a6e62cf9e0f64cff10a999def8e72c1f67f3cbbbfe7cd695e3f85c5177"
 ],
 "1915": [
  "cl1329_keyan11/aux_nd_28j/ports_j.py",
  "774aeb7a2133d7f5b45b6617828091504c9711c7a0eea27da8dc6178ef754422"
 ],
 "1916": [
  "cl1329_keyan11/aux_nd_28j/records/ports_j.txt",
  "e56c12a0b1e5140b28f7f83cf41634ee7d1243a9a87640cc45411665e4608851"
 ],
 "1917": [
  "cl1329_keyan11/aux_nd_28j/trace_j.py",
  "a671ed0bfe40813dd9c376004d81bdf0d478cd0767ee10c1d736c1fdf970c0dd"
 ],
 "1918": [
  "cl1329_keyan11/aux_nd_28j/records/trace_j.txt",
  "f59a55da3549f232f12e6e5a7e24d3f58c7c2e4df8dda99ef5ccd8c04ce8b3f2"
 ],
 "1919": [
  "cl1329_keyan11/aux_nd_28j/lineage_j.py",
  "b189edaa3e0f52429bff73c4431b79ffa88e85226ab74051b10c828bf5a44c68"
 ],
 "1920": [
  "cl1329_keyan11/aux_nd_28j/records/lineage_j.txt",
  "2f67e63d5b0fa229032d38b6bf0e4071dbed0bf2c9591c39ad696a7446b761a8"
 ],
 "1921": [
  "cl1329_keyan11/aux_nd_28j/issued_j.py",
  "d1261ad064e315024c3b46a30694736359f518634197c34c64121937c07781bf"
 ],
 "1922": [
  "cl1329_keyan11/aux_nd_28j/records/issued_j.txt",
  "13cbdc2a94e9360d03bfbf4598440475059e89992dde224296667186a37ee86f"
 ],
 "1923": [
  "cl1329_keyan11/aux_nd_28j/export_j.py",
  "ddd4498d30fc448ea4d7f1882be339c874047a9706ec7a43952796bdbbd7508d"
 ],
 "1924": [
  "cl1329_keyan11/aux_nd_28j/records/export_j.txt",
  "bbda72b5cebe20b6988d8485c1061893aaa41db71763d7ad7e41e89c4c033341"
 ],
 "1925": [
  "cl1329_keyan11/aux_nd_28j/origin_j.py",
  "ba8d7acc00961efe594236550bd59a9571fe42b5f239d86cd6bc5ad6c2a522e1"
 ],
 "1926": [
  "cl1329_keyan11/aux_nd_28j/records/origin_j.txt",
  "4244672070e8343cf4f972c6a8b2bf6a1c949c7615ce42706600136c359bafb4"
 ],
 "1927": [
  "cl1329_keyan11/aux_nd_28j/show_origin_j.py",
  "d13b8ae685819bc02091fbcb6b17248c58cce1aa6768d98461fbd6f86890ef84"
 ],
 "1928": [
  "cl1329_keyan11/aux_nd_28j/records/show_origin_j.txt",
  "2633c742d1f69d5ddf90fa491132ec911dc193c1ade6e4241b519f29d66ee1ba"
 ],
 "1929": [
  "cl1329_keyan11/aux_nd_28j/records/reason_origin_j.txt",
  "40e1f02f6295d861f43d0a1732c34fcc82f5a7c67f6fb8609fece13db8806264"
 ],
 "1930": [
  "cl1329_keyan11/aux_nd_28j/diff_origin_j.py",
  "c8e9eb79385324a85c296d5b04ebceac534a46861df188f216eb09f88fd4135c"
 ],
 "1931": [
  "cl1329_keyan11/aux_nd_28j/records/diff_origin_j.txt",
  "51e09ad4058d3aabe85b817f3ec2e1d197641d24d7695c1bdf7ba02ff44b238e"
 ],
 "1932": [
  "cl1329_keyan11/aux_nd_28j/origin_j_e1.py",
  "5080b32be4635c732ee5de74c404ba9aebf0d9434d2b1b415a98d8d811a9881c"
 ],
 "1933": [
  "cl1329_keyan11/aux_nd_28j/records/origin_j_e1.txt",
  "f346b79df0b9b707756aec82615fa28039a94ef1a27545e98c12560e762e6ec0"
 ],
 "1934": [
  "cl1347_coordinator_20261226/HANDOVER_TO_CODEX_COORDINATOR_20261226.md",
  "07a108e8a30ffd4f92bd0712907a2e15696e4ec3fa5498996655a41254edeaa1"
 ],
 "1935": [
  "cl1329_keyan11/aux_nd_28j/supp_j.py",
  "1332ba32bc25decaaad97dbc4e9dac930f4ab0864746aaf9ce9b2e3f9f7d3537"
 ],
 "1936": [
  "cl1329_keyan11/aux_nd_28j/records/supp_j.txt",
  "ed3f8feff4381fd5dcc9ac14c7b9e531b95ff784f25f3f96cb31bb45fbdf62d6"
 ],
 "1937": [
  "cl1329_keyan11/aux_nd_28j/cells_j.py",
  "8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825"
 ],
 "1938": [
  "cl1329_keyan11/aux_nd_28j/menu_j.py",
  "17f9857c05ecc3365e583967a4f02e6e919bfa9dcd122ca3079189fb4b6f9245"
 ],
 "1939": [
  "cl1329_keyan11/aux_nd_28j/reuse_j.py",
  "1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0"
 ],
 "1940": [
  "cl1329_keyan11/aux_nd_28j/last_j.py",
  "d15bbf24548094dfb7bf331647511afd201976365d31d6af377b89c57133a260"
 ],
 "1941": [
  "cl1329_keyan11/aux_nd_28j/records/last_j.txt",
  "b3fe5a5d3a115078b6152c48a532561d25a048093da75a487457895b22397411"
 ],
 "1942": [
  "cl1329_keyan11/aux_nd_28j/gate_i.py",
  "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569"
 ],
 "1943": [
  "cl1329_keyan11/aux_nd_28j/verify_j.py",
  "1dcb30894b6dbbb07a46c79a4f59f94ce128cad4578fd01646ad96942cfdff1f"
 ],
 "1944": [
  "cl1329_keyan11/aux_nd_28j/PLAN_J.md",
  "3531bdaa54d6d9f16676895649eaae41fc743bfb797928aaa0c27a7f0cb060ef"
 ],
 "1945": [
  "cl1329_keyan11/aux_nd_28j/CLAIMS_PLAN_J.txt",
  "daf17bdd1a9e37155aee470b2201fd430507a5d3527a294a416b9f892ce50589"
 ],
 "1946": [
  "cl1329_keyan11/aux_nd_28j/records/gate_plan_j.txt",
  "2f12025c92ba37ee38597c7558974e1b6c560bc2047d94ca61fb5ff1596398ab"
 ],
 "1947": [
  "cl1329_keyan11/aux_nd_28j/records/A24_j.txt",
  "778395337e7747e267116dbcdde054c668f951039a17c15b3da11c9251f72b65"
 ],
 "1948": [
  "cl1329_keyan11/aux_nd_28j/records/A25_j.txt",
  "a09cc5989ab8541887213e1acacdd7f4f4e69e834fc05daa681baa7245fd865b"
 ],
 "1949": [
  "cl1329_keyan11/aux_nd_28j/records/A26_j.txt",
  "2203a8dd532817ff600d2df6f3869e258b12f1acded50f16de89d9dfd4a11a41"
 ],
 "1950": [
  "cl1329_keyan11/aux_nd_28j/records/A27_j.txt",
  "082a96e9a28db7a0ab596580ebb3b11c9ddf7c25f7faa3e03d9db954df73ce3a"
 ],
 "1951": [
  "cl_mainline_coord_resume_20261226/takeover/AUX_REGISTER_20261228_r3.md",
  "7eda3b6e6b11f958e31435579448e8510af800a70184c4e298ccc2a99d5c2001"
 ],
 "2006": [
  "cl1329_keyan11/b2_1226/deliv3/B3_ITEM4B_SPEED_LAYERS_R2_20261226.md",
  "bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470"
 ],
 "2010": [
  "cl1329_keyan11/b2_1226/deliv/B2_BATCH1_NULL_SEC2_ANSWERS_20261226.md",
  "b37f7d35c815eee92b291cdba9d053735224c3f2de0f3fe47ba6fa5ab6282dd1"
 ],
 "2011": [
  "cl1329_keyan11/b2_1226/deliv/B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md",
  "c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9"
 ],
 "2012": [
  "cl1329_keyan11/deep_1225/sec4/deliv/DELIV_SEC4_20261226_r4.md",
  "d89388875b31763a09f91fcb7fbbe91cd49a1a4342097dab4fbf200faef2e013"
 ],
 "2014": [
  "cl1329_keyan11/b2_1226/deliv/B2_NULLCORE_LEDGERS_20261226.md",
  "d54ec18fb633051a849455a0a4b17d4a7b804e3e1ddf526244142a875d28c98c"
 ],
 "2021": [
  "cl1329_keyan11/resp_b/response_core.py",
  "536c2e4fb09508f4287b2b5eb115b054ee60be94ed62527f41c5e7e92ce4ccbe"
 ],
 "2046": [
  "cl1329_keyan11/deliv_1225b/MAINLINE_REJOIN_RESP_20261225_r3.md",
  "6ca23974fd16c318d0469b1db24627548414f1c1eb244e3a75afc596713565ae"
 ],
 "2049": [
  "cl1329_keyan11/deep_1225/deliv/DELIV_DEEPEN_B1_20261225_r2.md",
  "8697b91d81cda55430df8358894a3c4fd7c68e27e8fc25acf2460b8d3f284463"
 ],
 "2050": [
  "cl1329_keyan11/deep_1225/sec2/deliv/DELIV_SEC2_SEC3_20261225.md",
  "dbbda8c3c09e893df87e8dc09094276114deec11e959d175269df1c93f84d03d"
 ],
 "2060": [
  "cl1329_keyan11/deep_1225/sec4/deep_sec4_01.py",
  "e441bec0d7a96128c22b547147cb01e51491ba190ac3eb5081b2a6ecaf29d5e0"
 ],
 "2062": [
  "cl1329_keyan11/b2_1226/pc_fields_four_1227/HANDOFF_WOMD_FOUR_FIELDS_PC_20261227.md",
  "23da35626dcd41920df14ec2052b0f61e5c3b3fa3c02339c3fe3b5dffd61f358"
 ],
 "2071": [
  "cl1329_keyan11/b2_1226/null_table_01.py",
  "44b3b87b8cd0a2b23680a710fb2ebbfee2d09cadc15e4ec1e389c6af76b736f2"
 ],
 "2103": [
  "cl1329_keyan11/ORDER_TONGCHOU_REJOIN_SCOPE_RESPONSE_TABLE_20261225.md",
  "f5ca451b3f27e8808c9ff8c10ad351b4e11e57731e2126bebb0bcb2a823700d3"
 ],
 "2108": [
  "cl1329_keyan11/resp/ndp_delivery/MAINLINE_RESPONSE_TABLE_NDPNET_20261225.md",
  "114684903fe9400ad79be9c161256f434ba921ce8e4a46a53fa77dd3a41d1027"
 ],
 "2113": [
  "cl1329_keyan11/b2_1226/pc_fallback_same_windows_1226/columns.py",
  "c225a753c9062980b575fd9a45f5b1a1dde5dea8d08fff480291b34b9f94f976"
 ],
 "2125": [
  "cl1329_keyan11/deep_1225/sec2/code241_b12/b12.py",
  "77782cd9c89bc153ab6e7001336997184daa9f86c966315fb1a6b7dc45992411"
 ],
 "2134": [
  "cl1329_keyan11/deep_1225/deep_02.py",
  "72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2"
 ],
 "2139": [
  "cl1329_keyan11/b2_1226/pc_fallback_folds_1226/fallback.py",
  "409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046"
 ],
 "2163": [
  "cl1329_keyan11/resp/response_core.py",
  "536c2e4fb09508f4287b2b5eb115b054ee60be94ed62527f41c5e7e92ce4ccbe"
 ],
 "2165": [
  "cl1329_keyan11/resp/resp_run.py",
  "0d8e06c378deadb3b9026b18b8ff87af2ba23122d2b8bb647cf430504f5bfe3c"
 ],
 "2184": [
  "cl1329_keyan11/b2_1226/make_b3_tables_03.py",
  "138ce74c24b07654bbb2feb049159c1806c0b08885b7cef5c6a1acb50ae30ef0"
 ],
 "2218": [
  "cl1329_keyan11/resp/model_delivery/render_model_tables_01.py",
  "ddd4315cb781fd970fe74ad854ee3fff04b2d2b7680e155034ba97f17ff32741"
 ],
 "2332": [
  "cl1329_keyan11/b2_1226/fstat_keys_01.py",
  "0b7cb6d329ac832010af4f6abd1f1f63e74f53d0f564ad58db48993c80888ce2"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import re
hide=re.compile(r'(?i)dense|/home/|[A-Z]:\\|\.npz|\.pkl|\.json|\.npy|restricted|sealed|\.bin|\.tsv|\.csv|/mnt/|[a-f0-9]{24}|/data/|/root/|identity|\.log\b|[0-9]+\.[0-9]+\.[0-9]+\.')
def emit(n,scope,pat=None):
    rows=raw(n)
    for i,s in enumerate(rows,1):
        if any(a<=i<=b for a,b in scope) and s.strip() and not hide.search(s):
            if not pat or re.search(pat,s,re.I):
                print(n,i,s.rstrip())

for i,s in enumerate(raw(1951),1):
    if re.search(r'^C(?:139|143|146|177|202|206|207) \|',s):
        p=s.split('|')[2].strip().replace('\\','/')
        if 'cl1329_keyan11/' in p and p.endswith(('.md','.py')) and not hide.search(p) and not re.search('(?i)private|donor_owner|truth|sealed|reject|refus|fault|stop|custody|protect|held|identity|/tree/',p):
            print('index',1951,i,s.split('|')[0],p,s.split('|')[3].strip())
        else: print('outside own ordinary index',1951,i,s.split('|')[0])
    elif re.search(r'\bA(?:03|05|09|10|11)\b',s) and not hide.search(s):
        print(1951,i,s[:230])
for n in (2046,2108,2011,2012,2006,2010):
    for i,s in enumerate(raw(n),1):
        if s.startswith(chr(96)*3):break
        if s.startswith('|'):continue
        if re.search(r'等次数|\bK2\b|同次数|删.+换入|#\d{4,}|^.*?(?:已交|未交|送达|逐窗有没有|没有存|门前|预测的修正|没有.*?列)',s):
            print('pointers',n,i,re.findall(r'#\d{4,}|等次数|\bK2\b|同次数|删.{0,6}换入|已交|未交|送达|逐窗有没有|没有存|门前|预测的修正|退出码|退出|表头|\[C\d+\]',s))
for i,s in enumerate(raw(1615),1):
    if re.match(r'^scope (?:A03|A04|A05|A09|A10|A11) ',s):print(i,s)
for n in (1937,1938,1939,1641,1714):
    emit(n,[(1,500)],r'^def |^class ')
for n,p,q in [(1947,1,5),(1948,4,5),(1949,5,4),(1950,4,4)]:
    lines=raw(n)
    ck('positive comparisons '+str(n),sum(s.startswith('PASS ') for s in lines),p)
    ck('negative comparisons '+str(n),sum(s.startswith('REJECT ') for s in lines),q)
    ck('return '+str(n),lines[-1],'exit observed 0 expected 0')
print('RESULT: PASS')
