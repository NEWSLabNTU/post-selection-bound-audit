# 29O 第二段　P12 本账户同目录只读候选交接 [C7600][C8700][C8701]
Tier 1 - 误用站点或身份凭据会越过工程范围。本机原岗独立预备，未接站、未取研究输入、无实权 [C8720][C8721]。
Action: none
台北 2026-12-29 14:48。按第 07 版 research-core、research-analysis 及 v4 全文，只接第 2 项及共用前提 [C13][C27][C1800][C4038][C5800]。

## 0　第零步 [C8702][C8703][C8704][C8705]
本单与相邻回执核填时正文、摘要与末行通过。共用及第 2 项直接原据 21 件，补核本岗旧接口和原包装器四件。另三对交接回执符合 [C8725][C8726][C8727]。原有效配额未定，原业务进程尚待接线，原 08 安装候选与行政签认独立。未见抵触本单理由的原据。原采集器及已验接点不重跑 [C6513][C6514][C6515][C6516][C6533][C6534][C6576][C6577][C6366][C6443][C8606][C3895]。

## 1　资源单独交件 [C8721][C8722]
原口拟审一次请求 P12_HOME_EFFECTIVE_29O.sh 064507542809db0db5c9b89d55912ac5a472ba89db2737b21d1b3e6adf6e5ec8 [C8706]。本单未实发。须原岗另获原字节与时段，核唯一性后方可发。原口示例 [C3895][C6366][C8734][C8740]
`python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/ready2/P12_HOME_EFFECTIVE_29O.sh --timeout 90` [C8706][C3895]
首句沿原设备帮助，后续只开本账户目录一个描述符。目录两端取可用字节及节点较低值。只取文件系统种类、原账户及本目录相关的计费启用状态和可用下界，不返回使用明细、全量限额、组号、项目号或目录成员。没有遍历、试写、进程检查或新增安装 [C8728][C8735][C8706]。
- 适用前提为原环境的 Linux 小端 x86_64 LP64 及所列只读 ABI。代码限内核版本 5.14 起，使用 fd 的 443 调用，查询种类仅 GETINFO、本人及与本目录相符的有效组 GETQUOTA。按原站点对该 ABI 的实际支持审定。未在本机或站点验证内核行为 [C8731][C8732][C8733][C8706]。
- 单帧 interval 为本次观察起止纳秒，device、inode 供同卷同目录比对。free 与 account_candidate 依次为字节和节点。status 按用户、组、项目排列。当前候选仅解释 ext 系与 XFS。只在查询类别状态时将 ESRCH 记 inactive_report，不能据该字样单独宣称管理无限额。有效记录取适用非零软硬限较低值减已用，块上限按 1024 字节单位，负余量归零。记录对应有效位不齐、项目启用、活动组与目录不符、文件系统无法识别等，保留未证。拒绝或未知错误留原退及错误号，不换命令 [C8729][C8730][C8736][C8737][C8738]。
- 当同代账户、拟写目录继承与管理政策已核，且能确认内核确实报告各项无更紧上限，直接取该卷低值，不再要全量额度。若活跃仅取有效的较低下界。管理策略本身由调度核，脚本 policy 保留空值。若同代计费边界不同、ABI 或报告含义不明，继续留缺。可接原保底路径，不把此次独立脚本冒充上轮完整联合采样，原时窗和承诺仍由原分配锁核对 [C6576][C6577][C8606][C6443][C8730]。
- 正式收件要核原号、字节、唯一性、双流、两端实际退出和单帧。未在原入口验证前，不从此候选产生授权或启动 [C3895][C8720][C8706]。

## 2　验收计划及结果
PLAN_HOME2.md 95663752bdf1f69d70f06f67f52fe57200c08a6527229e77e614d89b3fb0b64a [C8708] 与回执 4e1c1838740c9dec1fc7196f83394eb013771898fd081f7040c4684d66f10ddc [C8709] 在验前锁定。accept_home2.py b3fe8fb1c0a17119ebba04121efd037b88d167c1f6d0717cb5cc9d06abd6d1ab [C8707] 本机一次退 0，records/accept_home2.txt 3679d352abe3a702403df3f43ded10e3154b2d11fdbfd08ef8618994ed40f7a1 [C8710]。新增 24 项通过，A 五项原头和口径、唯一目录及调用序，B 十一项状态和两维下界，C 八项单变拒绝。原口词表未命中。无权的手例在首次错误原码退出。只按拆参结果执行虚构内核和文件系统替身，未调用 Bash 或站点接口 [C8734][C8735][C8736][C8737][C8738][C8739][C8740][C8741]。

