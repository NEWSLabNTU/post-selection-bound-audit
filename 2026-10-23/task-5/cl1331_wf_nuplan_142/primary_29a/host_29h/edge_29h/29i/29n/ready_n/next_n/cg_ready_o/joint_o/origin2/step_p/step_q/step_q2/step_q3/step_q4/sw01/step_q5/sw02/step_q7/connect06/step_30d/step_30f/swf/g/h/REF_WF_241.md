# P06 对照用 Wayformer nuPlan 评分主机工程基准 [C8901][C8902][C8909]
Tier 1 - 只交主机和版本参照，保留独立启动核对 [C8901][C8902]。
Action: none
台北 2026-12-30 13:00。**补充分析，非登记终点。** 本次指定的 Wayformer nuPlan 评分主机为 241。可向 P06 提供的工程期望值为 `peer.host = newslab-server-241`、`Python = 3.10.22`、`NumPy = 2.2.6`、`h5py = 3.16.0`。主机名按原环境程序的主机检查填写，地址 10.4.42.241 只作行政定位。版本取原环境表，不用 P06 本次采样自行生成预期 [C7015][C7949][C8901][C8902][C8903][C8905][C8906][C8909][C8883]。

## 0　第零步与用途 [C8901][C8902]
本岗受统筹在原会话追加的普通环境索证。核原两份指定文证摘要，第 28 行要求启动时与 Wayformer 评分主机比较，第 5 行允许本次独立核准基准。原主机任命正文、相邻回执填时摘要与末行通过。并行工程原单与回执已核，沿第七版双技能与第四版纪律，未见相抵证据 [C6978][C6979][C7012][C7013][C7014][C7015][C8801][C8802][C8901][C8902][C8909][C8910][C8883]。

## 1　机器、版本和时间的证据 [C7949][C8903][C8904]
- 本次角色。负责人原答指定 P09 的 241 写端与主机由 Wayformer nuPlan 142 原岗负责。统筹任命第 6–7 行明确为该模型的 241 评分主机。原程序第 25 行 SITE 固定为 newslab-server-241，第 98 行起核实际主机。以上证明本次指定机器 [C7015][C8909][C8910][C7949][C8883]。
- 版本原据。原 `fit241/sign.json` 的 `python[1]` 首段和 `packages` 内按名称唯一匹配的 numpy、h5py 第二列给出上述三版本。独立计算 `python[1]` 的 UTF-8 摘要及 166 个原次序包条目的紧凑 ASCII JSON 加单个 LF 的摘要，连同 `python[2]` 对应的解释器摘要，逐一吻合程序第 30–32 行与原观察。各完整字段值保留在独立输出的 software pins 和 reference 两行 [C8903][C7949][C8911][C8883]。
- 已有观察。台北 2026-12-29 14:44:24 至 14:44:25，Wayformer 开发 CG 环境行政观察 #12849。元记录第 2–6 行绑定目标和时点，标准输出第 2 行同时给出 host、status、python_sha256、version_sha256、packages 和 catalog_sha256，状态为 OBSERVE_ONLY。原岗交接与统筹核验第 128、130–133 行可互查 [C8904][C8905][C8906][C8907][C8883]。
- 历史界限。三账交到 241 只能证明接收。所列凭据未证历史评分实际启动、该进程当时装载的库或此后环境有无变化。本页只交本次指定主机与已绑定的软件参照。P06 仍须在自己的启动器记录实际主机与三版本并比较，独立核其部署和实际装载 [C8908][C8901][C8902][C8904][N01]。

## 2　验收计划及原始证据 [C8869][C8870]
[计划](env6.tsv) 和 [程序](env6.py) 在执行前固定摘要。核 13 件本机行政与软件依据。主机、解释器、版本、包数和包表五个字段逐一对照，只改其中任一字段的五个反例均未通过相等判断。程序前后同摘要，实退 0。没有取样评分程序、打开研究结果或另查站点 [C8869][C8870][C8883][C8884][N01]。

