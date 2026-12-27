# Wayformer nuPlan 7b 补充计划 v2 私有登记回执

Tier 3 - 记录实际顺序与适用边界。任何后续变更另记，保留这次登记原件。〔[C01][C02][C08]–[C13]〕
Action: none
Kind: supplement

**已完成。** 本次登记位于原私有仓库 YatmingLuk/agent-selection-audit-registrations 的 main 分支，承接原登记父提交。普通快进只有一次，提交 [e1cbf1856df7eab9a6ecfa604c0f2b9e1438cb6d](https://github.com/YatmingLuk/agent-selection-audit-registrations/commit/e1cbf1856df7eab9a6ecfa604c0f2b9e1438cb6d)〔[C06][C07][C12]–[C19][C28]〕。核验了原路径、原提交身份、匿名读取被拒、远端分支和独立新克隆，未改历史〔[C07][C14]–[C19]〕。

## 时间顺序

以下为 2026 年 12 月 22 日台北时间，截至秒。推送返回和核见远端分别取本机通道的实际观测时刻。精确时刻见 [C16][C19]。〔[C09][C10][C16]–[C23]〕

| 事件 | 台北时间 | 证据 |
|---|---|---|
| 主分析固定 | 12:17:35 | [C09][C19] |
| 共同出手分析独立固定 | 12:47:01 | [C10][C11][C19][C27] |
| 构建发出，随后收到开始凭据 | 12:47:43 至 12:47:45 | [C19]–[C21][C24] |
| 经办方复核本人原答与本次两件 | 13:13:18 | [C01][C12]–[C17][C19] |
| 构建状态仍显示 STARTED | 13:13:21 | [C19][C22][C23] |
| v2 完整内容形成登记提交 | 13:13:33 | [C14][C16][C19] |
| 普通推送返回 | 13:13:52 | [C16][C17][C19] |
| 独立查询确认远端可见 | 13:13:56 | [C16][C19] |
| 新克隆核验完成 | 13:14:11 | [C16][C17][C19] |
| 统筹方再核原库与新克隆 | 13:14:55 | [C18][C19] |

## 可复核的范围

仅新增 CL1330_Wayformer_nuPlan_7b_supplement_v2 目录内的两件普通文件，均为 100644。统筹方分别从两份本地 Git 对象库读取提交内容，核唯一父、文件名、模式和原字节，逐一与获批稿和待推件比对。未包含研究数据、其他证据或程序〔[C02]–[C06][C12]–[C19]〕。

| 文件 | 字节 | SHA-256 |
|---|---:|---|
| PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md | 11706 | d00fde9356f3867d63a84490b8bb8352277271672cd9abcc9edc033782864438 [C02][C03][C06][C19] |
| SHA256SUMS | 101 | da402c978ed016b06f453bb3133f894322d26a2b5e44f352bd4d16151fcfee65 [C04][C06][C19] |

**论文披露。** 该补充计划在受保护构建启动后、无标签套用及接触标签前登记。依据是当时的原阶段受理记录、经办方确认与本线未签发后续阶段的记录。统筹方未查看确认输入内容、套用结果或评分结果。本次核对范围限原分工和原通道，不能由开始标志推断实际处理窗数或首次读取字节的时刻。后续按真实套用及评分时间接续登记〔[C02][C08]–[C11][C16]–[C27]〕。

**分析边界。** 保留每个目标种子入向保留率 T 的两种描述带，沿共同支持先求当日两入向改善的平均，再取跨日改善均值与目标上界均值之比。缺任一入向不报该 T。三个目标 T 的算术均值只列点值。没有新增两项难度门区间。所有补项标明“补充分析，非登记终点”〔[C01][C02][C08][C27]〕。

本次只完成登记。无标签构建、独立比较、前向、套用和封存各沿原授权。接标签、长期标量留存与汇总导出均未由本次登记开放，不能据此创建第二次读取机会〔[C01][C02][C12][C24]–[C27]〕。

```claims
C01 | sha | T5\cl_mainline_operations_20261222\OWNER_PUSH_WF7B_V2_20261222.json | 1cbbbad75c226c215d674efe634a6c1072f964c3ca6edd7c56efbf37e5df03a7
C02 | sha | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md | d00fde9356f3867d63a84490b8bb8352277271672cd9abcc9edc033782864438
C03 | sha | T5\cl1330_keyan10\wf\approval22\timestamp_pc01\staging\CL1330_Wayformer_nuPlan_7b_supplement_v2\PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md | d00fde9356f3867d63a84490b8bb8352277271672cd9abcc9edc033782864438
C04 | sha | T5\cl1330_keyan10\wf\approval22\timestamp_pc01\staging\CL1330_Wayformer_nuPlan_7b_supplement_v2\SHA256SUMS | da402c978ed016b06f453bb3133f894322d26a2b5e44f352bd4d16151fcfee65
C05 | sha | T5\cl_mainline_operations_20261222\audit_push_v2.py | 159fec00c325ad709514c3c36891165523c7e0c07713e819f111e7e1257c9c0a
C06 | sha | T5\cl_mainline_operations_20261222\records\audit_push_v2.txt | 8f14ae35f38012b5259c6774d1f5ae0698842153ae05048adf06382d583553e2
C07 | sha | T5\cl1330_keyan10\wf\approval22\timestamp_pc01\visibility01.txt | 7b6f6e5b1bfe41e88505300afcc990374b744a2796c249d1a22cd6aacf0c50fc
C08 | sha | T5\cl_mainline_operations_20261222\OWNER_SUPPLEMENT_WF7B_20261222.txt | 674a111502e06b4b1c1db95d0bbef266dd50a6a5a97988480eb4894e8634f8f4
C09 | sha | T5\cl_mainline_operations_20261222\WF7B_PREINPUT_SEAL_20261222.json | ae5f52bc0923927dee0e2a254c098b058ffa71c8bd17a46cbf6ba809e57b0761
C10 | sha | T5\cl_mainline_operations_20261222\WF7B_JOINT_SEAL_20261222.json | c151a9971f0df85354d3e3b423f88a2dd6c817303eec895d00173b24ef2787c5
C11 | sha | T5\cl_mainline_operations_20261222\PRIORITY_5_AND_WF7B_20261222_r3.md | 8771d27c2b6a4136fd1c08277f2f58f2e1cd2128b71b690fbe4e849ace2e60e9
C12 | sha | T5\cl_mainline_operations_20261222\WF7B_V2_PRIVATE_REGISTRATION_20261222_r2.md | 48f23acb3351eca3333aba4f1466973eb5ecf44457913e84163077d11fea2377
C13 | sha | T5\cl_mainline_operations_20261222\CLAIMS_WF7B_V2_PRIVATE_REGISTRATION_20261222_r2.txt | 1f6c8a30080173dc5c5c2778d5b0222d8f91d9267b56a31cfe0967c88cbdec57
C14 | sha | T5\cl1330_keyan10\wf\approval22\timestamp_pc01\register_v2.py | 6e5e1b0416fed3e90883c91f4737cccf490462c4f48833b2e9f76098b413a64b
C15 | sha | T5\cl1330_keyan10\wf\approval22\timestamp_pc01\offline_v2.py | 43c703c989446127d702721cf02c8f1022cc2392e2f15d25d46eb0ca21331626
C16 | sha | T5\cl1330_keyan10\wf\approval22\timestamp_pc01\registration_v2_01.txt | c4f3c9c462a24e93826edb7a48ab652e31a80194af064283017eb1a3587c72d1
C17 | sha | T5\cl_mainline_operations_20261222\WF7B_V2_OPERATOR_RECEIPT_20261222.json | 60f9bdc861211c9dd90f75133f054c52175b974144c82700138e83f990a14aeb
C18 | sha | T5\cl_mainline_operations_20261222\verify_private_v2_01.py | 7eaedcc7015b97a986b62282491fb0577f01a2ed7cb29b0c93b34ea0cbbc9278
C19 | sha | T5\cl_mainline_operations_20261222\records\verify_private_v2_01.txt | e3da5a74d1ca346b004c730b7105b4fe4c8dfc0081f534c6923b9b793d043eca
C20 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10448_10.4.42.241\meta.json | 8580eee5f21dfec1c1c14f374abc4398f6a8ab96e3b4f73042528e872c7fc9f4
C21 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10448_10.4.42.241\stdout.txt | 55abf5c9cb1c2813cd92fb9b71f13c6ec9b9461de310d4bbe0907f88347d2ad0
C22 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10451_10.4.42.241\meta.json | 11e808592e4e6d956ddc824921f18ba9d56cbf040a1597f786254611647d35d8
C23 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10451_10.4.42.241\stdout.txt | 469265756d6022b5e58b235090767d2ecf0581999da353f61fa7c6342e25e3ec
C24 | sha | T5\cl_mainline_operations_20261222\WF7B241_BUILD_A01.md | 4cd02008691ef2d46a1876ef294adbe225c770734daad3a790a0df12ef6ae642
C25 | sha | T5\cl_mainline_operations_20261222\WF7B_ITEM13_20261222_r2.md | f33e2d0294d7bbc51a72ed3da817332f634589ac7ea0f6e1f99c424976258ef6
C26 | sha | T5\cl1330_keyan10\wf\approval22\issue13_r3\SCOPE13.md | 88e509952bba3e27503b99f4d3c5f9fc42e341959842b1d62c3df86d42dac031
C27 | sha | T5\cl_mainline_operations_20261222\WF7B_JOINT_SCOPE_20261222_r3.md | cad1b8dc8b11f4f572ae22c510b63c23d4ced43f4f868c371a479abe51513464
C28 | sha | T5\cl1311_keyan10\work\reg2_verify.txt | 6697340f488e01a72ec2346d778340fffd627ac0197e1d1447e6e6544e10ff22
```
