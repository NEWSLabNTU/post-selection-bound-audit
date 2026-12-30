# P12Q-29O01　241 本账户家目录行政观察交班 [C8750][C8751]
Tier 1 - 仅交本次时点的目录和配额报告，保留管理政策未证。误作临发担保会影响调度 [C8769]。
Action: none
台北 2026-12-29 14:55。第七版 research-core、research-analysis 与纪律 v4。118 环境原岗已在本会话交还短口，两项长期演练未动 [C13][C27][C1800][C4038][C5800][C7600][C8767][C8781]。

## 0　第零步及受理
相邻回执末行、填时后摘要和正文相符。19 处文件绑定按原令逐项核原回执，其中 16 件按本机原件复核，另 3 件为统筹先前两号的记录，止于统筹的回执。原首版第 5 行两处引注退件保留，本版已列原依据。与本岗任命、既有口径、原验收及交口理由未见矛盾 [C8752][C8753][C8754][C8755][C6651][C8773][C6196][C6576][C6577][C8700][C8701][C8713][C8714]。
上一时段两笔退出和无撤回、无并发短请求依本会话实名交口。本机只按编号列名和按本会话工具输入核重。发前台北 14:52:13，未见本笔既发。为保守起见以原令 14:48 起算一小时，未另发探测 [C8767][C8770][C8771][C8755]。

## 1　现场结果
第 12852 号台北 14:52:27 至 14:52:48。包装器与站端均退 0，空错，原句只发一次。实发命令完整保留在 records/pre_q29o01.txt 第 159 行，发出 LF 字节 064507542809db0db5c9b89d55912ac5a472ba89db2737b21d1b3e6adf6e5ec8 [C8706]。取回句柄 78065 及两段原输出在 records/q29o01_terminal.txt [C3895][C8756][C8758][C8772][C8774][C8775][C8782]。
唯一 P12_HOME_29O 帧在台北 14:52:48，原起止纳秒为 1798527168700586280 与 1798527168700694404。ext-family，设备 2065、目录节点 33751041。首尾两维各取较低值，可用 193,529,307,136 字节与 231,162,036 个节点，account_candidate 同值。用户、组、项目三列依次均报 inactive_report，policy 为 null [C8760][C8776][C8777][C8758][C8730]。
本次成功路径核了原主机、实际与有效身份、目录归属、同一描述符两端读数和路径回指。原 ABI 限 Linux 小端 x86_64、八字节 long、内核至少 5.14。仅由 443 的 GETINFO 返回 ESRCH 得到上述三列，本次未走活动上限读值分支。未取得独立的管理端证明、其他目录的继承关系或临发时的并发承诺，不推断无限额或可启动。调度仍需另核这些条件和同时点资源 [C8728][C8729][C8731][C8732][C8733][C8778][C8779][C8783][C8769]。

## 2　验收计划及实收
P1　原 PLAN_HOME2.md 95663752bdf1f69d70f06f67f52fe57200c08a6527229e77e614d89b3fb0b64a [C8708]、相邻回执 4e1c1838740c9dec1fc7196f83394eb013771898fd081f7040c4684d66f10ddc [C8709] 及 accept_home2.py b3fe8fb1c0a17119ebba04121efd037b88d167c1f6d0717cb5cc9d06abd6d1ab [C8707]，复用 records/accept_home2.txt 3679d352abe3a702403df3f43ded10e3154b2d11fdbfd08ef8618994ed40f7a1 [C8710]。同一受审请求的 24 项本机首验已核，三列均报未启用时取盘面下界，单改内核调用为权限拒绝即退。未重跑 [C8768][C8736][C8738][C8739][C8740][C8741][C8784]。
P2　按原令第 2 项实收。pre_q29o01.py b75edc6ee19c653de67c2c6d9e2a3bd45e3bc71409a86ddaaa91af8cb54f3b59 [C8754] 和 post_q29o01.py c94a27a63bff181b88073808addf404c405c7c925ed02490615af99d61e910ca [C8757] 分别锁定后执行。接受原请求、两端零退、单帧、空错及适用范围相符，单改远端退出码为非零即不收。原件未改写或重放。逐项观察、预期及帧核见 records/pre_q29o01.txt 与 records/post_q29o01.txt [C8769][C8755][C8758]。

