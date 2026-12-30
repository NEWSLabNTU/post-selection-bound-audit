# P12　四格演练入口的首次增量核验 [C2900][C2901]

Tier 1 - 旧评分读取器会接触误差或混存成员。本次只允许程序内生成的投影、无外来目标，验证到菜单和模拟目标交界处 [C185][C2900][C2913][C2921]。
Action: none

## 1　第零步与旧范围 [C2900][C2901][C2907]

本单及旧交接回执链、原合成及学生交接、第五版及签定补充已核，未发现与续单分工相反的证据。旧同轴回读与学生验收各自保留。不跑旧入口、真实示范、原账或旧判读 [C260][C520][C2900][C2907][C2909][C2911][C2919][C2921]。

## 2　先定样本和预期 [C185][C2924][C2925]

脚本 cl1329_keyan11/primary_29a/verify29.py，每行 C2925 对应完整 SHA-256，入口 p12_bridge.py 见 C2924。以旧乙与 cells_g.py 规定的动作顺序造结构，额外首选轨迹和校准坐标完全人工给出。只选格、颗、几何和世界，不传目标。四格各三颗，两种几何，四种世界，每次两个有替换窗和一个无替换窗。前三十帧，单位由米换为毫米。正例按原版 L、d 与 u 的定义手算，不从被查程序派生期望 [C16][C185][C1611][C1624][C2900][C2913][C2919][C2924][C2925]。

两个有替换窗分别携带修正和位移信号。空白、仅修正、仅位移、两者都有时，两窗的 L(u) 依次为 (0,0)、(250,0)、(0,125)、(250,125)。修正窗方向与所有替换反向或正交，移动窗与指定正向替换重合。按含不动的原菜单，前窗 H_C 恒为 0，后窗仅在位移开启时为 125。此处仅核目标构造、符号、几何与原序，不判哪一臂学得到。一般二维取前后半段换向，不压成同轴。模拟不主张真实首读重现 [C185][C2900][C2919][C2924][C2925]。

|派发性质和脚本 [C2925]|应通过与来源 [C2925]|单字段改动及必拒原因 [C2925]|
|---|---|---|
|混存入口 verify29.py [C2925]|内建投影，调用期间开件零 [C2900][C2924]|ledger 改混存路径占位，ledger [C2925]|
|示范入口 verify29.py [C2925]|内建构造，无外来示范 [C2900][C2924]|demo 改示范路径占位，demo [C2925]|
|目标入口 verify29.py [C2925]|四世界各由程序生成 [C185][C2900][C2924]|target 改标签路径占位，target [C2925]|
|纯投影 verify29.py [C2925]|只取无目标结构与人工坐标 [C2900][C2913]|首窗新增 action_ade，columns [C2925]|
|AutoBot verify29.py [C2925]|按原偏移、物理行提取替换，保留异序 [C1624][C2913]|首个终偏移减一，offsets [C2925]|
|NDPNet verify29.py [C2925]|T1 的原生、删除、替换、O 分开，序号递增 [C1611][C2913]|第二窗 index 改为首窗序号，index [C2925]|
|Wayformer verify29.py [C2925]|取有效槽和外池顺序，首选与删除之后才到替换 [C1624][C2919]|首窗 b7 外池数加一，pool [C2925]|
|DenseTNT verify29.py [C2925]|统一 B 的人工 T1 投影，独立格标记 [C185][C2919]|账版改 A，edition [C2925]|
|同轴接入 verify29.py [C2925]|原 adapt 接收新投影，逐窗保留符号与菜单 [C16][C185]|一帧校准横向分量移出同轴，axial [C2925]|
|一般二维 verify29.py [C2925]|前后半段方向交换，按帧核 d 和 u 及上界 [C185][C2919]|首窗单独截短轨迹末帧，top-shape [C2925]|

## 3　前提与开件证据 [C2902][C2920][C2924][C2925]

先过计划文证，再单次执行。用 Python 审计钩子记录模块装载和调用期，调用期禁止开文件、遍历、外连与子进程。列明钩子生效前的解释器和库、普通源码核验与输出边界。原始输出 records/verify29.txt，事后独核本会话底单。绝不真实打开反例路径。脚本及模块摘要前后不变 [C2900][C2902][C2920][C2924][C2925]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 第五版主文与补充 01、补充 02 第九版、补充 03 第十六版及签字附页并用，相冲依附页 [C2900][C2903]。

```claims
C16 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\book16.py | 6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83
C1611 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C1624 | sha | T5\cl1329_keyan11\four_tables_28g\cells_g.py | e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8
C185 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C260 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\HANDOFF_R16_READBACK_28B.md | 86b3d938cb804694a9056680b9b2d4c5aa17379eceec990539fdf56c2db6f402
C2900 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29A_r2.md | d5788d007b0b955e3d9a17f0a227756a953775b36fa56bc6d57e5adcd61e3046
C2901 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PRIMARY_29A_r2.txt | 1e8196367396bbd05c68aea7dbcb173582408106352bd265b34d5e9faf046a5c
C2902 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2903 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.md | a679403f5a95b31c87cacac6df2f817b55d58bb0f93e7ecf4e0e1a072406e17b
C2907 | sha | T5\cl1329_keyan11\primary_29a\records\zero_main.txt | de3baf350fce7b6ef128eb10a78ade35e1418a441df508eaaeb5ef0cfa1cc573
C2909 | sha | T5\cl1329_keyan11\primary_29a\records\sources29.txt | d7b54545f7569bc2982238d9f56c1f90286c661123f88ec60db5561341ce6315
C2911 | sha | T5\cl1329_keyan11\primary_29a\records\entry29.txt | 6a526663a3c72d413a58713eefd967dc6fb2bc6c9f0712c7c56040fbb4e902aa
C2913 | sha | T5\cl1329_keyan11\primary_29a\records\ports29.txt | 58c7352ea36368f7c76fbe44eb180f31e730a32e0f839a0ac7a0c51537b4d2a5
C2919 | sha | T5\cl1329_keyan11\primary_29a\records\contract29.txt | 3e45a7209e3f1bf6c7f46ec6f00f092274d9827e18ebac04145bc142267955ac
C2920 | sha | T5\cl1329_keyan11\primary_29a\gate_k.py | 43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569
C2921 | sha | T5\cl1329_keyan11\primary_29a\P12_INPUTS_29A.md | 10e9c5bf9da9fc44602617bacb4438ef0e27c9276fb61aaf9a3cf5699a2e968e
C2924 | sha | T5\cl1329_keyan11\primary_29a\p12_bridge.py | d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d
C2925 | sha | T5\cl1329_keyan11\primary_29a\verify29.py | d61deb92628e72b0b179e8173b4812b0f0810e9f5169da7ae8b85288de698ac3
C520 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\HANDOFF_STUDENT_28C.md | f5bfe271efb69412b6cd7d34485f1ea5668e77272fead6187f86b8aa55309975
```
