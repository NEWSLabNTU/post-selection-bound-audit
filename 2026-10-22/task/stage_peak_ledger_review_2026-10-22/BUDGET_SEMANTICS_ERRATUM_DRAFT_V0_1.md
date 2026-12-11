# 预算语义勘误草案 v0.1（待批准，未冻结）

日期：2026-10-22  
状态：`DRAFT_FOR_REVIEW_NOT_APPROVED_NOT_FROZEN`  
本草案不修改现有冻结协议、数据边界、pilot 名单或任何已登记科学规则。
适用范围仅为 15-recording Gate S ScenarioNet pilot；不自动放行全量转换或 HDF5 阶段。

## 1. 现状与修改理由

现有条文要求 writer 在写入前同时覆盖文件长度、flush/close、索引、metadata、
allocation quantum 和阶段峰值，并保留 4 TB。应用层可以严格限制已序列化的逻辑
字节、文件数量和路径布局，但在无 project quota、无完整 ext4 feature/metadata
worst-case 证明的共享文件系统上，不能诚实保证每次目录、extent metadata 和瞬态
分配在 mutation 前均受完整物理硬界约束；写后 `st_blocks` 只能检测，不能使已发生
的物理越界回滚。因此需明确区分“可强制硬限制”和“物理风险监测”。

## 2. 候选预算语义

### 2.1 写前可强制硬限制

每个原子动作前必须同时验证：

1. 已发布逻辑字节 + 当前 recording 已暂存逻辑字节 + 下一动作的计划逻辑 charge
   不超过相应固定数据预算；
2. 文件数量、manifest 表示、路径深度、UTF-8 名称长度、单文件序列化长度和并发数
   不超过已批准并绑定哈希的上限；
3. 实时 `df` 空闲量足以覆盖：4 TB 检查点低水位 + 下一动作计划 charge + 同一阶段
   剩余规划峰值（明确排除下一动作）+ 已批准的 `nonwriter_remaining_peak`，避免重复计费。

逻辑或布局上限失败为 `BUDGET_BREACH_STOP` 或
`IMPLEMENTATION_MISMATCH_STOP`，必须发生在创建目标文件前。阶段 planning margin、
物理 allocation surcharge 和 `nonwriter_remaining_peak` 尚需另行合理推导、测试和批准；
旧的 122 GB/2 GB 候选余量及已失效峰值不得自动沿用或称为已验证、已冻结。

### 2.2 物理分配监测与停止

每个文件 write/flush/close/fsync 后立即核对该文件大小与分配；在 coordinator 状态更新、
recording 开始及 atomic publish 后对 writer root 做完整分配检查并重查 `df`，避免每个
小文件全树扫描造成 O(N²) I/O。若实际分配超过批准的 planning charge、出现未知输出类别，或
低于 4 TB 检查点低水位，则分别执行 `IMPLEMENTATION_MISMATCH_STOP` 或
`SPACE_PAUSE`，保留现场。该 postcheck 是风险检测和停止机制，不称为物理
fail-closed，也不保证共享盘的 4 TB 是全局不变量；其他用户可能在检查之间改变空闲量。

## 3. 保持不变的科学边界

- 冻结预测器、研究问题、estimand、split v2、锚点/target 规则和统计登记不变；
- 固定 15-recording pilot 名单、顺序和身份不变；
- ScenarioNet/H5 的科研数据规模预算和 stride 决策规则不变，除非另有正式批准；但 Gate S
  writer 的执行约束由“实际物理字节写前硬界”改为“逻辑字节写前硬界 + 实际占用报表及停止阈值”，
  这是必须显式批准的语义变化；
- 不因空间或 writer 失败而截断、跳过、替换 recording，或改 stride/manifest；
- 任一 recording 失败即阻断整个 pilot。失败现场不自动删除；只有完成全名单、全部
  身份与 writer 验收后，才允许生成可用于科学分析的 pilot 结果。

## 4. 风险与待批准事项

该语义降低的是“文件系统内部物理分配在 mutation 前具有数学硬界”的工程保证，
不降低逻辑预算和科研名单完整性。残余风险包括共享盘并发占用、目录/extent metadata
超出 planning charge，以及 postcheck 时物理分配已经发生。

采用本草案不等于 Gate F 立即通过。至少还需：

1. 用户明确批准本预算语义勘误；
2. 冻结 planning margin、`nonwriter_remaining_peak`、文件/路径上限及其证据；
3. 将配置、真实调用链和哈希绑定；
4. 通过写前低水位、逻辑超限、物理 allocation 异常、失败残留、整名单阻断等合成回归；
5. 单独取得 pilot 执行授权。
