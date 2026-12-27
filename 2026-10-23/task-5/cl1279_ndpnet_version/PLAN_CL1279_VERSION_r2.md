# CL1279 | NDPNet 243 · 版本鉴别的取证与条件对照 [N01]
Tier 1 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: none

科研（9） · 2026-12-15 15:56 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

SUPERSEDED-OK ssh_log.py 本次使用原通用 243 日志入口。后缀 cl447_s15 的入口属另一任务，本件不改通道 [C02][C03][C10]。

## 1　顺序 [C01][C02][C03][C04][C05][C09]
先经原记录入口对 243 作只读盘点。仅核原解释器搜索路径、Torch 发行记录、模块实件、时间、项目原运行目录记录、同项目相关进程已载入的库路径与显存，禁止输出环境变量内容。仅列清单，不写主机文件，不起前向。两个元数据条目不能算两套可执行软件 [C01][C02][C03][C04][C05][C09]。
候选为 2.8.0+cu128 与 1.8.0a0+unknown。须区分包描述、可被导入的文件和原进程实际载入证据。后来的进程只作旁证。若是同一文件、缺模块或不能在原依赖下运行，记录原因。不安装、不换库、不把同一库改名作两版 [C01][C04][C05][C06][N01]。

## 2　对照口径 [C01][C06][C07][C08][C09]
候选各按原序前三颗各前 8 窗，共 24 个 S0 单图输入。逐颗固定原检查点、动作和输入，核依赖后由原默认入口对原主账。预估 5–15 分钟，按旧任务 899 行约 5 分钟外加各次加载留量，仅为量级，排队另计。测试程序另核。本件只含前置盘点 [C01][C02][C05][C06][C09][N01]。
逐位核前 30 帧、原分数及首选数值。另以 TABLES_243_01.txt 第 1–3 行最大单坐标差逐颗评估相容性，不把原实测极值当统计容差。首选变化或超出逐颗记录须单列。两版都相容时不给版本结论。一版不相容也须结合原日志或实件溯源，输出相近不足以证实历史。无评估读取或评分，不动 118 与 243 主作业 [C01][C04][C06][C07][C08][C09][C10][N01]。

```claims
C01 | sha | T5\cl1278_cross_environment_review\OWNER_CL1278_REVIEW.txt | 5fa96751b8e1fe8e11470b76f252dc986aad0304927d351e35d06057f8fd4648
C02 | sha | T5\cl1279_ndpnet_version\inventory79.sh | 1218eaa05333a594830c24feafed9d90261ad4ac1bca833e586750a0a591c98e
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1072_zero_v_diagnosis\REPORT_CL1072_ZERO_V_P1_P3_r2.md | 4453941a3be50bea355065ea80e4ddb5a420a5d137a7e9158c1ebdeb2c27abfa
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1072_zero_v_diagnosis\REPORT_CL1072_ZERO_V_P2_r2.md | 7e27adb21355e662c2a43906596e92982eb038486ab1f68265b5fe2a0065ebde
C06 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\FACTS.tsv | 88cd925ccdd2c589bc7f17886fb1e9f2d3c141fcd29f6f3d66820cc6f5d7b579
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\outputs\TABLES_243_01.txt | 4760b0710e22c323082309edce3f982721dd90a1f6ec3e58d9900def66fc6b33
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\code\compare_repeat.py | 13adcdef775c748138f2319d6925a5848891b7bd8b749934b4ec06a87b5fd864
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\code\job243.sh | 8ca0d834843d95a7169d55e03e3dfeda98f4409d947ab748f7ccc26c97cfbc1b
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\REPORT_CL1265_START_243_r2.md | d01af6200cfccbe75306aa4f8f7a3a1fb357fd42cef2b66c1e514c871ba3df16
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