## 3　前提文件与扫描
原口 12852_10.4.42.241 的 request.txt 第 1–89 行 d3faa88fb93b5b14af59660bf5779e83447acedd13e6d678434cdb99a7c56352 [C8759] 为包装器本机 CRLF 副本，逐字核与原 LF 请求的换行关系。stdout.txt 第 1 行 cf16e57520ab99fb32857db55b2e9959331021c6540638e23b8ccb0dd2895f88 [C8760]，stderr.txt 空 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 [C8761]，meta.json 第 1–10 行 a5361de0f9d7907692940802fdf5c654f53449ff160eb4de45c06bb154149fe3 [C8762]。元记录与两流及请求摘要吻合 [C8758][C8781]。
原样附本岗 Codex 会话 scan_q29o01.py 0532afe138b2ffa24747bfde946baf676febd07866eba632e6385098f3966487 [C8765] 及 records/scan_q29o01.txt 82a66b8dfcdfc4ddaed7c834e233bd26997e32c676556e44b2d3f32b70cdf23b [C8766]，第 2 行列源和起止，快照 21 次工具输入。唯一词面来自扫描说明中的包装器名称。动态路径、实际命令和角色详见底单及末段手补。其后仅补本机交接、原门填时、回执与摘要读回。未见本笔应存却缺的原件，未证范围见第 1 节 [C8780][C8781][C8758]。

SUPERSEDED-OK owner_primary29h.json 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C4038][C7600]。
SUPERSEDED-OK owner_primary_29n.json 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5800][C7600]。
SUPERSEDED-OK ssh_log.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C3895][C7600]。
SUPERSEDED-OK P12_BUDGET_29N.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6196][C7600]。
SUPERSEDED-OK HANDOFF_QUOTA_O.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6576][C7600]。
SUPERSEDED-OK CLAIMS_HANDOFF_QUOTA_O.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6577][C7600]。
SUPERSEDED-OK CLAIMS_P12_HOME_OBSERVE_29O.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6651][C7600]。

