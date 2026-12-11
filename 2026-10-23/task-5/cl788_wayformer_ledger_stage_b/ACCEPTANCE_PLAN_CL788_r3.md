# CL788 B 阶段准备验收计划 r3

Tier 1 - 错验会使后续真实演练据错进入放行，恢复由审查方在放行前重新核对。
Action: none

r3 将续跑分片的硬链接改为排他创建、逐字节复制和落盘，兼容本机 Windows 权限。分片验收与训练相关判据保持原绑定。

r2 修正准备脚本对补齐窗元数据名称的映射。原版、首份失败输出和全部比较项保留。

根据 CL788 原派发及补充 01，正式准备验收运行 `code/test_stage_b_r3.py`，其 SHA-256 见 C04，配套代码身份见 C03。运行环境为本机 CPU、生成数据、自造模型和空白输出目录。真实演练与全量执行的检查路径见 WALK，属于之后单独放行的运行 [C01][C02][C03][C04]。

| 派发性质 | 检查及管辖值 | 通过例 | 单处变更失败例 |
| --- | --- | --- | --- |
| 1 生产者身份 [C01][C02][C04] | P1 与补充探针测试。三颗配置由守护记录的完整文件摘要约束，配置值来自 `fields.value`。末轮固定 150，运行时核源码、YAML、解释器依赖与检查点字节。 | 嵌套合成配置出同一 seed 与 source 字段。 | 把绑定 seed 改成另一颗。 |
| 2 241 历史缓存与交接 [C01][C04] | P2、P6。先查绑定的历史白名单、场景与锚点，逐位核原生行，转移包为历史缓存键及 NPZ。 | 31 个非目标槽与两名候选产生 94 动作，归档含两个分窗和索引。 | 请求一个未来字段。另有转移测试只改缓存摘要。 |
| 3 前向前验收 [C01][C04][C05] | P3。动作总数照登记，按覆盖组与逐日计数，固定确定性速度名单，再做替身重复及固定置换。 | 合成大窗 124 个替换，小窗 0。104 个正 L 窗得到四层共 100 个测速键。 | 只改缓存输入登记中的 H5 摘要。 |
| 4 装批判定路径 [C01][C04][C06] | P5。两账本同 packing 收据。超过 0.1 mm 需调查，超过 1 mm 的纳入须有查明原因的外部记录。 | 摘要绑定的调查与负责人排除裁定得到 settled 和 exclude。 | 只换证书账本摘要即拒绝。 |
| 5 正式、证书及续跑 [C01][C04][C06] | P4。正式逐窗批 128，证书为 1。续跑逐窗复核输入、批次和分片。 | 两窗 156 与 3 行，正式批 128／28／3。证书动作数 159。复用首窗时只重算末窗。 | 只换首窗完成记录摘要即拒绝复用。 |
| 6 真实顺序演练的准备 [C01][C03][C04] | P1–P6 合并覆盖执行依赖。固定子集名单生成阶段比对了 CL447 覆盖表摘要，真实权限在 WALK。 | 历史缓存、输入验收和模型控制、正式、证书、比较顺序可在合成数据上检查。 | 单改绑定主机 241 为 142，缓存放行拒绝。 |
| 7 WALK 与 EVIDENCE [C01][C03][C04] | 文档核对每一步父子、写入顺序、在何时采集何种证据及重跑规则。计划与报告过提交核对。 | 真实运行各步有命令和回执占位，合成证据有现成摘要。 | 一个尚缺的真实回执无权充当已经取得的证据。 |

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/DISPATCH_CL788_WAYFORMER_LEDGER_STAGE_B_PREP.md | 9be74db0ff95073c317359aaeae1212648de118127b1c1e1e9b60d62af47f540
C02 | sha | cl788_wayformer_ledger_stage_b/SUPPLEMENT_01_CL788_PROBE_SELF_FIX.md | ca8d954445e160422212fd6b37a9b501d1fc1c0dc214dbdb674cfb94ccfb24a3
C03 | sha | cl788_wayformer_ledger_stage_b/SHA256SUMS_CL788_CODE_r3.txt | c8b33b11344d9f261b06e706af2ffa50ea2abec5594f0fe7d3674cebcecc167e
C04 | sha | cl788_wayformer_ledger_stage_b/code/test_stage_b_r3.py | 2d02da3c15ebc5ef09d2e390050795ee81ff26463f4e273b3d2acc46724eb732
C05 | line | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 327 | contains "逐种子使用固定末 epoch"
C06 | sha | cl779_wayformer_amendment_03_packing/AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
```
