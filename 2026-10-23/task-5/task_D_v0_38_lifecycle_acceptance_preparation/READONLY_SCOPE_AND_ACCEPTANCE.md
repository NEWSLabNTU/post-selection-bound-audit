# D v0.38：生命周期修复验收准备（未生成 rebind）

本轮仅读取已交付的本机证据，绑定原生产计划 `29da9469d2c5a2eeb44a07ae7df4442cb6b20f6d25a7bb65455f6f736a5f2c47`。没有 SSH、新测试、生产写入或接受/重新绑定记录。C 新契约尚未交付；以下是范围与待接检查，不是可执行生产计划。

## 统一历史范围

| 批次 | 首 recording | 场景数 | 原提交 B | 既有快照 B |
|---|---|---:|---:|---:|
| 0002 | 2021.08.17.13.15.12_veh-45 | 96 | 188,387,328 | 188,379,136 |
| 0003 | 2021.05.17.16.59.41_veh-30 | 47 | 182,546,432 | 182,538,240 |
| 0004 | 2021.08.23.12.33.24_veh-42 | 59 | 112,422,912 | 112,414,720 |
| 0005 | 2021.08.24.13.20.17_veh-08 | 91 | 137,441,280 | 137,433,088 |
| 0006 | 2021.05.21.11.47.54_veh-27 | 213 | 937,721,856 | 937,713,664 |

合计 5 recordings / 506 scenes。每根均差 8,192 B。表中是既有取证时点，不声称为本轮服务器实时状态。

机器索引逐根保存 token/task/root、原 tree SHA、既有 current tree SHA、原提交时间/金额、当前辅助文件清单，以及原始证据文件的完整 SHA。依赖文件同时核对 workspace 与指定交付根副本一致；没有复制整套历史包。

- 第 6 批的 v0.33 完整 3,532 scene 证据包含该首根 213 条 expected/current SHA 相等且读取稳定的记录，可复用为既有观测证据。
- 第 2–5 批 v0.36 已读过 293 个场景以算整树 hash，但没有保留逐场景 expected/current 对照；不能据整树计算推断这 293 条已通过原预期 SHA。等待 C 契约后，以限定四首根补该对照及其小型 metadata/原 manifest，不重复全批广泛扫描。
- 原首根 metadata 文件 SHA 已有；统一的 metadata 语义重建、summary/mapping 键序与相应冻结 rows 的 reacceptance 尚未运行。第 6 批已有全批键序证据也不假装替代尚未定义的新契约全部要求。
- 历史消失 runtime 文件的逐文件提交基线从未保存，不再寻找/伪造。v0.37 证明隔离样本的 Torch atexit 生命周期机制，不证明历史每根被删对象的名称或 SHA。

## C 新版隔离验收接线清单

1. 每 recording 同步子进程，published root 与 runtime root 分离；实际转换仍走原 SDK/冻结 tiny 身份，不增加样本。
2. 核实真实子 PID/start-ticks 的原始启动记录与 wait 退出；现场 stat 缺失/可读不同 ticks 才支持该身份退出；同 ticks 活着或不可读均拒绝。另核实际调用路径与无遗留 child writer，不能把 `None` 默认为退出。
3. runtime 使用原 v1.2 现有 residual close；精确身份预检、稳定性与辅助可读引用检查按约定保留，说明扫描盲区，不声称绝对完整。其状态须真实 terminal；随后 published root 实际 commit；两笔都 terminal 才进入下一 recording。失败不重试、不扩大 quiescence 例外、不升级服务。
4. 每个 published root 在真实 commit 返回时完整逐项快照；在 dispatcher 退出后由父进程再取快照。对所有已提交 published recording 要求路径/类型/尺寸/allocated/文件 SHA 及约定稳定元数据零差异，不能只比较总字节。
5. 两笔预算/账目与真实回执相符，保留 publish、runtime 的预占、实际残留和释放值。C 本机反例不替代 D 同环境真实隔离链；失败停止须由实际入口证实。
6. 原 5 payload 精确分配/index 上限、静止检查、旧 partial 拒绝、新验收记录定位等尚未通过项仍需接合，不能因生命周期测试通过就宣称 index-only 全路径完成。

测试范围、实际版本/参数和具体负例由 C 正式契约接入；本文件不自行实现或修改 C 模块。

## 历史补充记录的边界

等待 C 明确契约后才生成。统一覆盖上述 5 根；完整保留原 commit/PASS/金额/hash，以单独追加的差异与当前内容核验记录关联原记录，不覆盖旧结论。

需要原 expected scene SHA 与当前内容精确相等、身份/数量/顺序闭合、metadata 语义及 summary/mapping 冻结键序一致，并绑定当前 content hash。non-runtime 任一未解释差异必须拒绝；runtime 仅写实已有总差与机制证据，历史具体缺失文件不得被写成“已证”。新记录不扩大旧 PASS 的科学覆盖范围，也不能靠目录存在让下游自行接受。

## 预算与停止规则保持四道硬闸

新版具体 runtime capacity 尚缺，不能沿用 v0.34 数字表冒称已验证新方案。C 给出后重新逐项计算：

- 实时：`available - inflight_unwritten - next_reservation >= 4,000,000,000,000 B`。
- 完成：`available - inflight_unwritten - remaining_future >= 4,000,000,000,000 B`。
- 阶段完成：`committed + reserved + fixed + future <= cap`。
- 阶段下一笔：`committed + reserved + fixed + next_reservation <= cap`。

publish/runtime 同时在途的峰值按两笔真实预占纳入；已写数据已在 available 中，不重复扣。runtime 最终保留残留在 committed/未来最终估计中仅计一次；关闭释放的未写预占不伪装最终占用。历史第 6 批已提交 recording 不重新 reserve/计费。四列余量表继续用实际提交/预占/最大额度/写前峰值（缺失写不可得），不引入自动新阈值。额度/两笔次序/未来估计以 C 契约实数校核，未通过则停。

目前生产仍未获本轮 close/index6/gate6/7–20 授权。下一生产操作必须等待根会话明确范围；本地准备不要求用户保持 VPN。