## 3　前提与扫描
本会话本单至快照 16 次调用。scan_home2.py 26e3a0fff9eacf99074a1f8591ca44e7008169a47f81e3c8f65a06b5332291c6 [C8711]，原样附 records/scan_home2.txt 2da68903934a7374c6dc0006f6062a7c0388fb284c7e3881b1fc63f7e7f99eec [C8712]。三处为守卫字段检索、守卫常量、扫描说明。逐件角色与动态调用手补见原输出。本件之后的文证、原门和回执摘要人工补列。无本单站点命令，无本机已交应在而缺的文件。未取得的现场适用性与政策见第 1 节 [C8742][C8705]。


SUPERSEDED-OK owner_primary29h.json 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C4038][C7600]。
SUPERSEDED-OK owner_primary_29n.json 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5800][C7600]。
SUPERSEDED-OK ssh_log.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C3895][C7600]。
SUPERSEDED-OK capacity_29o.sh 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6366][C7600]。
SUPERSEDED-OK resource_o.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6443][C7600]。
SUPERSEDED-OK HANDOFF_P06_CURRENT_O.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6513][C7600]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_CURRENT_O.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6514][C7600]。
SUPERSEDED-OK entry_current_o.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6515][C7600]。
SUPERSEDED-OK accept_current_o.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6516][C7600]。
SUPERSEDED-OK HANDOFF_INSTALL_CONTACT_08.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6533][C7600]。
SUPERSEDED-OK CLAIMS_HANDOFF_INSTALL_CONTACT_08.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6534][C7600]。
SUPERSEDED-OK HANDOFF_QUOTA_O.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6576][C7600]。
SUPERSEDED-OK CLAIMS_HANDOFF_QUOTA_O.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6577][C7600]。

