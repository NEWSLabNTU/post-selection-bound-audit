# MTR WOMD　原岗接续入口本机交班 [C1860][C1861]

Tier 1 - 只换独享接收位置，旧目录和首证原地保留。本件不发站，仍需统筹另给现场单与时段 [C1860][C1856][C1864]。
Action: none
台北 2026-12-27 17:46。本机三项按冻结计划一次核毕。站点恢复限于本人通知，未作本轮连接、资源、研究读取或实号登记 [C1864][C1872][C1875][C1878]。

## 1　第零步 [C1860][C1861]

先核相邻回执存在、末行通过、正本和回执摘要相符，再核附表二十六项与三对既有凭据。本人原话对应另单一次。原号连接超时、空标准输出、无首帧与原岗停件及独核相符。未见裁定与行政件矛盾。原站请求与许可范围不变 [C1862][C1863][C1864][C1865][C1866][C1867][C1856][C1857][C1830][C1860]。

## 2　新接收器 [C1868][C1869]

- 原资源版只作还原参照。visit_receive_resume.py 第 32 行改为原独享父目录下的 mtr_womd_sc_resume_1227，反向替换还原原版全部字节。差异 records/resume_leaf.diff。原请求 one_visit_resource.sh、契约 contract_resource.json、资源门、两段计算、原口与退出要求无变化 [C1677][C1867][C1868][C1869][C1675][C1676][C1731][C1875]。
- 供新现场单核准的候选入口如下。仅从 T5 使用，尾注为来源。旧实办单不作本次发令依据 [C1860][C1868][C1675]。

```text
python -IB -X utf8 cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\visit_receive_resume.py --approved-once 3d0375d74e6c451de324db356d690167eb4dd1ec103d38b3f05c625df26fcff5 55a4d1c34c56bcdb3e70519a799a953861976c09f926a6b5d98a1761abe3a24c  # [C1868][C1675]
```

## 3　验收计划与实证 [C1872][C1873]

- 计划及相邻回执在运行前已定，原脚本和替身摘要、正例、单改反例均见原计划，检查前后相同。单处还原成立，改叶名末字符不成立。入口自核成功，改摘要首字符按预期拒绝。组件绑定一致，原父目录真实权限函数前后均核一项且为目录，新目标前后均未占。实办前须再确认当时独享与未用 [C1870][C1871][C1872][C1873][C1874][C1875][C1621][C1830]。
- 隔离收件用原合成归档四件，替身只核请求摘要并回放双帧，未执行请求。原接收器先交首行再交整趟，原合成两投影逐字一致，首证只换接收器摘要。收件和替身均真退零，两段退出来自既有合成帧。再以同名已占为反例，按计划拒绝覆盖，无第二个替身、登记或文件变化。隔离父目录权限为模拟，实际新目录未创建。原组合与六例没有重跑 [C1726][C1870][C1871][C1875][C1876][C1646][C1649][C1722][C1725]。

## 4　前提文件及命令扫描 [C1877][C1878]

自有 Codex 会话本单第 33498–33617 行，十六条输入，原扫描、逐行前提、命令与新增隔离件目录附后。唯一文字命中在第 33516 行，系查原独核文本的检索式。无本轮站端命令或观测，未读旧实收目录。无应有而缺的交件。原绑定程序按设计读依赖，末截点后仅读回扫描、写本件并以原门生成相邻回执和记录。实办仍待另单 [C1877][C1878][C1879][C1880][C1876][C1625][C1860]。

