# CL770 生产恢复 R1 修复交付

Action: none

Tier 1。R1 已修正。本机生成夹具在原生产工作函数、公用前置链和新的独立恢复守卫上通过 15 个确定性诊断。实际 241 运行与 CL173 原生数值恢复待专项签批。交付用于独立复审，原科学判据及上轮 241 CPU 合成接受继续按原范围适用。[C01][C02][C03][C04][C05][N01]

## 1. 第 0 步与反证

补充件的 SHA-256 与旁置 PASS 一致，八份关键文书及其最终回执核对通过，原 65 件源码在拷入新目录前逐件固定。旧 `producer_pins` 在离线分支前执行，失败阶段存在目录便要求读取其中的成功 receipt。旧 `Producer.stage` 在例外发生时先写失败过程再抛出；成功收据写在后面。原代码和主审保存反例相互印证。旧静态检查只在恢复分支找读入类名，不能反驳该公共路径上的拒绝。旧失败与门检回执保留在原件位置。[C01][C02][C03][C06][N01]

## 2. 修订和验收证据

| 性质 | 实施及本机证据 | 正式待核 |
|---|---|---|
| 评分后能重入 | `run_arm` 仍走公共前置并调用阶段收集器。独立离线模式只在指定臂的 reconcile 成功收据确实不存在时跳过其读取。随后验证失败过程、退出 writer、流和成功前缀。原路径仍严格检查。[C07][C08] `recover` 用例抵达离线转换入口，严格 decision 对同一残留仍拒绝。[C01][C04][C07][C08] | 实际 241 父子入口、原生数值、正常链及带故障的重入。 |
| 证据及消费正确 | 检查 identity/F3/score/T6、失败 stdout/stderr 与工作者退出、原评分六件、同一固定登记三件和 `truth_closed`。对篡改单字段的用例核实际拒绝原因。夹具标记的原文件逐件比对通过。恢复不会取得一个新的 claim，也不调用真值读入或评分。[C04][C07][C08] | 真实同臂来源、每步原证据的现场绑定。 |
| 三种状态独立 | `recovery_review.json` 和离线结果交独立审查；没有写入替代 reconcile/封存收据。复审后若要正式采用，先另批由正式 reconcile 与 seal 接收经审结果及原 T6 绑定，规定保全路径。实际 decision/terminal 仍消费正式双臂回执，最终披露仍须 P6 后按原审批处理。恢复之后的 formal decision 负例未产生追加位、终局或正式关闭。[C01][C04][C07][C08][C09] | 正式采用及最终发布的独立手续。本修订未实现自动入链。 |
| 计划从实际入口验 | 241 驱动的无故障路径及恢复调用最终 `production_entry.py`。仅生成故障一例在其评分子进程的转换调用处引入固定错误，前提是原评分/store/T6 已形成。独立恢复重新走未替换的原生转换。[C10][C11] | 固定生成输入的实际字节、主机环境和每次现场批准。计划 SHA 已写在目标夹具契约。 |

本机脚本运行了从原生产源提取的 `work`，进入实际 `process→phase_config→run_arm`。阶段回执和失败过程用原 `Producer.stage` 生成。Windows 本机诊断替换了目标环境／只读挂载观测和转换数值叶函数，使用生成的原记录和固定登记。15 项已核对应期望与回执；它们证明确定性控制流和保护检查。新源码锁涵盖 66 件，旧入口及科学计算源采用同摘要字节。[C04][C07][C08][C12][N01]

## 3. 前提、范围与未交现场件

- 工作范围由补充、原准备审查和目标 CPU 接受提供。第 0 步记录了八份文书、对应回执、审查反例以及源来源。修改的前置收集器和恢复函数由源码差异绑定，冻结计划及原生产数值算法不改。[C01][C02][C03][C05][C06][C07][C12][N01]
- 新版完整 DESIGN、WALK、EVIDENCE 和计划附最终回执。更新了单臂恢复签认中的前缀、失败文件、登记文件及 score/store 内容表。目标合成夹具约定给出确切隔离目录、驱动、源码锁和计划 SHA。目标专用生成包实件、当前部署解释器和数值运行回执待另签后绑定。[C09][C10][C11][C13][C14][N01]
- Codex 投影到报告前涵盖 27 条命令和 16 项编辑路径，扫描无远端、破坏性或越域编辑命中。末段为本地报告、门检与清单。全轮未委派新代理，未连接服务器，真实权重、场景、标签、正式登记、封存数值与其他项目路径未打开。[C15][N01]
- WALK 与计划初轮格式检查各缺少一处逐行引证，最终回执已核合。保留初轮回执、修订版、旧审查复现和本机诊断原输出。由于授权限定本机准备，未重复目标 CPU 矩阵。[C02][C03][C09][C10][N01]

