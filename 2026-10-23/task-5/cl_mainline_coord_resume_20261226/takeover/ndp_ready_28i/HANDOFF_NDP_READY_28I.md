# NDPNet W16–20 分颗材料缺项核对器 [C01][C10][C15]

Tier 1 - 误把材料齐备当许可会越权，返回值只供定位缺口 [C01][C03]。
Action: none
2026-12-28 22:24 台北。本机独立候选。输入均为内存假件，只写本目录。没有实物核验、派算或读权变更，W15 与 A20 保持原停点 [C01][C04][C19]。

## 第 0 步 [C01][C02][C07][C08]

派发、相邻回执和九项绑定均核符，回执记载本单填时后摘要且末行通过。第 07 版规范及纪律 v4 沿用。合同第 101–104 行和总表本岗行与本单理由相容。总表所列前序约束实际工作，本单仅用假件检验依赖 [C01][C02][C03][C04][C05][C06][C07][C08]。

## 一　接口与取舍 [C09][C10][C11]

- 入口为 [ready.py](ready.py) 的 `assess(shared, seeds)`。参数按 [examples.py](examples.py) 的 `fixture()` 中 global 和 rows 两个字典传入。原索引由调用方提供，示例全为虚构。一次返回三颗分步状态和缺证字段、模型证明、库存及合并缺口。每次重新评估，调用方保留原签范围和终态，不能用后到件重造历史 [C01][C10][C11]。
- W16 分开列原判、十窗、逐颗零幅和两方法的路径、V、配置、适用凭据。W17 与 W19 分别核生产许可、资源及完成凭据。曲线生产等同颗小幅生产完成，不等 T1 打开或 W18 完成。已完成生产不按今天的余量回判 [C03][C04][C10][C11]。
- W18 先列三颗证明与十二件清单缺口，包括可用性失败颗。身份按模型、颗、方法、幅度及原索引核，分别核登记、封存与摘要绑定。再分颗核 T1 成功、可用性、T3 许可与登记。W18 不查曲线。事前登记准备和事后实记分开，缺省不当作同意 [C03][C04][C10][C11]。
- W20 核本颗成功且获准的 T3、事前独立具名非空范围、逐档完成和封存、单独 T4 许可及登记。部分曲线只核原来具名且有对应生产完成凭据的档。中断停，省略不补读，已完成不重开，无例外入口。跨颗解释和展示均值分开逐臂列缺，要求三颗通过并有允许保存的键和已定义标量，不求子集均值 [C03][C04][C10][C11]。
- 查看 `seeds[颗][步骤].gaps` 及 `state`。covered 仅表示所报字段未见短缺，completed 为所报完成链齐，unverified_completion 表示声称完成但缺证，skip 和 stop 分别为跳过与停止。程序不验真、不保存状态、不生成凭据，也不计算结果 [C01][C10]。

## 二　工程验收 [C09][C12][C13][C14][C15]

先定 [计划](PLAN.md)，再固定两程序及计划摘要。逐项手写假件和正反预期，首轮 179 项观察符合预期，退出码 0，执行前后摘要一致。计数包括原因定位和隔离检查。仅证已列输入。见 [首份输出](records/examples.txt) 与 [运行记录](records/run.txt) [C09][C10][C11][C12][C13][C14][C15]。

## 三　前提与扫描边界 [C05][C16][C17][C18][C19]

[前提清单](records/register.txt) 分列依据、工具与背景。[本轮扫描](records/scan.txt) 取本机保留的五条工程命令原文和四份脚本，首尾以人工清单补录。没有访问被锁会话文件，不声称全会话自动覆盖。写稿前引用未保留的临时模板报错，在进入 shell 前查明并直接定义本轮写稿函数。本次无业务重试。总表定位时相邻文字随定长片段显示，仅用本岗行 [C01][C05][C16][C17][C18][C19]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_NDP_AUX_READY_28I.md | 7c1410e17300cfabde4c678164fff8f34a7d092daf4fc5cc93b8f4e716926c01
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_NDP_AUX_READY_28I.txt | fab75e66452b2accb85c7ccfc0ac0d1a1bb559961afb8d73d0ab7e3751621d2b
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C04 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_BOARD_20261228_r11.html | 42bced69bb4984845086581b01b7bc67cd8f6580cb637bb75166f995299aae42
C05 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C06 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C07 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ndp_ready_28i\premises.ps1 | 8b2a4e03a716eabbe02e825dd004fbeafcee39a580c0f8488b1b13acaf750d6d
C08 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ndp_ready_28i\records\premises.txt | 715f62a7191c34f052a6fa5012edbbe8d288aef01e4a841b4700c804ffda3b3b
C09 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ndp_ready_28i\PLAN.md | 8ff8d9584f923b4f333215226e45eed796b16a019b2e016285c85438bc5cd88a
C10 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ndp_ready_28i\ready.py | 8c6b591ef95ccbb239e68608876cd70e4fe3abc4361ae85b5ae61b07c5f0990a
C11 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ndp_ready_28i\examples.py | b79c4e631b4fc1bd508c4d495b4f6c4ad8978ff502d8c2349fe1eaad42906fc1
C12 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ndp_ready_28i\records\pins.txt | d78496524d416211abf346a6b4532f2879bf5f832680d3323357cf6de4296804
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ndp_ready_28i\run.ps1 | 0098299b0a6f9c1e0176801f0c4eb464e25b63c61f6c4c84ff66f136ff399328
C14 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ndp_ready_28i\records\run.txt | 3da5d4d44c472401f994b5010ae3a2d951c63c72baf9ac794a4bb7a2de1925aa
C15 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ndp_ready_28i\records\examples.txt | 7a8f473e5d35a9158531259f6e4acb32bd15bc9e425b379930eb4d4ad05cff8d
C16 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ndp_ready_28i\scan.py | d3a695dfec60934fca2e758e5412cf0c84309eb2d898cc298a671f8534e17b91
C17 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ndp_ready_28i\records\commands.jsonl | 184fce71be2e8c9af768352adc77f2bcb83a8c183c9baa651b68697d2e14b661
C18 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ndp_ready_28i\records\scan.txt | eb282515ccabaef303f08c442a805ef4eba20a1fb7ff969dbd3569d8da1c349e
C19 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ndp_ready_28i\records\register.txt | d43046ce08a83078600eb13d5f0571398be283f6eb4d4af40e333896b60c75fc
```
