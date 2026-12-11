# composition_run_v3 本机演练记录（不上传服务器）

日期：2026-10-15 01:00–01:10（Asia/Shanghai）。

## 做法
- build_mock.py 在本机沙箱的 /root/autodl-tmp 下建模拟目录树：
  - 真实部分：G 表与 tables_sha256.txt、saved_tables_validation.json、H 动作映射（含 H 窗口的真实 tokens 与组）、H step1_summary、H 的 hcommon.py 与 h_data.py。
  - 合成部分：994 个窗口的 native.npz、complete.json、gains.npz，plan.json，封存分区，H 基线记录，以及按合成文件计算的两份清单。
- 演练用的 run_common.py 只把两个读取清单哈希换成合成文件的哈希；交付包里的 run_common.py 是真实哈希。
- 用一个假 nvidia-smi 与一个空 torch 模块，让 env_pre 能通过。
- 直接运行交付包的 code/driver.sh。

## 结果
- env_pre、snapshot_before、tests（17 项 OK）、四份 prepare、四份 dryrun、freeze 全部通过。
- 之后停在 verify_SF_main（模拟环境没有 teacher_manifest 与模型），符合预期。
- 四份预演：
  - SF 主：28,458 对，donor 窗口 261（H 外 60）；
  - SF 互换：27,972 对，245（H 外 58）；
  - WF 主：28,804 对，255（H 外 65）；
  - WF 互换：27,056 对，234（H 外 54）。
- 建树时的实数据断言全部成立：
  - pairs 的 o/i token 与 H 动作映射里的真实 tokens 一致；
  - H 内 donor 窗口的真实 tokens 与 d_token 一致；
  - recording 跨模型、跨分工一致；
  - 同一 agent 的类型与 sidecar 值一致。
- 真实清单覆盖核对：四份全部通过。两份清单的重叠路径 SF 2,891、WF 1,913，0 处不一致。
- 负面测试：
  - 只用 H 清单（v2 的假设）：任何前向之前即报"donor input not in G read manifest"；
  - 篡改一个 H 外 donor 的 native.npz：预演报"donor input changed"。
- 账目、快照、finalize、分析闸门另用合成的核验与正式输出跑通：
  - 最终账 226,954，explained=True；
  - v2 的尝试单列；
  - 没有 Q2_core_lock.md 时，分析闸门拒绝运行。

## 局限
本机没有真实 native.npz。以下实数据断言要到服务器预演才第一次全量执行：
- donor 的类型位、sidecar 位值与有效帧；
- 目标窗口的张量组装。

服务器预演在冻结和任何 GPU 工作之前。
