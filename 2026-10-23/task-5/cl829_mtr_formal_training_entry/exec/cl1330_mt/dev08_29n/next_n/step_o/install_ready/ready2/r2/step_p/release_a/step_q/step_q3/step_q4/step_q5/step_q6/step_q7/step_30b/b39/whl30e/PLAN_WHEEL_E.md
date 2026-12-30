# P06 库角色官方成品独立参照计划 [C1010][C1011]
Tier 1 - 错误的发行依据会误验环境，静态取件并保留原件 [C1010]。
Action: none

## 0　范围和依据 [C1010][C1011]
使用第 07 版两技能，版本依据为 T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv [C7013]。原派及相邻回执的填后摘要、末行、既有授权和前令已核。前令要求独立核版本，环境交接明确须将库与解释器分开并独立取发行依据。本次只做库。原同进程审核和科学约束未改，未见理由与现有证据相反 [C7012][C7014][C7015][C8310][C8311][C8300][C8301][C8308][C8309][C1012][C1013][C1014][C1015][C1016]。
限本机从 pypi.org 和所列 files.pythonhosted.org 通过 HTTPS 接收指定元数据与单个原始轮包。对外只发固定公开项目、版本与官方公布的文件请求。无上传、远端命令、加载下载件、安装、执行下载件、研究材料或卡使用。输出本目录 official.whl 和 REFERENCE_E.json，以及 records 下的原发布页和成员表。只为库角色备审，先固定，再另验本号交集 [C1010][C1015][C1018][C4811]。

## 1　验收计划 [C1018][C05][C1017]
- wheel_e.py d200745823043e6e800e8452d3b060a462195d5089cbf99ec99c649d5297f2f2 [C1018]。版本限定 h5py 3.16.0，对应 cp310、x86_64、manylinux_2_28 单个候选。指定标签应合，单换架构应拒 [C1010]。
- wheel_e.py d200745823043e6e800e8452d3b060a462195d5089cbf99ec99c649d5297f2f2 [C1018]。只认索引列出且属原官方文件域的 HTTPS 链接，单换域名须在联网前拒绝。按发布的文件名、长度与 SHA 核轮包，原件应合，模拟仅改一字节须拒 [C1010]。
- wheel_e.py d200745823043e6e800e8452d3b060a462195d5089cbf99ec99c649d5297f2f2 [C1018]。只用归档成员核项目、版本、轮包标签，按 RECORD 核入口、METADATA、WHEEL 及包内所有扩展的大小和摘要，正常一致，单改一项成员长度须拒。成员集合由轮包列出，全部扩展不自动列为必需 [C1010][C4811][C8300]。

## 2　前提与扫描 [C1018]
原记录、程序、计划和回执为前提。输出原样留 records/wheel_e.txt，前后核脚本及计划。Codex 本批原命令、文件底单和破坏性命令扫描随交接附。记录服务器软件观察的两份行政件留待参照固化后，不能填充预期 [C1010][C1015][C1018]。

SUPERSEDED-OK gate_all.py 第七版既定本机文证门 [C05]。
SUPERSEDED-OK DIRECT_30E.md 本单仅第一项的版本岗 [C1010]。
SUPERSEDED-OK CLAIMS_DIRECT_30E.txt 本单相邻回执 [C1011]。
SUPERSEDED-OK ticket_e.py 第七版原文证工具入口 [C1017]。
SUPERSEDED-OK build_contact7.py 先前同岗指定原接口，只读源码 [C4811]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本单沿用第四版核对纪律 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 本单第七版发行依据 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 既有分工 [C7014]。
SUPERSEDED-OK owner_primary29h.json 原行政界限 [C7015]。
SUPERSEDED-OK HANDOFF_ID7.md 同版构建接点和已查位置 [C8300]。
SUPERSEDED-OK CLAIMS_HANDOFF_ID7.txt 原环境岗交接回执 [C8301]。
SUPERSEDED-OK HANDOFF_PREOPEN_30B.md 本岗开发入口现行依据 [C8308]。
SUPERSEDED-OK CLAIMS_HANDOFF_PREOPEN_30B.txt 开发入口相邻回执 [C8309]。
SUPERSEDED-OK P06_CLOSURE_29Q7.md 前令版本岗范围 [C8310]。
SUPERSEDED-OK CLAIMS_P06_CLOSURE_29Q7.txt 前令相邻回执 [C8311]。

```claims
C05 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C1010 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DIRECT_30E.md | a415a6b12185db8654400037a41f81ffb4ffa8f4156789db13d2a52539c837e7
C1011 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DIRECT_30E.txt | 40ed21ff83331029930239dc0fcc46350023296ca5c917cc0f22347200a2850d
C1012 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\intake_30e.py | 4eca8f7d315335b497b4d26751ada581c88b3fe532aa305da92ae81edd883257
C1013 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\records\intake_30e.txt | 9c3148d10c084da81af8935798c586ea74aa12acfbf6850de64bd6ff443e6996
C1014 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\basis_e.py | 79cffd37b29607db4d5dfd9ec02d1da819e121fb18c23ce06e93ff20c22b82fd
C1015 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\records\scope_e.txt | 90ed5ea6fc1d64561b6467c411d72d4b2d37ae904947183923e0b9662a53b89f
C1016 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\records\basis_e.txt | f3073a2d9f7b081aa67b0c959f5f296736ae48569030bfb8839b54fc3d894e68
C1017 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\ticket_e.py | a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b
C1018 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\wheel_e.py | d200745823043e6e800e8452d3b060a462195d5089cbf99ec99c649d5297f2f2
C4811 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\build_contact7.py | 185f6f4e2927cd287fbc87d30f406e602e3dc3250aa5ce9bf6632d84a30610b3
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C8300 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\HANDOFF_ID7.md | ddb43e1388aec08082a1bf4af3e59b2a6ea5b9ed4e22d030ec8475219cb42c65
C8301 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\CLAIMS_HANDOFF_ID7.txt | 989a87b4623fccab58cda961b991425864336170a7cb5295c9f44f7b084f2d8d
C8308 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\HANDOFF_PREOPEN_30B.md | feffcd9646887406f4253fd4bcbc767a1e5917967ea617e27780b14c5ddcfd3f
C8309 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\CLAIMS_HANDOFF_PREOPEN_30B.txt | 3fb918ac6e22153d6cc63110f5ffc9836256e6c1d8fb3a7c4a82e1a80161e092
C8310 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CLOSURE_29Q7.md | 889e2c960834cd95bb0f383e08ab9b23cc0d1e27f14bc1367b07a571e8fa8abf
C8311 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CLOSURE_29Q7.txt | 3051fcae3fe53e1f4c8bb995310487a88debe97505f87c093aef0f2be7b3df9d
```
