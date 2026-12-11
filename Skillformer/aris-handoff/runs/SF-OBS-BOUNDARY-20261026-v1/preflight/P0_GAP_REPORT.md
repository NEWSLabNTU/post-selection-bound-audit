# P0 冻结与缺口报告

合同：`SF-OBS-BOUNDARY-20261026-v1`。日期：2026-10-26。

结论：`P0_LOCAL_CAPTURE_COMPLETE / LAB_REGISTERED_SUBSET_VERIFIED / P0_GATE_PRECONDITION_BLOCKED`。本机与实验室只读证据已经冻结，但四角色、资产 provenance 与预算仍未冻结，所以 S1–S9、服务器写入和正式 B 继续关闭。

## 已完成的证据

- 源码：HEAD `f963a8d0d3bbb6aedde789d05acf1799cce59702`；124 个 tracked 与 1965 个 non-ignored untracked 文件逐项哈希，tree digest 为 `406696befb9bf74914910e3d96db1985027cc133445042787c7de3682a26529d`。工作区保持 dirty，不以 HEAD 代替实际内容。
- 资产：19 项 checkpoint/cache/config/history 关键资产独立哈希，均为普通非 symlink 文件。存在不等于来源合格。
- 环境：Python 3.9.25、PyTorch 2.7.1+cu118、RTX 4050 Laptop 6141 MiB；完整包列表见 `environment.json`。
- mini 数据：64 个 DB；按文件名范围字段得到 52 个父日志候选，仅作 inventory，不是正式 metadata identity。
- 历史接触：历史面板 100 个父日志按原合同禁止进入 D0/V0/A/B；工程 pilot 的 17 个父日志不能作为未观察 B。B 已知排除并集为 117。整个 265 行 cache 已反序列化，因此该 cache 本身不能再包装成未观察 B。
- 预算：当前只允许 P0/工程检查；实验室 GPU 数已核验为 1，但正式 job 数、GPU-hours、单任务时限、存储、重试和费用均未登记，生产 queue 为 false。
- 实验室入口：`thsxw@10.4.42.243` 已通过 Windows OpenSSH 只读核验；未假设 alias。1 张 RTX 5090（32,607 MiB）探测时占用 29,625 MiB、利用率 89%，不可调度。
- 数据边界：现有 6,887 个 DB / 710 条 recording 与登记 allowlist 路径、大小和 SHA256 证据精确吻合；564 条 train + 146 条 development，与 243 条 confirmation 和 20 条 sealed20 均零交叉。
- 历史交叉：100 条全角色排除和 17 条额外 B 排除全部位于 train pool；development、confirmation、sealed20 均无这些已知暴露项。
- 此次服务器检查没有发出新增解压或显式远端写命令，没有打开 DB 内容，没有启动 GPU 作业；解释器/site 行为与可能的 `sort` 临时文件效应未单独测量，原探针已按字节归档并退役。

## 仍阻断正式 P0 的事项

1. SkillFormer 自己的 D0/V0/A/B 父 recording manifest 尚未生成和冻结。已知全角色候选上限 610、未观察 B 上限 593；上限不是正式样本量。
2. anchor 身份、同 recording 多 DB 合并、窗口不重叠和重复记录规则尚未实现为可审计 manifest。
3. 白名单含来源命名空间 `test` 的 477 个 DB；角色 manifest 必须显式保存来源语义，不能从目录名自动推断用途。
4. 旧 VAE、scene checkpoints、`z_stats.pt` 和 cache 的训练/选择角色均未知。若找不到可信来源，确认性路线应在干净 D0/V0 上重建 codec/native/normalization，而不是将旧资产认定为无泄漏。
5. 服务器训练环境与正式 GPU-hours、单任务时限、存储、重试和费用预算尚未登记；共享 GPU 当前也不空闲。
6. seeds、搜索网格、cell 数/最低占用、solver、bootstrap、多重比较和正式 job 上限仍待测试前依据。

## 已有实现参数事实，但尚未冻结为新协议

当前源码默认/现有 JSON 显示 batch size 16、learning rate `3e-4`、70 epochs、AdamW `weight_decay=1e-4`/`eps=1e-4`、OneCycleLR、gradient clip 5、precision 32、SmoothL1 默认 mean/`beta=1.0`、joint trajectory weight 2.0。`use_z_norm` 源码默认 false，而现有 JSON 为 true；原入口使用动态时间 seed，checkpoint 监控的是混合 `val_loss`。这些是待修正入口的历史事实，不是新实验已经批准的超参数。

## 下一门

候选容量与 D0/V0/A/B 分配提案已经在本地生成，但仍是 `PROPOSAL_ONLY`。下一步先做本地静态审查和预检设计；任何服务器 DB 打开或 schema 查询、cache-capable nuPlan/map 初始化、安装、部署、复制/解压、后台进程、重 I/O 或 GPU 作业，都必须先征得用户明确同意，不能先执行再报告。获准后才可做最小 X-only 可用性预检；随后再处理旧资产 provenance 和正式预算，满足条件后才能冻结 S1。
