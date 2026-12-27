# Wayformer nuPlan 7b　241 独立比对复核

Tier 3 - 仅用原位行政凭据核验独立比对。未调远端、读取实际场景、预测或标签。本页不授权下一阶段〔[C01]–[C11][C19]–[C25]〕。
Action: none
Kind: supplement

**受理依据。** WF7B241_COMPARE_A01 沿原构建、本轮签署、首次输入前实封及独立增补。比对订单为 959697f1bd04e1649253dad370de71a2a2042953fac4e313d4c70ab0109f38b3〔[C12]〕，原岗受理的 accepted.json 为 96e4d917dfbf870517b06b219cbb14afde6d3878db44fa94966ec974bfab96c1〔[C20][C22]〕。后续核对须使用 [C33] 绑定的 comparison_sha256 原字段，保持与三份原始凭据的对应关系〔[C03][C06][C12]–[C22][C27]–[C33]〕。

**经过。** 台北 2026 年 12 月 22 日，原启动 #10466、同号完成标志 #10473、终收 #10474 按此顺序核回。原站比对结束于 14:44:45，计量共 104 次〔[C22][C32]〕。受理在时限内，三次请求与回执的原始摘要、主机和退出记录匹配，错误流均空。终件的 wait_rc=0〔[C22][C35]〕，原核销、访问摘要、受理摘要与完成标志均匹配〔[C03]–[C06][C12]–[C22][C27]–[C32]〕。

**结论。** 站端按独立来源与实际构建核对 4817 个窗口的键及各 30 位掩码，144510 位实比通过。主线仅核本次完成件中的通过标志、两项计数、比对和覆盖的绑定摘要，未查看逐窗键、城市明细或标签。该结论限输入对应关系。原件未授权生成历史输入、传输、前向或接标签。后续每阶段仍按第 13 项核准〔[C01][C03]–[C11][C19]–[C25][C30]–[C33]〕。

首稿的中文数字原文没有匹配证据的数字格式。随后一版遗漏引用的收尾引号。本版补正引用，原退件与原受理记录分别保留。未再执行现场操作或重复接收〔[C34]–[C37]〕。研究规范版本见 [C26]。

