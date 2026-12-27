# MTR WOMD　接续入口本机差异验收计划 [C1860][C1861]

Tier 1 - 首次使用前冻结。只重放先前合成的正常双帧，不触及旧实收目录。现场连接及接续均由统筹另派 [C1860][C1864][C1726]。
Action: none
台北 2026-12-27 17:45。检查脚本统一为 records/check_resume_leaf.py，SHA-256 8f4c3bc32992380d1e49fe23872015c5ead7b2fabc690a6e5384ced9a8be20cf。替身 records/replay_resume_frames.py，SHA-256 298e6b3c79b9df918e878a17dd8baf0316c812e771813fae8b1888004f8bab33。检查输出为同名文本，替身双流和登记均落本机隔离目录。原组合及原六例不复跑 [C1871][C1870][C1860][C1646][C1649][C1722][C1725]。

## 每项均使用上述两件及本单第七、九行 [C1871][C1870][C1860]

1. 单处差异。正例以新叶名反向替换一次，必须逐字等于原资源接收器。反例只改新叶名末字符，必须不能还原。原请求和契约前后摘要保持已审值 [C1871][C1860][C1868][C1869][C1677][C1675][C1676]。
2. 入口自核、组件和目录边界。正例以新件摘要通过原 checked，原 components 核包装器和组件绑定。仅一个父路径，原独享检查须返回整数且等于传入数，父路径须为目录，目标须未占。反例只改入口摘要首字符，须由原件以 pin 拒绝 [C1871][C1868][C1621][C1830][C1860]。
3. 完整收件和拒覆盖。正例以归档清单第 39–43 行的合成帧、首证与两份投影作参照，按原替身窗数，只在隔离父目录下用新叶名。原接收器须先首行再整趟，两投影同原件，首证只换接收器摘要，替身传输及两段均零退，普通票只存元信息和请求。反例只改目标占用为已存在，须在再次登记和启动替身前拒绝，原字节不变 [C1871][C1870][C1860][C1726][C1725][C1644][C1868]。

原资源接收器只作保留证据和反向还原参照，新入口只作本机备审。通过本计划不构成现场核验 [C1860][C1677][C1868]。

```claims
C1860 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECOVERY_MTR_SCG_12747_PC_20261227.md | 228f9cef35bec4649197fe8ff7b4d5ac569fff1fcafb50b2bef30ae56ae90007
C1861 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECOVERY_MTR_SCG_12747_PC_20261227.txt | fd4c2b31c52e58def41d3ff1423b1f5ae02fdd64ebf1d1ab112c70f627741e93
C1864 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_SC_AFTER_TIMEOUT_20261227.json | 8b5d18f38942cb53dae2b7aad53e5327a91b6c4adea2451754179aef2fc0eda9
C1726 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\resource_files_bound.tsv | 65d5713fc17610992491ecb240bb513cd6b6f823d797c0f44d7902a04d0ee7f6
C1871 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\check_resume_leaf.py | 8f4c3bc32992380d1e49fe23872015c5ead7b2fabc690a6e5384ced9a8be20cf
C1870 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\replay_resume_frames.py | 298e6b3c79b9df918e878a17dd8baf0316c812e771813fae8b1888004f8bab33
C1646 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\PLAN_VISIT_27.md | 80249ba40e33c0d28bd8d1f8a561e52a1dc0210e0d854aa3ad78cf3a409098ed
C1649 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\check_visit.txt | 5c37cab3b90da04836f3fc3edf761d8db213d2508314e1117c8046c1fb361a17
C1722 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\CPU_ENTRY_SIX_27.md | febd58d5b7eceb4b6e631534404284daf7c71bbf8282c10de208a4fa977dab71
C1725 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\verify_cpu_entry.txt | 977b0a5c6e712bd03688d5de0c86c82080642fa08fd2b837c7c0b26811bd84e9
C1868 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\visit_receive_resume.py | 3d0375d74e6c451de324db356d690167eb4dd1ec103d38b3f05c625df26fcff5
C1869 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\resume_leaf.diff | 2c96cd04bdd85ea9aa87df36ca5a74cc85d421201cfdfcb005e848c8709040d0
C1677 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\visit_receive_resource.py | 7966af94f3120362b5ed223c524b6609c91256177cce1367c8471e52f3b7a1f4
C1675 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\one_visit_resource.sh | 55a4d1c34c56bcdb3e70519a799a953861976c09f926a6b5d98a1761abe3a24c
C1676 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\contract_resource.json | f7f8ba88da493bf790ceaaa3dc803786a41834a88cc37c888afdcae320b11d6b
C1621 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\accepted_pc.py | 64df4de2c7cdc5190e0b9c0d1666fad1dd037dd7e2fe928522f985e96c26d811
C1830 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DECISION_MTR_PC_INSPECT_COUNT_20261227.md | 9f4f5212d04fd428e5803c273e9c3e6dbbe03595b5cb304b7026be5b671423bf
C1644 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\mock_visit.py | b76a1e8bf323dba627907df5f32a169f16816907e05f0bdf39f66be61882416c
```