```claims
C7600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29N.md | c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C5800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C3895 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C6196 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945
C8700 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_PREP_LIVE_LINKS_29O.md | 71dab0e3cdd06edab71606e4262862c4d4160c4b21691e436d59461e08fde57d
C8701 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_PREP_LIVE_LINKS_29O.txt | 3f67eee2372fb98f68883a1a0f93dbfbdde4d4eb7a7a9d0591bcbea83defd637
C6576 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\HANDOFF_QUOTA_O.md | 4ab1c7ed5b9ef71bf105f1671d161e000d73976750daf3d46a449b436967730e
C6577 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\CLAIMS_HANDOFF_QUOTA_O.txt | ed240286f16c164022e9dc513fc933cf3b62e090f5d38d03e33cf2dce6cc73bc
C8706 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\P12_HOME_EFFECTIVE_29O.sh | 064507542809db0db5c9b89d55912ac5a472ba89db2737b21d1b3e6adf6e5ec8
C8707 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\accept_home2.py | b3fe8fb1c0a17119ebba04121efd037b88d167c1f6d0717cb5cc9d06abd6d1ab
C8708 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\PLAN_HOME2.md | 95663752bdf1f69d70f06f67f52fe57200c08a6527229e77e614d89b3fb0b64a
C8709 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\CLAIMS_PLAN_HOME2.txt | 4e1c1838740c9dec1fc7196f83394eb013771898fd081f7040c4684d66f10ddc
C8710 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\accept_home2.txt | 3679d352abe3a702403df3f43ded10e3154b2d11fdbfd08ef8618994ed40f7a1
C8713 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\HANDOFF_HOME2.md | 793eb994e725ef71f93d1b65f57120d75aeb4ca1ebbf41d937a9e686cfdf03e0
C8714 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\CLAIMS_HANDOFF_HOME2.txt | 7de674d4740ba5f4b10a436411aa345428a44c61eafbcae5828736ec9944ba52
C8750 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_HOME_OBSERVE_29O_r2.md | d42b53513caa7602a91826dd30401ead197223c3eade8a2f8c42d443c9d22c40
C8751 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_HOME_OBSERVE_29O_r2.txt | fde05f2708b21c52ae44c80dfa331c7c7ffcb95fa3ab5d6308d3548279eec723
C8752 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step0_q29o01.py | bcea945dc50974fb6cec427fe334b08ddb1adb13305f76a1daf9f5aebc54aab6
C8753 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\records\step0_q29o01.txt | 42ee7bcdf10c4e1ca185f1f4c8b24cba7f2008057e8bad4682c9a8e65ccb3f71
C6651 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_HOME_OBSERVE_29O.txt | 4d583a032dd6f54717a84092bfd305e14142cfe9db213696d9113d335575dee3
C8754 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\pre_q29o01.py | b75edc6ee19c653de67c2c6d9e2a3bd45e3bc71409a86ddaaa91af8cb54f3b59
C8755 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\pre_q29o01.txt | 0067a8e19221ef94b819ec70593dbddc5b642d41aa77a3f6409adc20a8eba4d6
C8756 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\q29o01_terminal.txt | f3ddbf7d0b4a7de0d64d0ae0d62fe4f20e11788d0e2f78d55091fdd94adc2575
C8757 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\post_q29o01.py | c94a27a63bff181b88073808addf404c405c7c925ed02490615af99d61e910ca
C8758 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\post_q29o01.txt | 3175c094835099887d87be5f0eb9a2bd9fe6f262894a8c5e6f9f7041231ee504
C8759 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12852_10.4.42.241\request.txt | d3faa88fb93b5b14af59660bf5779e83447acedd13e6d678434cdb99a7c56352
C8760 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12852_10.4.42.241\stdout.txt | cf16e57520ab99fb32857db55b2e9959331021c6540638e23b8ccb0dd2895f88
C8761 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12852_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C8762 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12852_10.4.42.241\meta.json | a5361de0f9d7907692940802fdf5c654f53449ff160eb4de45c06bb154149fe3
C8765 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\scan_q29o01.py | 0532afe138b2ffa24747bfde946baf676febd07866eba632e6385098f3966487
C8766 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\scan_q29o01.txt | 82a66b8dfcdfc4ddaed7c834e233bd26997e32c676556e44b2d3f32b70cdf23b
C8728 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\P12_HOME_EFFECTIVE_29O.sh | 28 | contains "fd=io.open(HOME,io.O_RDONLY"
C8729 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\P12_HOME_EFFECTIVE_29O.sh | 42 | contains "inactive_report"
C8730 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\P12_HOME_EFFECTIVE_29O.sh | 63 | contains "policy=None"
C8731 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\P12_HOME_EFFECTIVE_29O.sh | 75 | contains "c.c_long(443)"
C8732 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\P12_HOME_EFFECTIVE_29O.sh | 81 | contains "0x800005"
C8733 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\P12_HOME_EFFECTIVE_29O.sh | 82 | contains "0x800007"
C8736 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\accept_home2.txt | 29 | contains "B.off observed"
C8738 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\accept_home2.txt | 44 | contains "C.denied observed"
C8739 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\accept_home2.txt | 48 | contains "total observed 24 expected 24"
C8740 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\accept_home2.txt | 51 | contains "post C8706 observed"
C8741 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\accept_home2.txt | 59 | contains "RESULT: PASS"
C8767 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_HOME_OBSERVE_29O_r2.md | 4 | contains "接到实名交口起一小时内受理一次"
C8768 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_HOME_OBSERVE_29O_r2.md | 5 | contains "仅 C6643 原请求"
C8769 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_HOME_OBSERVE_29O_r2.md | 6 | contains "原帧只作本次行政观察"
C8770 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\pre_q29o01.txt | 147 | contains "identifiable prior sends observed [] expected []"
C8771 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\pre_q29o01.txt | 158 | contains "active window observed True"
C8772 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\pre_q29o01.txt | 159 | contains "command python -B"
C8773 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\pre_q29o01.txt | 124 | contains "retained prior RESULT: REFUSE"
C8774 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\post_q29o01.txt | 31 | contains "PC real exit observed (True, 0)"
C8775 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\12852_10.4.42.241\meta.json | 7 | contains ": 0,"
C8776 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\12852_10.4.42.241\stdout.txt | 1 | contains "193529307136,231162036"
C8777 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\12852_10.4.42.241\stdout.txt | 1 | contains "inactive_report"
C8778 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\P12_HOME_EFFECTIVE_29O.sh | 49 | contains "io.path.samestat(st,after)"
C8779 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\P12_HOME_EFFECTIVE_29O.sh | 78 | contains "errno.ESRCH"
C8780 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\scan_q29o01.txt | 26 | contains "call count 21 lexical"
C8781 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\scan_q29o01.txt | 559 | contains "12852 only"
C8782 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\post_q29o01.txt | 35 | contains "0 B 0 lines"
C8783 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\P12_HOME_EFFECTIVE_29O.sh | 26 | contains ">=(5,14)"
C8784 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\pre_q29o01.txt | 126 | contains "same 24 originals observed"
```
