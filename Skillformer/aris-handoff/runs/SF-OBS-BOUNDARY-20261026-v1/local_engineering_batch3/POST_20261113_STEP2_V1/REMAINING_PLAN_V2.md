# 第 2 步剩余工作（v2，2026-11-13）

取代 `POST_20261110_FORMAL_CHAIN_V1/REMAINING_PLAN_V1.md`（2026-11-10 03:55，写于第 1 包复审 BLOCK 之前）。依据：`STEP2_MAP_WORKFLOW_V1.json`、`P1_FIX_DESIGN_WORKFLOW_V1.json`、`ENGINEERING_DECISIONS_V1.md`（均在本文件夹）。

## 现状
- 诊断重跑链已结束：SELECT_Q（Q 的 6 条全部 PASS）；U 交接给 qraw1001 和 qout1001。
- 用户决定：后续全部在 241 上跑；第 2 步本地工程已开工（11-13）。
- 第 1 包（训练器 v7、产物校验 v7、E 判定、学习率选择、boundary v16、run v16、E 入口、调度器 v18）：Codex 第 1 轮 BLOCK，7 项阻断全部核实成立，尚未修复。
- 不存在：compute_u_v3、estimate_budget_v3、E 计划生成器、C4b、C5、C7、C10。

## 甲、本地工程（不碰服务器，不需要用户另作决定）
1. **U 链（单独复审）**：compute_u_v3（从交接读 qraw1001 和 qout1001 的认证曲线，U 规则原样执行）、取原批次曲线的辅助工具；随后 u_approval_check_v2。
2. **第 1 包第 2 轮**（新文件版本，旧文件不动）：
   - 叶子模块：failure_kind_v1（统一失败类别）、e_roster_v1（D3 名单写成代码）、e_attempt_schema_v1（尝试证据格式）；
   - eng_gates_v2、formal_s6_train_v8、stabilization_artifacts_v8；
   - lock_q_grid_v2、u_approval_check_v2；
   - formal_training_boundary_v17（只做闭包与录制配额检查；正式闸门改为 v18）、formal_training_run_v17；
   - formal_eng_coverage_run_v2；
   - a4_remote_stage_v19（最后冻结；钉 241 的 wire 副本）；
   - 本地工具：make_e_plan_v1、edet_report_v2、q1_results_collect_v1（骨架）。
3. **预算工具 estimate_budget_v3**：用被接受那次尝试的时长；241 与 243 分开；计入保留时间、E-det 和 E-nf。
4. **测试**：新的 241 测试运行器；只在 241 上跑，只用 CPU，先做只读 ps 检查。
5. **自查与复审**：对抗用例表 → 规格 V2 → 派发文本交用户转给 Codex。
6. **第 2 包**（第 1 包通过后）：C4b（supervisor v16、accept v16）、C5（common v25 及 remote、runner、gate、executor 级联）、C7 证据读回、C10、在策略副本上走真实入口到 SSH 边界、复审。
7. **文档**：第 2 步修订条目草稿（交用户批准）、披露清单 V2、第 2 步草案 V7。

## 乙、用户决定（时间点）
- Q 下 joint 的身份：E 计划批准前。
- OOM 证据定义收窄、并行数、Q-b 切换是否加保护：E 计划批准前。
- U 与规模：两个工具复审通过后。
- E 计划、部署、每次服务器动作、预注册写入、预算、S1–S9 锁：各自的时间点（见地图）。

## 丙、服务器阶段（241，每步单独批准）
批次 E：Q 第一段 6 条（1e-3）→ 锁网格 → Q-a 15 条或 Q-b 21 条 → E-det、E-nf → 预注册写入包（用户确认一次）→ codec-2 → full → ego_only → ego_map → codec-2 output_only。

## 顺序说明
compute_u_v3 的哈希会传进 u_approval_check_v2、E 入口、stage v19 和 E 计划，所以它先做、先复审、先冻结。stage v19 最后冻结；之后再改任何上游文件，都要换 stage 的新版本。
