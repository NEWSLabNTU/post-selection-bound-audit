# CL788 补充 07 验收计划

Tier 1 - 出错会影响两模型越界披露，签字前可重算。
Action: none
写于 2026-11-30 18:25（台北时间）。派发与同摘要回执。[C01][C02]

第 0 步核对了 CL286 的代码冻结绑定、闸 K 和 30 份正幅运行记录。三颗种子记录同一个缓存头。按下表验收原始缓存分片、全量回归和统计，先运行替身。[C03][C04][C05]

| 性质 | 证据和验收条件 | 应通过的用例 | 改一个字段的反例 |
| --- | --- | --- | --- |
| `/home/thsxw/cl131/formal_s20261007/cache_v2` 的历史输入 | `s07_export_autobot_241.sh` 核对目录的原始头、索引和分片，比较三颗正式账本索引各 2,915 个输入 SHA。历史来源和计数取自 CL286 规格与闸 K。[C06][C07][C08][C05] | 同一缓存头和 2,915 个逐窗分片摘要，三颗相等。[C07] | 修改一个被绑定的字节，摘要核验失败。[C12] |
| 数据范围和远端占用 | `s07_export_autobot_241.sh` 采用单进程、单线程、CPU 和空闲 I/O 优先级。原缓存的已登记成员名通过校验后，提取原数据类型的锚帧 xy、掩码及历史位置，统计留在本机。[C09][C10][C11] | 白名单齐备且锚帧位串等同完整历史对应切片。[C12] | 增加一个未登记的成员名，缓存 schema 失败。[C12] |
| 冻结随机流 | `check_rank_rates_s07.py` 对照 `cl286_forward.py` 原函数，候选数为 2 时，14 槽的 N1、N1b、N2 分别取 28、392、16 个角。N1b 每条输入的联合位移为单对象幅度的 √14 倍。[C12][C13] | 两个候选的替身复现上述角数和位移。[C12] | 修改幅度序号一项，原向量字节比较失败。[C12] |
| 同一度量 | `rank_rates_s07.py` 沿用补充 06 的边界和名次逻辑。`check_rank_rates_s07.py` 对照 14 槽完整冻结位移和独立枚举的 N2 原生、删除、替换。[C14][C12][C15] | 锚帧投影和完整位移的指标一致。等距不越界。[C12] | 将最近候选从等距向内移一档，边界事件改变。将一个递增距离改过相邻槽，检出名次违反。[C12] |
| Wayformer 全量回归 | `rank_rates_s07.py` 运行 31 槽。`check_rank_rates_s07.py` 比较旧汇总的窗口数、行数、十组全部统计字段和 CSV 字节摘要。[C14][C12][C16][C17] | 三种窗口范围中每组计数、份额、分位数和 N1 名次直方图逐字段一致。[C12] | 增加一组的名次违反计数一项，严格相等比较失败。[C12] |
| AutoBot 全量读回 | `receive_autobot_s07.py` 按包装器的原始输出验回执和归档。`check_rank_rates_s07.py` 独立重算 CSV 的分母、分子、分位数、直方图。[C18][C12][C05] | 29,150 行、2,915 窗、十组。N1 与 N1b 每组 1,647,996 个输入。N2 每组 1,688,922 个输入。[C05][C12] | 修改逐窗分母或归档字节一项，核验失败。[C18][C12] |
| 历史槽序检查 | 从补充 03 的原句追查已有记录。核实所用 checkpoint、输入窗口、最大轨迹差和 Top-1 变化数。[C19] | 对应同一项 AutoBot 干预的原始记录含四项证据。[C01] | 将模型名改成 Wayformer 的固定置换，排除该证据。[C01] |

本机替身与 31 槽回归通过后再采集 AutoBot 锚帧。输入身份或回归不符时按派发停步。[C01]

```claims
C01 | sha | cl805_wayformer_amendment_04/SUPPLEMENT_07_CL788_AUTOBOT_BOUNDARY.md | 36bc76682998d98a7bfb31e5a57c77fc110f6890e017a324ae9220ad08e5e0b5
C02 | sha | cl805_wayformer_amendment_04/CLAIMS_SUPPLEMENT_07_CL788_AUTOBOT_BOUNDARY_2.txt | 6a42d0f51ade7cd23c69f110122ea62702fd29b76fb63fe9d28db5d9db0a9eea
C03 | output | cl788_wayformer_ledger_stage_b/records/S07_STEP0_R2_RAW.txt | regex ^S07_CL286_LAUNCH_BINDINGS_PASS seeds=3 positive_runs=30 cache_headers=1$ | exactly 1
C04 | sha | cl286_noise_controls_execution/CODE_FREEZE_CL286.md | c077148909dbf8825ed1ec592ff9ea50381bc0f825c145314d6bcf2c1791a74f
C05 | sha | cl286_noise_controls_execution/stageB/fetched/s29/gates/GATE_K.json | aaa496a92b76132ad9750b313f49eebca6304b89daf882f60fd386943bdab0ff
C06 | exec | cl788_wayformer_ledger_stage_b/records/s07_export_autobot_241.sh | 6310faf3a9ea765c8fd309e16bb821a92bf1588e65a6105bca0659d16e75a298
C07 | sha | cl788_wayformer_ledger_stage_b/code/export_autobot_s07.py | 7c38ec4ffd7c2aa89618ef4afa43064909c0906ddfe8e74574228ec9c56519e2
C08 | sha | cl286_noise_controls_execution/SPEC_CL286_v0_3.md | 4f7030b3da600d0a5a2902ab0b4b50794edc15d0c817beb274ae0cd2d963c3a7
C09 | line | cl788_wayformer_ledger_stage_b/records/s07_export_autobot_241.sh | 1 | contains "nice -n 19 ionice -c 3"
C10 | line | cl788_wayformer_ledger_stage_b/code/export_autobot_s07.py | 75 | contains "def project"
C11 | line | cl788_wayformer_ledger_stage_b/code/export_autobot_s07.py | 71 | contains "def history_fields"
C12 | exec | cl788_wayformer_ledger_stage_b/records/check_rank_rates_s07.py | a8a743082d6bb3ee806d046562ee71295fe8cf7d52d341b7606fc43187178425
C13 | sha | cl286_noise_controls_execution/stageB/code/cl286_forward.py | 713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2
C14 | exec | cl788_wayformer_ledger_stage_b/code/rank_rates_s07.py | 28a4abd4fd006e82e5b1d11a96412c4e6fcb4e36837347d946a94caaad373a45
C15 | line | cl788_wayformer_ledger_stage_b/REPORT_CL788_SUPP06_RANK_RATES_20261130.md | 39 | contains "向外事件用扰动后槽内最大有效距离与原槽外最小有效距离比较"
C16 | sha | cl788_wayformer_ledger_stage_b/code/rank_rates_s06.py | 00bb2dde60f5ace0667752af5a6b72b1af272510a06ff3b5f48ed92c15787af0
C17 | sha | cl788_wayformer_ledger_stage_b/records/s06_rank_rates_01/RANK_RATES_SUMMARY.json | 5100458985aecef7a669d2ff7148185c2effc01b78170c5ed0476d56882e553c
C18 | exec | cl788_wayformer_ledger_stage_b/records/receive_autobot_s07.py | 52e98b12c7db5db20ee11978385b40ea0d7fbb0200f401a185419acf35c6e2c3
C19 | line | cl337_noise_addendum03/NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md | 91 | contains "The slot-order check observed no Top-1 changes under its own intervention"
```
