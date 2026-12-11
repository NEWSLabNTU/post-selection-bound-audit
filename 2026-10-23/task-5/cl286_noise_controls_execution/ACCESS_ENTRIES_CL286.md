# CL286 dev 真值访问条目草稿（规格 v0.3 §6）

状态：**草稿，未编号，未追加**。截至 2026-11-18 第一阶段（不用 GPU）结束，CL286 读取 dev 真值 0 次，没有打开 H5，没有向 `cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md` 追加任何文字。按规格 §6 与回函第 3 项，条目编号在每次追加紧前从当时末号顺延，草稿不占号。

开工时访问日志（2026-11-18 18:04 +08:00，本机实测）：SHA-256 `044d53c85c70d4b467816c6a3b9f5f3968da479330d58bce209eca7d69d385fd`，393 行，末条为第 42 条（CL290 第 0 部分）。第一阶段结束时（2026-11-18 19:36 复核）：日志 SHA `f12bf928e48ea14e93b84a45323ffa77b19c7422aca929b8c23ce9e2606b1618`，404 行，末条为第 43 条（CL290 第 1 部分，由并行会话追加，非 CL286 所写）。

共同依据（每条照填）：冻结登记 `b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79`、补充说明 01 `ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89`、补充说明 02 `9b1255ffa486ffefa44489c3d582890bfe3c806445f47fc6700a5d20f86a3820`、规格 v0.3 `4f7030b3da600d0a5a2902ab0b4b50794edc15d0c817beb274ae0cd2d963c3a7`、派发 `e5006265ad4748235b7920ccd2c33b284d3dc2f6a8cc4c4a0818fcc353f6b042`、执行派发 `b98959d716d747a7afeb3e32010140bd99d8ed706005d8b1affdd17063264523`。H5：`/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5`，期望 SHA `ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa`（第一次记入日志的读取内对已打开的同一 H5 核对，核不上即停）。缓存 `/home/thsxw/cl131/formal_s20261007/cache_v2`（头 `b3beef9b…`）。

各种子沿用的 unlock（开工已核文件 SHA 与内容；用途 scoring，登记 `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`，三份 registration_path 的文件 SHA 均为此值，ssh_log #470）：

| 种子 | unlock 路径 | SHA-256 | registration_path |
|---|---|---|---|
| 20261006 | `/home/thsxw/cl131/formal_s20261006/cl182/unlock_scoring.json` | `a9b85f658b2f6e592cc49bfea726838aedb81adeee92558e2f3e8fd594db8ec0` | `/home/thsxw/cl131/formal_s20261006/gate/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md` |
| 20261007 | `/home/thsxw/cl131/cl151_scoring/unlock_scoring.json` | `b41769c98334c0a73707f99d38161bae481ea50a3a3f74a7fd78dbe8224cd653` | `/home/thsxw/cl131/cl149_gate/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md` |
| 20261008 | `/home/thsxw/cl131/formal_s20261008/cl167/unlock_scoring.json` | `861dbfbb2302ae058e3b78d0bdfd0513b48cd874f77ecf315d838ccdb3d3d510` | `/home/thsxw/cl131/formal_s20261008/gate/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md` |

## 十五次访问

| 草稿 | 种子 | 批次 | 计划读取窗 |
|---|---|---|---|
| A1 | 20261006 | N1 + N1b 四幅度共读 | 可替换窗 2,455，逐窗 get 一次 |
| A2 | 20261007 | 同上 | 同上 |
| A3 | 20261008 | 同上 | 同上 |
| B1–B6 | 三颗 × ε 序号 0（0.01 m）、1（0.1 m） | N2 打分（相对自身 S0′） | 全部评估窗 2,915 |
| C1–C6 | 同上六对 | N2 描述（CL167 包装的 CL152 run） | 全部评估窗 2,915 |

## 条目正文模板（逐条照此填，追加时编号）

> 第〔追加时顺延〕条（CL286，种子〔种子〕，〔N1+N1b 四幅度共读／N2 打分 ε=… m，幅度序号…／N2 描述 ε=… m，幅度序号…〕）  
> 用途：〔N1/N1b 打分／N2 相对自身 S0′ 打分／CL152 完整描述表〕；解锁用途均为 scoring。依据：冻结登记 `b3245ac1…`、补充说明 01 `ddf33b5f…`、补充说明 02 `9b1255ff…`、规格 `4f7030b3…`、派发 `e5006265…`。首次真值读取前冻结的代码、配置、部署包、八闸记录与正幅逐文件清单见〔`CODE_FREEZE_CL286.md` SHA、完成时间〕。  
> 读取路径：241，〔实际驱动、SHA〕；H5Truth('dev', `/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5`, `/home/thsxw/cl131/formal_s20261007/cache_v2`, 'scoring', 〔上表 unlock 路径、SHA〕)，check_split 返回〔split、purpose、unlocked、登记 SHA〕。同一进程所读正式账本／扰动输出及 SHA：〔填〕。  
> 读取对象：ego 组 center_gt_trajs 与 center_gt_trajs_mask。计划〔可替换窗 2,455／全部评估窗 2,915〕逐窗 get 一次；实际构造次数〔填〕、实际唯一窗数/调用数〔填〕。坐标与逐帧误差向量只在内存；实际写出的标准表、汇总、计数与 SHA〔填〕。  
> 补记：〔开始、结束、时区、服务器时钟、任务日志号、退出码或失败位置〕。〔何人何时首次查看哪些汇总，文件 SHA；未查看则写未查看〕。其余数据集未访问。

## 已追加记录

无。
