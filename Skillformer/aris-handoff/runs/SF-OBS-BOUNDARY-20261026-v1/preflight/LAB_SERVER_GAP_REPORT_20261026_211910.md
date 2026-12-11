# 实验室服务器只读核验与下一门

日期：2026-10-26。合同：`SF-OBS-BOUNDARY-20261026-v1`。

结论：服务器入口与既有 6,887 个 DB 的机械边界已经核验，但正式 P0 仍为 `PRECONDITION_BLOCKED`。没有发出解压或显式远端写命令，没有打开 DB 内容，没有启动 GPU 作业；解释器/site 行为与 `sort` 临时文件等偶发文件系统效应当时未单独测量，因此不作“绝对零写入”声明。原探针已归档并退役。

## 已经确认

- `thsxw@10.4.42.243` 可通过 Windows OpenSSH 登录；远端是 `newslab-server243`。未使用或杜撰 SSH alias。WSL 侧缺少可用认证，不作为执行入口。
- 节点为 32 CPU、约 60.4 GiB 内存、1 张 RTX 5090（32,607 MiB）。探测时 GPU 已占用 29,625 MiB、利用率 89%，因此不可调度。
- 11 个原始归档存在；未打开或解压。既有解压根包含 6,887 个 DB、710 条按登记确认的 recording。
- 登记 CSV 的 SHA256 全部吻合。实际 DB 相对白名单无缺失、无额外项、无重复、无大小不符。
- 710 条恰好由 `train_pool_v2=564` 与 `development_v2_full=146` 构成；与 `confirmation=243`、`sealed20=20` 均零交叉。
- 本线历史排除 100 条全部位于 `train_pool_v2`，工程 pilot 额外暴露 17 条也全部位于该池；二者均未污染 development、confirmation 或 sealed20。

## 为什么还不能训练

1. 这 710 条是另一条科研线已登记的 train/development 提取子集，不是整个 nuPlan；原始归档存在不等于本线可继续解压。
2. SkillFormer 自己的 D0/V0/A/B 清单尚未冻结。已知机械上限是：全角色候选至多 610 条，未观察 B 至多 593 条；这不是最终样本量。
3. 白名单包含来源命名空间 `test` 的 477 个 DB。用户已说明本目录是获准 train/development 子集，但本线仍需在角色清单中显式记录其来源语义，不能凭目录名自动解释。
4. anchor 身份、同 recording 多 DB 合并、窗口不重叠、重复记录规则尚未实现为可审计 manifest。
5. 旧 codec/checkpoint/`z_stats.pt`/cache 的训练与选择 provenance 未过门禁。无法证明时必须在干净 D0/V0 上重建。
6. 正式 GPU-hours、单任务时限、并行数之外的总 job 上限、存储与重试预算仍未登记；GPU 当前也正被共享任务占用。

## ARIS 决定的下一步

下一步不是 GPU，也不是解压。先在本地生成一个**候选容量与角色分配提案**：只使用已登记 recording 身份和现有历史排除账本，提出 D0/V0/A/B 的父 recording 分组、来源/城市分层与最小容量；不读取未来轨迹，不打开 confirmation/sealed20，不把提案当作已冻结清单。随后补齐旧资产 provenance 与预算，才有资格冻结 S1 并实施 S1–S4 sanity。

任何服务器写入、环境安装、代码部署、DB/schema 打开、cache-capable 初始化、重扫描或 GPU 运行仍需事前取得用户明确许可；生产 queue 保持关闭。已执行探针的字节级源码保存在 `audit/executed-probes/20261026/`，工具路径中的旧入口现已 fail closed。