```claims
C7600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29N.md | c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C5800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C3895 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C6366 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\capacity_29o.sh | fca4b4cbc9bbb9cfe54214fb7a9622b45c7c819ae0666e5a83c18c38220782a8
C6443 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\resource_o.py | 14e0de458f360777209b7bf3ce658a53340f03d34896bc9d131cbbce6c340b40
C8606 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\fd_effective.py | e5567608c119ead13c3cf6eee6cd12f108ab92d9271264b3f92e2493299845d7
C8700 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_PREP_LIVE_LINKS_29O.md | 71dab0e3cdd06edab71606e4262862c4d4160c4b21691e436d59461e08fde57d
C8701 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_PREP_LIVE_LINKS_29O.txt | 3f67eee2372fb98f68883a1a0f93dbfbdde4d4eb7a7a9d0591bcbea83defd637
C8702 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step0_live_links_o.py | 50ddcfcae609b30fd36a5f3d14a64847c27ef90f0b12e56dd1b837d56516c0ff
C8703 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\records\step0_live_links_o.txt | cb603c53a5648b136f48eabbcd3c0aa3692d0be418ef43ebe850f38ed599e100
C6513 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\HANDOFF_P06_CURRENT_O.md | 1dcb2c4179fa45a53b1272d05285b70f7b6f935891866165edf74023d1e86897
C6514 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\CLAIMS_HANDOFF_P06_CURRENT_O.txt | 75d3eddd7d0faced731c1554070e871651f74c90123bd023e45a043a655585f3
C6515 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\entry_current_o.py | f8c8973f9afe8faec12ff7d533d5be9a10896caf95890e1a42763a81dd75f9e3
C6516 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\records\accept_current_o.txt | ced43b9c950a7f334c70b45a1c34d8feabdca4b9d8aa9d291c13a6adf388a4df
C6533 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\HANDOFF_INSTALL_CONTACT_08.md | 5ae507c954d9df5a593f7c656bfc7df71bfc06714ed604a747898857d74f423f
C6534 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\CLAIMS_HANDOFF_INSTALL_CONTACT_08.txt | 287615d554000dca8331e73ab8a0b8e82d49ad2724b54b0ad3b8d8e6e2dcba16
C6576 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\HANDOFF_QUOTA_O.md | 4ab1c7ed5b9ef71bf105f1671d161e000d73976750daf3d46a449b436967730e
C6577 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\CLAIMS_HANDOFF_QUOTA_O.txt | ed240286f16c164022e9dc513fc933cf3b62e090f5d38d03e33cf2dce6cc73bc
C8704 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\premises_ready2.py | c45c5bbdb52c6252053b185d68f0d27b558f0910d164227b30f89ebc71968f88
C8705 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\premises_ready2.txt | d24f9fd4f52d8641f79bb72e67d665cafc33062a6e63a120400dc04614c83938
C8706 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\P12_HOME_EFFECTIVE_29O.sh | 064507542809db0db5c9b89d55912ac5a472ba89db2737b21d1b3e6adf6e5ec8
C8707 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\accept_home2.py | b3fe8fb1c0a17119ebba04121efd037b88d167c1f6d0717cb5cc9d06abd6d1ab
C8708 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\PLAN_HOME2.md | 95663752bdf1f69d70f06f67f52fe57200c08a6527229e77e614d89b3fb0b64a
C8709 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\CLAIMS_PLAN_HOME2.txt | 4e1c1838740c9dec1fc7196f83394eb013771898fd081f7040c4684d66f10ddc
C8710 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\accept_home2.txt | 3679d352abe3a702403df3f43ded10e3154b2d11fdbfd08ef8618994ed40f7a1
C8711 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\scan_home2.py | 26e3a0fff9eacf99074a1f8591ca44e7008169a47f81e3c8f65a06b5332291c6
C8712 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\scan_home2.txt | 2da68903934a7374c6dc0006f6062a7c0388fb284c7e3881b1fc63f7e7f99eec
C8720 | line | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_PREP_LIVE_LINKS_29O.md | 4 | contains "新建 ready2"
C8721 | line | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_PREP_LIVE_LINKS_29O.md | 6 | contains "先交最短可审"
C8722 | line | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_PREP_LIVE_LINKS_29O.md | 6 | contains "不能核则留缺"
C8725 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\premises_ready2.txt | 32 | contains "C6514 last observed RESULT: PASS"
C8726 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\premises_ready2.txt | 36 | contains "C6534 last observed RESULT: PASS"
C8727 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\premises_ready2.txt | 40 | contains "C6577 last observed RESULT: PASS"
C8728 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\P12_HOME_EFFECTIVE_29O.sh | 28 | contains "fd=io.open(HOME,io.O_RDONLY"
C8729 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\P12_HOME_EFFECTIVE_29O.sh | 42 | contains "inactive_report"
C8730 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\P12_HOME_EFFECTIVE_29O.sh | 63 | contains "policy=None"
C8731 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\P12_HOME_EFFECTIVE_29O.sh | 75 | contains "c.c_long(443)"
C8732 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\P12_HOME_EFFECTIVE_29O.sh | 81 | contains "0x800005"
C8733 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\P12_HOME_EFFECTIVE_29O.sh | 82 | contains "0x800007"
C8734 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\accept_home2.txt | 26 | contains "A.guards observed"
C8735 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\accept_home2.txt | 27 | contains "A.request observed"
C8736 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\accept_home2.txt | 29 | contains "B.off observed"
C8737 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\accept_home2.txt | 35 | contains "B.project observed"
C8738 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\accept_home2.txt | 44 | contains "C.denied observed"
C8739 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\accept_home2.txt | 48 | contains "total observed 24 expected 24"
C8740 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\accept_home2.txt | 51 | contains "post C8706 observed"
C8741 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\accept_home2.txt | 59 | contains "RESULT: PASS"
C8742 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\scan_home2.txt | 24 | contains "call count 16 lexical flags"
```
