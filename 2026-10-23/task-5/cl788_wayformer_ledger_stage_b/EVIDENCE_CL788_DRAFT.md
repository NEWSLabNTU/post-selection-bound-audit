# EVIDENCE_CL788_DRAFT · 真实执行证据与已取得的替身证据

Tier 2 - 将替身证据错当实机证据会误放行，按脚本、回执与实机读数逐项复核。
Action: none

已取得的证据为只读回执、构建身份记录和本机替身测试。生产运行实证由 WALK 所列阶段产生 [C01][C02][C03][C04][C05][C06]。

| # | 性质 | 代码及当前可核 | 后续证据、采集时点、失败处置 |
| --- | --- | --- | --- |
| 1 | 真正构造器、YAML、依赖及末轮 | `PRODUCTION_BINDINGS_CL788.json`、`model.py`、SSH #166 与 #168、两颗终态的 #165。P1 检查嵌套配置与 release 约束。 [C03][C05][C08] | 在实际导入和 deserialization 之前重算源码、解释器环境及检查点，真实 epoch 150 与终态读回。启动时记录实际 loader 与进程。三颗任何一颗不符不拉取真实输出。 |
| 2 | 历史输入与源头 | `project_r2.py`，P2 主键、锚点、白名单拒绝与 94 个动作。P6 缓存 tar 和接收。 [C03][C05][C06] | 241 预登记、H5 字节身份、显式读取字段、投影依赖身份、逐窗位级对账、缓存头与分片；在 H5 关闭及任务退出前封存。142 核迁移 tar 与分片。 |
| 3 | 标签前验收与测速 | `prechecks_r2.py`，P3 的 124 个替换、四层 100 个测速键、T5 和置换。名单选择依据 CL135 的登记实现记录。 [C03][C06][C09] | `WINDOW_COUNTS.json`、`SPEED_WINDOWS.json`、`INPUT_PREFLIGHT.json` 是账本前的必要证据；控制点记录所有置换、差值及 Top-1。真实正 L 截点、折表及其他完整 B10 控制尚待实机或下游专门交付。 |
| 4 | 调查与外部裁定 | `packing_gate.py`，P5 的外部排除记录、错误证书摘要与未查明原因时拒绝纳入。 [C03][C06][C07] | 存正式和证书 SHA、差异文件 SHA、审查调查文档、负责人决定与最终读回。超过 0.1 mm 调查在任何真实访问之前完成。若有完整性错误，停在比较回执。 |
| 5 | 装批、规模与续跑 | `production_ledger_r3.py`。P4 测正式批 128／28／3、159 次单动作，以及只重算 3 动作的续跑及摘要拒收。 [C03][C06][C07] | 真实卡与设备进程快照，单批实际显存、前向每动作耗时、缓存传输、存储与落盘体积。每窗耗时和产物在该尝试内记录。 |
| 6 | 真实固定预演 | 子集 JSON、WALK 和 `run_stage_b_r3.py`。每组取两个已对账 ego 键。 [C01][C03][C04][C05] | 后续运行前记录授权、四窗名单摘要和实际主机。在同一演练标识下收集缓存、验收、正式、证书、比较的原始退出和 SHA。 |
| 7 | WALK 与证据链 | 本草稿与验收计划、原始输出及版本化 SHA。 [C01][C03][C04][C06] | 运行前关闭发布项、切卡状态与源绑定，运行后写实际 PID、时间区间、输出字节和缺失分支。 |

本机没有 h5py 和 OmegaConf。H5 白名单检查使用内存替身，生产构造路径以文本、真实代码摘要和嵌套配置对照，GPU 前向、实机依赖加载和完整真实输入未测。第三颗的末轮、真实阶段的一次性凭据，以及完整科学访问前的 F3 与其他已登记门都要另行关闭 [C01][C03][C04][C05][C06][C08]。

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/DISPATCH_CL788_WAYFORMER_LEDGER_STAGE_B_PREP.md | 9be74db0ff95073c317359aaeae1212648de118127b1c1e1e9b60d62af47f540
C02 | sha | cl788_wayformer_ledger_stage_b/SUPPLEMENT_01_CL788_PROBE_SELF_FIX.md | ca8d954445e160422212fd6b37a9b501d1fc1c0dc214dbdb674cfb94ccfb24a3
C03 | sha | cl788_wayformer_ledger_stage_b/SHA256SUMS_CL788_CODE_r3.txt | c8b33b11344d9f261b06e706af2ffa50ea2abec5594f0fe7d3674cebcecc167e
C04 | sha | cl788_wayformer_ledger_stage_b/ACCEPTANCE_PLAN_CL788_r3.md | 079aee86108966f8743950ccb685f98933c1cb66610edd3c97656e227118e9d9
C05 | sha | cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json | d23bf8779ba17abb78f5b03f2d280d9eeec6dbdd9c1568ad01e7324566fd09ac
C06 | sha | cl788_wayformer_ledger_stage_b/TEST_STAGE_B_RAW_r3.txt | 5e3dd26fb816e9f5b51165c8babc5ee141052a779b942b16f0d33a8e996ee1df
C07 | sha | cl779_wayformer_amendment_03_packing/AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C08 | sha | cl471_wayformer_training/remote/ssh142_log/0168_10.2.15.142/stdout.txt | bfe0922a35921ffeb0393a8997f2d27666f527184439b6aa7cc3cfaa311aa9f4
C09 | sha | cl135_seed2_formal_labelfree/REPORT_CL135.md | 0f5ac15aa2dfee736d65f3f20d948a76fdbc5445ab0cfb9ba13969dd08a5d974
```