```claims
C1860 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECOVERY_MTR_SCG_12747_PC_20261227.md | 228f9cef35bec4649197fe8ff7b4d5ac569fff1fcafb50b2bef30ae56ae90007
C1861 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECOVERY_MTR_SCG_12747_PC_20261227.txt | fd4c2b31c52e58def41d3ff1423b1f5ae02fdd64ebf1d1ab112c70f627741e93
C1856 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\STOP_VISIT_12747.md | fa4e11c61c6d4f7c91c79910e4e4950fc5f71fd1619ec941dea86e437065f62d
C1864 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_SC_AFTER_TIMEOUT_20261227.json | 8b5d18f38942cb53dae2b7aad53e5327a91b6c4adea2451754179aef2fc0eda9
C1872 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\PLAN_RESUME_LEAF_27.md | 95745a4775a66852d22b7c26801800c493c0059b62cab3f39138a3be1d529169
C1875 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\check_resume_leaf.txt | 573d7ad2ef722eed2c099a98b7cd56499e35172dc46d4f40032fa1111a0a9190
C1878 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\scan_resume_leaf.txt | 247365baf2baf367640f26f0fd6f4de830bc87230b70c8b2098678ec7b73f710
C1862 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\restore_pc_zero.py | 6e9e5a52963d0a1ed54a106f56a46673301f5bf0bae980faafb2d8590a2d3089
C1863 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\restore_pc_zero.txt | aff7b1ec1c5f73698e91cb5caeac181f42d72328664d1fc9bfc5ffdda48afd87
C1865 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\review_timeout_12747.txt | cf4ba41075ad67516bc9ac4c2a43a5a39448d1f17a1d4029c3b8c8d87877e678
C1866 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\derive_resume_pc.py | b1ccfad4c2ba856584ff8148a9e96151cf26ab1c3f812f1acf3518dede384536
C1867 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\derive_resume_pc.txt | 29bf5764a767521fc5f36618f1137fba55cd0df117dd607e198be95bab274705
C1857 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\CLAIMS_STOP_VISIT_12747.txt | 5cbfd3c4180da2efd6790c93a9fc60ad3b4f4df6d8d3eea622a11e566ab6943c
C1830 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DECISION_MTR_PC_INSPECT_COUNT_20261227.md | 9f4f5212d04fd428e5803c273e9c3e6dbbe03595b5cb304b7026be5b671423bf
C1868 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\visit_receive_resume.py | 3d0375d74e6c451de324db356d690167eb4dd1ec103d38b3f05c625df26fcff5
C1869 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\resume_leaf.diff | 2c96cd04bdd85ea9aa87df36ca5a74cc85d421201cfdfcb005e848c8709040d0
C1677 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\visit_receive_resource.py | 7966af94f3120362b5ed223c524b6609c91256177cce1367c8471e52f3b7a1f4
C1675 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\one_visit_resource.sh | 55a4d1c34c56bcdb3e70519a799a953861976c09f926a6b5d98a1761abe3a24c
C1676 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\contract_resource.json | f7f8ba88da493bf790ceaaa3dc803786a41834a88cc37c888afdcae320b11d6b
C1731 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\HANDOFF_CPU_ENTRY_27.md | e8d3e8ac8bb8d4ba0c712e681d6d3f0f342fde4f254017bf4980cfbac68167f7
C1873 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\CLAIMS_PLAN_RESUME_LEAF_27.txt | eb21696008720e4fa85ad84bac76b23febec4f23575c0c5a90054b121bff23d9
C1870 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\replay_resume_frames.py | 298e6b3c79b9df918e878a17dd8baf0316c812e771813fae8b1888004f8bab33
C1871 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\check_resume_leaf.py | 8f4c3bc32992380d1e49fe23872015c5ead7b2fabc690a6e5384ced9a8be20cf
C1874 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\paper_PLAN_RESUME_LEAF_27.txt | 68611de9c986d08ed0d5bdf11312c0977895c85d9a9254ee23dc5151475e19da
C1621 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\accepted_pc.py | 64df4de2c7cdc5190e0b9c0d1666fad1dd037dd7e2fe928522f985e96c26d811
C1726 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\resource_files_bound.tsv | 65d5713fc17610992491ecb240bb513cd6b6f823d797c0f44d7902a04d0ee7f6
C1876 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\resume_capture_index.tsv | 72ce1f50376b39ce30cb66fd3e047b2a303f1ca348d43f8a5412631e4f281105
C1646 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\PLAN_VISIT_27.md | 80249ba40e33c0d28bd8d1f8a561e52a1dc0210e0d854aa3ad78cf3a409098ed
C1649 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\check_visit.txt | 5c37cab3b90da04836f3fc3edf761d8db213d2508314e1117c8046c1fb361a17
C1722 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\CPU_ENTRY_SIX_27.md | febd58d5b7eceb4b6e631534404284daf7c71bbf8282c10de208a4fa977dab71
C1725 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\verify_cpu_entry.txt | 977b0a5c6e712bd03688d5de0c86c82080642fa08fd2b837c7c0b26811bd84e9
C1877 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\scan_resume_leaf.py | d4436e9acc9da0de9fadf571c7df2b338f3a278b698a144837271168c70ea358
C1879 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\premises_resume_leaf.tsv | 61823b36c66401f00011e76f27df71970edc767c38689e21926d54b9257b086c
C1880 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\calls_resume_leaf.tsv | 39ba4a35891ff3d7aca5f08e976210073426933b2f676aa75157a19f826b2646
C1625 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\paper.py | bec0d1375454ece2406906e94daefde91153fdca16e906d7939e785b40551d07
```