```claims
C01 | sha | T5\cl_mainline_operations_20261222\WF7B241_COMPARE_A01.md | e8d3dd6d516029a51ec78ed57b932fc12d30c6732b61311fcedb13cf9eb542b0
C02 | sha | T5\cl_mainline_operations_20261222\CLAIMS_WF7B241_COMPARE_A01.txt | 81e8023a62f36832bc356fd51619741ac346531beb8203a53f3e6944ec10a37f
C03 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\compare01\compare_desk.py | d13ecd3472099ce087bd070b3796280f6a0efd1ddf8715e678901bd87b697c33
C04 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\compare01\launch_compare.py | 119a8056d6e1ce924eb9d7a78173b08a1e760b6d7ae0ae19c72f28a16c69bfaa
C05 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\parent241_pc02\s05_pc01\meter241.py | 37dc2f12b1f0b501e32a6efeb82cb0e9d94de8a2d49c48a4d744af871844cda5
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\parent241_pc02\finish_compare_pc01\finish_compare.py | d5c36fe67840b87fcb15d2b9e8dada0fd62afe9b1fc46f87f2bb9f50214a6dac
C07 | sha | T5\cl_mainline_operations_20261222\WF7B_PREINPUT_SEAL_20261222.json | ae5f52bc0923927dee0e2a254c098b058ffa71c8bd17a46cbf6ba809e57b0761
C08 | sha | T5\cl_mainline_operations_20261222\WF7B_JOINT_SEAL_20261222.json | c151a9971f0df85354d3e3b423f88a2dd6c817303eec895d00173b24ef2787c5
C09 | sha | T5\cl_mainline_operations_20261222\WF7B_ITEM13_20261222_r2.md | f33e2d0294d7bbc51a72ed3da817332f634589ac7ea0f6e1f99c424976258ef6
C10 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\build01\issue_WF7B241_BUILD_A01\accepted.json | e48846467da04b2989b7c3cba5794ed85ffb37f2814fd5b58e31eb3f794b502f
C11 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\install01\FUTURE_INVENTORY.proposal.json | 7a2944fd888369564a3039cf5a87bed516287a9ec2a4e266c3ebe57a973e2502
C12 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\compare01\issue_WF7B241_COMPARE_A01\order.json | 959697f1bd04e1649253dad370de71a2a2042953fac4e313d4c70ab0109f38b3
C13 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\compare01\issue_WF7B241_COMPARE_A01\permit.json | 3b27e1a3e667a12394772352ea97df776e9db7f028761ea32c9c4dc9fdafcffd
C14 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\compare01\issue_WF7B241_COMPARE_A01\budget.json | d192ade40c8a15e682bedadeee07edc860b1ff9fbf57ccf7370b24998dc498ff
C15 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\compare01\issue_WF7B241_COMPARE_A01\start.sh | 47da0fbe651aee3c76e565c801d1e1716c87298466d62e6485481d7813e63f0a
C16 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\compare01\issue_WF7B241_COMPARE_A01\status.sh | e6b388f16339c7f4ae5d695121343fa17eb9fbc240b9df2de1c75634cdb988fa
C17 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\compare01\issue_WF7B241_COMPARE_A01\ready.json | 7f25201fbf06fb3c46560dff50eb0c9e92855dba00492df05dfd5c8fd9cacc1b
C18 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\compare01\issue_WF7B241_COMPARE_A01\collect.sh | 7cb2d456e7d305b354690bca0e32243049ccb6f006b98c69262c5c1ec7fe0532
C19 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\compare01\issue_WF7B241_COMPARE_A01\accept.reserved | 8f410900fe1a7e0f4d6c588f8e86f5bf1a9868f997a22b7af70869b622c4a2b8
C20 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\compare01\issue_WF7B241_COMPARE_A01\accepted.json | 96e4d917dfbf870517b06b219cbb14afde6d3878db44fa94966ec974bfab96c1
C21 | sha | T5\cl_mainline_operations_20261222\wf_admin_review_01.py | da9abad8fd53adb6a7a498899f15ff9a172c106a135687bc37347240e60206ab
C22 | sha | T5\cl_mainline_operations_20261222\records\wf_compare_admin01.txt | d27d8df586f65e1da1296b18d7f9564281e9578aa2a46c4eaa6f3bdbfbb500cf
C23 | sha | T5\cl_mainline_operations_20261222\WF7B241_BUILD_RECEIPT_20261222.md | 7217d511e7859c4bf1a2123eed93f58bca63e47ae3633a81a3e5defc909416b4
C24 | sha | T5\cl_mainline_operations_20261222\CLAIMS_WF7B241_BUILD_RECEIPT_20261222.txt | 8def1c510b978d1f703db93bfc1aa6b43503e35d949002aa99f16018e39c8c23
C25 | sha | T5\cl_mainline_operations_20261222\WF7B_FINAL_RECEIPT_20261222.md | a958b0ad6c97a85c18504ca528068c3ded1fa877a2ffe7ed9d61a9231df8df33
C26 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C27 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10466_10.4.42.241\meta.json | 8e7f11e8f1dad4fd7ad94e3c07e37e372df994925154dfb2afa169c04634fdf0
C28 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10466_10.4.42.241\stdout.txt | 1fa3b77c8f75532d7f60a20be054eb8c15651632ce065e54fb1588d7fc427228
C29 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10473_10.4.42.241\meta.json | be66b08180185c141747e38a2cf8b466cb77d56128178de68669caab94e643de
C30 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10473_10.4.42.241\stdout.txt | 2e72f80b320c7dd01017634f4dfab525deeb5768c9527845d56547bab48735e9
C31 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10474_10.4.42.241\meta.json | bc8f5c2c0eaa0119e0e81390fd16f74b951044aa838a537a39fa7f8debbc3300
C32 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10474_10.4.42.241\stdout.txt | a2cdf15508895c9673b14f7166e2dd0d569cac1acc614d1a88c81283ada1664f
C33 | line | T5\cl1330_keyan10\wf\approval22\preflight13\compare01\issue_WF7B241_COMPARE_A01\accepted.json | 1 | contains "comparison_sha256":"c99b16cf901f57f763a41c4ba82d71d888a9843109b2ced27bb0a64f285f9e50"
C34 | sha | T5\cl_mainline_operations_20261222\CLAIMS_WF7B241_COMPARE_RECEIPT_20261222.txt | 8370096264856f45563342775d985e34eb9a1ce5d429fa0a4cb83dfb16544341
C35 | line | T5\cl1330_keyan10\wf\approval22\preflight13\compare01\issue_WF7B241_COMPARE_A01\accepted.json | 1 | contains "wait_rc":0"
C36 | sha | T5\cl_mainline_operations_20261222\CLAIMS_WF7B241_COMPARE_RECEIPT_20261222_r2.txt | ba50ffb39e856c160dc3b4cc1563f929444733e1261f51bf4b0c27f6c6b32a3e
C37 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\records\compare_accept_pc01.txt | 4c6aa86874e548a2fef0c9e0fb4891c758da88fdd710bf92ba7c967edb921520
```