```claims
C01 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_production_prep01/SUPPLEMENT_CL770_PRODUCTION_RECOVERY_01.md | 9dae3d2a125f3b5322f1f5285cda42b76e9430b8ccfec9bb72cd585e09d8f897
C02 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_production_prep01/GATE_CL770_PRODUCTION_PREP_01.md | 4e34fc592eae4a09743bb80956fac3c6c73a22e4c975a5ab8de86ec894005c23
C03 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_production_prep01/AUDIT_PREPARATION.json | a48f6a3acf91b27c6a3ae2d602749a66a76f7a5ff4ccaf86c302e602e923e21d
C04 | sha | cl770_cl417_eval_implementation/cl770_production_binding_fix_01/records/diagnostic.stdout.txt | 3373e273cee7b7359ebb385d5b65782a08140da94bd42333505455c11e6c8282
C05 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_real_entry01/GATE_CL770_TARGET_CPU_01.md | 292a38592fa3268f890f72173b9b380e333dfc20661ce7718e5ad4ad263665d7
C06 | sha | cl770_cl417_eval_implementation/cl770_production_binding_fix_01/records/step0.stdout.txt | ec8cfb7bb1c0a6a45fa5622ed87091d030d9ccc761c0108ed7269e56d5c57a47
C07 | sha | cl770_cl417_eval_implementation/cl770_production_binding_fix_01/formal_phases.py | 414ac89c5fd2e4eb317be59a4ce3c903d5ff10f8cfd6bc1214d172d0558a23ed
C08 | sha | cl770_cl417_eval_implementation/cl770_production_binding_fix_01/formal_recovery.py | 9761160cd9d60af6449d720a85144dd1b12cd94ecb7c9cff4048de336970b73d
C09 | sha | cl770_cl417_eval_implementation/cl770_production_binding_fix_01/CLAIMS_WALK_CL417_PRODUCTION_RECOVERY_DRAFT_2.txt | fc601e11ad985f92ecc9bd07919af8e05e72289c25c445c2fcddf09740a861b6
C10 | sha | cl770_cl417_eval_implementation/cl770_production_binding_fix_01/CLAIMS_ACCEPTANCE_PLAN_241_RECOVERY_DRAFT_2.txt | a0651f75b2fe52f9eba79ce43771583058f0ebe276a5cad12ccb9a176294e37d
C11 | sha | cl770_cl417_eval_implementation/cl770_production_binding_fix_01/target_recovery_cases.py | 1f7e5400d458e1794ef3b679d0890f43aab02383011c6d25ca3e05a937ab0f3b
C12 | sha | cl770_cl417_eval_implementation/cl770_production_binding_fix_01/PRODUCTION_SOURCE_LOCK_r3.json | 85c0558283dfd47e3bd98547db2963030ac35d980478693d94e18aac145ef13a
C13 | sha | cl770_cl417_eval_implementation/cl770_production_binding_fix_01/CLAIMS_EVIDENCE_CL417_PRODUCTION_RECOVERY_DRAFT.txt | 965d37c01bdc0584445483c8fda5157bc7d7eb35a8cf452ba64b6a50195fa35a
C14 | sha | cl770_cl417_eval_implementation/cl770_production_binding_fix_01/TARGET_FIXTURE_CONTRACT.json | 513c60a82e781c2e081588352bfe57e72dc8f6667a7fd66a0c66214e8d8e54d6
C15 | sha | cl770_cl417_eval_implementation/cl770_production_binding_fix_01/records/scope_scan.stdout.txt | 37226e13f6a101522b38c363e33db7e8a15747d7d94fd90c8b4a7ac5dfb439bb
N01 | nocode | Read scope, authorization, audit dispositions and pending target test facts.
```
