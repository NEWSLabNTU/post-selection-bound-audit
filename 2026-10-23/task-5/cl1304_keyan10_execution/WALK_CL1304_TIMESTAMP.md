# CL1304 · 登记程序逐步走查 [C001]
Tier 3 - Unverified premises could invalidate a one-time decision. Preserve the record and withhold new execution.
Action: none

科研（10） · {{NOW}} 台北 · T5 / cl635_skills_release_active · v6 · research-core 与 research-analysis · 准备与既有证据 [C002][C003][C004]


首版把走查与证据合在设计页，P9 要求单列两份实际绑定。首件保留不流转。当前脚本仅将执行计划及相邻回执换为修正件，检查逻辑、目标和两行未变。更正后的程序已重新 inspect，尚无提交 [C005][C006][C007][C008][C009][C010][C011][C012]。

1. 按原 CL1227 检查 Git 根、分支、唯一取送地址、换行设置及空工作区。核旧签、授权和清单的实际字节，CL148 至原 Wayformer 和 CL1227 的祖先，既有计划与上次清单，目标名不存在，远端主分支未变 [C013][C014][C009][C010][C001]。
2. 两次修改仓库前均须核修正计划通过、脚本摘要、来源、仓库和目标。提交前核远端与父。独占建文件、只暂存这一项，核暂存字节及唯一路径，再单独提交。以提交中的树和父记录查误发 [C009][C010][C015]。
3. push 按实算提交复查，远端必须仍为原父，普通快进，仅发 main。失败停报，不自动重发。远端与子提交相等才在新目录克隆两代。核 URL、HEAD、父、唯一新增位置、来源原字节和时间，任何不符保留记录即停 [C009][C010][C001]。

## 原件定位

代号对应下列本机原件，行号从 1 起。表内脚本名为同目录候选，待签事项均未执行。

AA00 [C001]　H91 [C002]　H92 [C003]　AA05 [C004]　TT07 [C005]　TT09 [C006]　TT11 [C007]　TT12 [C008]　TT16 [C009]　TT17 [C010]　TT24 [C011]　H14 [C012]　TT01 [C013]　TT02 [C014]　O09 [C015]

```claims
C001 | sha | T5\cl1304_keyan10_execution\OWNER_CL1304.txt | c1f7ee07c66cd4b597ce2235e91a1acd01cb8334a6d58d97e2baf4511af026c3
C002 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C004 | sha | T5\cl1304_keyan10_execution\REGISTER_CL1304.tsv | f7d6950ccdedc9b3584db2d0e480900b40c46009444c94921f68a35daa687795
C005 | sha | T5\cl1304_keyan10_execution\work\push_cl1304.py | 58c645e75eef670fabd9e7a3dd55477734318e9e9d9090b9df0e0a5a33a64ee5
C006 | sha | T5\cl1304_keyan10_execution\DESIGN_CL1304_TIMESTAMP_20261216.md | 929ad85886741289ec6e4c91546bf41a14de2758f553e7bee700f5aed0dba5b5
C007 | sha | T5\cl1304_keyan10_execution\PLAN_CL1304_PUSH.md | 393e93597036cce2e9e1904b4938d6648e66a600b08d0864608c0fc3aa3156db
C008 | sha | T5\cl1304_keyan10_execution\CLAIMS_PLAN_CL1304_PUSH.txt | 4d3f597fa31d1cb2de22cfebdbf3473deb9a37322d7df08c514f7c6463207c83
C009 | sha | T5\cl1304_keyan10_execution\work\push_cl1304_r2.py | d5edf70dfa07f7af2b8906a386b79cc37b9cdaa0a210b18a3a02494ab758b0cd
C010 | sha | T5\cl1304_keyan10_execution\work\inspect2.txt | 8ba77a141058d47ee337b88750a8d9a94a0e3fffdd0de999301ed94d4503a7ec
C011 | sha | T5\cl958_reviewer_tools_v6\r3\review_rules.py | 1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505
C012 | sha | T5\cl1270_coordination_record\RECORD_CL1270_LEDGER_AND_DELIVERY_r2.md | e92a0e2ee9f2eba4c2b083f05161be8fe96573b03aa83ee5e5081a473e19fad2
C013 | sha | T5\cl1227_wf_o4_b_owner_record\push_cl1227.py | acc8652d2163e9aef86fa952a4001c5d5ff1012e73c9b5f6d2e47ad032d0c002
C014 | sha | T5\cl1227_wf_o4_b_owner_record\CHECK_CL1227.txt | dfccaa44621627b7a385985861096195dbb84e299ff573ae84f0169f62cd1adb
C015 | sha | T5\cl1303_keyan10_mainlines\service\SHA256_CL1303_CUSTODY.txt | d3bc45c85b6a40023b31bbe89281413e527bf07f65802ee8fbe1e2568cca7b3b
```
