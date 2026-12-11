# 第 2b 包实现计划 v1（2026-11-14，台北时间晚间）

依据：PACKAGE2B_DESIGN_ADDENDUM_V3.md（设计复审第 3 轮 PASS，CODEX_REVIEW_ATTEMPT20）、P2B_DESIGN_CARRY_FORWARD_V1.md。新文件都放在 `P2B/`；由冻结文件改出的文件，都有可逐字节复现的生成脚本，放在 `P2B_BUILD_PARTS/`。冻结的 2a 字节一律不动。

## 顺序与进度
1. e_roster_v2：已完成，生成脚本 derive_e_roster_v2.py。
2. e_attempt_schema_v2、eng_gates_v3：已完成，只换了 import，生成脚本 derive_schema_v2_gates_v3.py。
3. lock_q_grid_v3：已写完，含 F/P/W/H/O 划分、保护规则和用户裁定。
4. q_lock_registry_v1、q1_results_collect_v1、make_e_plan_v1：本地工具。
5. edet_report_v3（只换 import）、edet_triple_state_v1（三元组状态，设计第 5 节）。
6. formal_eng_coverage_run_v3（E 入口）、formal_enf_eval_v1（C10 入口与计数循环）。
7. a4_remote_stage_v20（由 v19 改出：闭包、E 用途、并行规则、E-nf 用途）。
8. attempt_ledger_v2、prepare_step2_v2（E 批次、续批、锁与登记、Q1c 门、三元组状态、E-nf 计划）。
9. 执行链 v26 及其级联（common、gate、runner、supervisor v17、accept v17、remote v18、executor v16、accept_evidence_v2、bindings_s2_v2、walk_s2_v2）。
10. 测试：按设计第 9 节的 1–10 条和延续文件第 2 条，全部在 241 上运行（CPU、nice 10、4 线程，先做只读探测）；在本地走查到 SSH 边界为止。
11. 自查、冻结清单，送 Codex 代码复审。

## 进度（2026-11-14 深夜更新）
- 第 1–9 步的代码都写完了，全部只做过语法检查。当前 SHA 记在 P2B_WIP_SHAS.txt。
- 第 6 步的 E-nf 服务器闸门推迟：只写了计数核心 enf_count_v1。服务器侧要一个只读 V0 的授权闸门，这是 boundary v17 之外的新路径；E-nf 要到 E 全部跑完才用，所以放到后续的 stage v21 小版本里做。
- 执行链 v26 的文件放在 CHAIN_S2E/。由冻结文件改出的都有生成脚本（P2B_BUILD_PARTS/derive_common_v26.py、derive_chain_s2e.py）。walk_s2_v2 在测试阶段一起写。
- 下一步：第 10 步，在 241 上测试（新的测试运行器、各套件、本地走查）。

## 说明
- 本地只做语法检查（compile），不跑测试。
- 代码复审通过之前，不上传任何东西，也没有服务器动作。