## 3　前提文件和命令扫描 [C8871][C8872][C8887]
本机同轮共用[底单](records/base30h.tsv)、[原调用](records/calls30h.json) 和[扫描原文](records/audit.txt)。扫描覆盖 66 条本机命令，含已保留的 P09 三次非零退出。P06 比较用的是本机原观察的现成记录，观察时间见第 1 节，本次没有新 SSH。扫描后的文书收尾仅新增底单、两页正文和文证回执、核摘要及运行原文证门，未覆盖的 JavaScript 仅整理文字和新增文件。原检查程序仅从普通源码读常量，未导入执行 [C7943][C8869][C8871][C8872][C8883][C8884][C8885][C8886][C8887]。

## 4　采用依据 [C8901][C8902]
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本岗本次所用原件，依完整路径及摘要区分 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 本岗本次所用原件，依完整路径及摘要区分 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 本岗本次所用原件，依完整路径及摘要区分 [C7014]。
SUPERSEDED-OK owner_primary29h.json 本岗本次所用原件，依完整路径及摘要区分 [C7015]。
SUPERSEDED-OK MTR_WF_ENGINEERING_30H.md 本岗本次所用原件，依完整路径及摘要区分 [C8801]。
SUPERSEDED-OK CLAIMS_MTR_WF_ENGINEERING_30H.txt 本岗本次所用原件，依完整路径及摘要区分 [C8802]。
SUPERSEDED-OK host_q2.py 第 25、30–32 行软件预期与第 98 行起环境检查 [C7949]。
SUPERSEDED-OK gate_all.py 本岗本次所用原件，依完整路径及摘要区分 [C7943]。
SUPERSEDED-OK EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md 原 118 岗证据清单仅用第 28 行的对照约定 [C8901]。
SUPERSEDED-OK P06_CURRENT_BASE_AND_P12_MEASURE_29O.md 统筹第 5 行指明工程基准范围 [C8902]。
SUPERSEDED-OK sign.json 原环境版本与包表的登记来源 [C8903]。
SUPERSEDED-OK HANDOFF_CGDEV29O_ENV01_r2.md 本岗本次所用原件，依完整路径及摘要区分 [C8904]。
SUPERSEDED-OK meta.json 原观察单时点与目标机器 [C8905]。
SUPERSEDED-OK stdout.txt 限第二行环境行政字段 [C8906]。
SUPERSEDED-OK check_env_12849.txt 本岗本次所用原件，依完整路径及摘要区分 [C8907]。
SUPERSEDED-OK HANDOFF_P09_29A.md 用第 14 行区分接收三账和评分 [C8908]。
SUPERSEDED-OK P09_P06_APPOINTMENTS_29H.md 第 6–7 行指定本次评分主机与分工 [C8909]。
SUPERSEDED-OK CLAIMS_P09_P06_APPOINTMENTS_29H.txt 本岗本次所用原件，依完整路径及摘要区分 [C8910]。
SUPERSEDED-OK basis_pc.txt 本岗本次所用原件，依完整路径及摘要区分 [C8911]。
SUPERSEDED-OK env6.py 本岗本次所用原件，依完整路径及摘要区分 [C8869]。
SUPERSEDED-OK env6.tsv 本岗本次所用原件，依完整路径及摘要区分 [C8870]。
SUPERSEDED-OK scan.py 本岗本次所用原件，依完整路径及摘要区分 [C8871]。
SUPERSEDED-OK calls30h.json 本岗本次所用原件，依完整路径及摘要区分 [C8872]。
SUPERSEDED-OK env6.txt 本次独立逐项核验输出，连同退出证据使用 [C8883]。
SUPERSEDED-OK env6_rc.txt 同次时刻与退出，补充原检查输出 [C8884]。
SUPERSEDED-OK audit.txt 本岗本次所用原件，依完整路径及摘要区分 [C8885]。
SUPERSEDED-OK audit_rc.txt 本岗本次所用原件，依完整路径及摘要区分 [C8886]。
SUPERSEDED-OK base30h.tsv 本岗本次所用原件，依完整路径及摘要区分 [C8887]。

```claims
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C8801 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MTR_WF_ENGINEERING_30H.md | 629dc98d61007186545ef06d5578c46a0cc0514cdbb4d79e8d7f6a246dbc6b70
C8802 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_MTR_WF_ENGINEERING_30H.txt | a211d46bd91d72401f7b222b473ffeac7c25bca3e05c2219d3a1e4e3c072e9fc
C7949 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\host_q2.py | 490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7
C7943 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C8901 | sha | T5\cl1332_mtr_nuplan_118\exec\EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md | 10ea32c60c2455005ba1a52440c0550e9c0d087d931376eaa0dce82253a16bc2
C8902 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CURRENT_BASE_AND_P12_MEASURE_29O.md | 6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec
C8903 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\sign.json | 9b8ff88de7a6e3137958acd912ef82b2022faa927069c7cff06a9001d43cb5a9
C8904 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\env01\HANDOFF_CGDEV29O_ENV01_r2.md | e87efb74438dcb091cf7fcbf2bc87dd2138750ce578f730b610c08dccf30896f
C8905 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12849_10.4.42.241\meta.json | 08d68d4687a7712ff5f71562597bb9dcc247a746e7eeca7e424b16b61858936c
C8906 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12849_10.4.42.241\stdout.txt | a1523650499afa083c6efbe1e6f1d5690e45a09edcd65d3929441d3a468c8d47
C8907 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_env_12849.txt | 7b0bee5861fe50e06c6e1daa572f68e4fbe9b03863c803cce2281b4585fd7461
C8908 | sha | T5\cl1331_wf_nuplan_142\primary_29a\HANDOFF_P09_29A.md | 9d28590e250b80f4eec0f9692a05fa2979a29b4aa8c1b6af6a9334655cf1839d
C8909 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 11e5dfdad26e64e2c534e6a5564b3bbfc14a4b90cdc5d91b1e5876b5dfbebc35
C8910 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P09_P06_APPOINTMENTS_29H.txt | 73ffed96d256d03e637eca93e0843f8da4b71ec3fd56de67e3f7a14508200f57
C8911 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\records\basis_pc.txt | ca52671d661d64cfecc0105b9b0e45f69ac53a024eae8e880ce06fc1b0f1ef21
C8869 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\env6.py | 581d7ac51599ff2f913a17c69a946df6f5aac482d50636cdb86feb862c674d1b
C8870 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\env6.tsv | 36da3adf54817c5a4eef57ec10e717b6d199d007e484647c59246411d4b37cc3
C8871 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\scan.py | 5f49cfae683bd42d4941135aadc598530ae34720bdaa208926bf4a4dbae6cbe2
C8872 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\records\calls30h.json | 2b46fc55301775aca07da908132fa584c6a609f1cf73849795e51686ed41a1c5
C8883 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\records\env6.txt | 0a7fdfa96d49eadcb7247c23c9e0ba2c4f7b918528e692e415588d05a775b3ac
C8884 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\records\env6_rc.txt | 26ec0d7ff0eda594ffe25cbc34035315e99beacbdc55e107aa9fa347393959a8
C8885 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\records\audit.txt | c42b04b87af6fa143f72108fe4eaa2a9127bc8e465e457a21d8690579074c5ee
C8886 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\records\audit_rc.txt | f2c0719257d44b299655b6572ef2a832101f0f54d4c582e555c7e3a0fb2ceeeb
C8887 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\records\base30h.tsv | cc9318664e229bc252680e99ea417c6fe726e6f89115112306a93f9d1123320f
C6978 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C6979 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
N01 | nocode | 本岗对验证边界、工程接法与未证现场条件的判断。
```
