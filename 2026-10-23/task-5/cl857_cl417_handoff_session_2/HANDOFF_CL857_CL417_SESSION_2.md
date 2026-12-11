# 交接 CL857：CL417 暴露对审查，交给新会话 `CL765 M_Y terminal originals handoff(2)`

级别 1 - 写错的代价是新会话按错的状态继续，或漏掉负责人已裁定、尚未签字的事项；恢复途径是新会话先读本页列出的原件，与本页对不上就停下问负责人。
Action: none
写于 2026-12-01 16:04，`CL765 M_Y terminal originals handoff` 会话（负责 CL417 审查），skills 发布 `T5\cl635_skills_release_active`，提交检查 v5。负责人 2026-12-01 16:02 决定：本会话上下文过长，CL417 的后续交给新会话，名字是 `CL765 M_Y terminal originals handoff(2)` [N01]。

## 0 新会话第一件事

1. 调用 skill `research-core`，按它的路由读 `delivery-gate-procedure` 第 0 节：先读假设账本 Google Doc（ID `10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU`），从 2026-12-01 09:48 起的各条读到 15:51；再读研究日志 [N01]。
2. 读本页第 2 节的原件。凡本页的说法与原件不符，以原件为准，并在回复里指出 [N01]。
3. 工作纪律照旧：回复中文；只读训练标签之外不读任何标签；不连服务器；路径与 SHA 放在同一个代码块里给负责人；时间从时钟读；提交前跑 `superseded_check.py`、`access_block_check.py`（凡派发）、`commit_gate.py`，交出的摘要用 `handover_digest.py` 打印 [N01]。

## 1 这条线现在在哪

- **训练正对照（CL826）判为 FAIL：**
  - e(J) = 3.447 mm，带 [0.238, 6.451]；e_X(J) = 14.372，e_Y(J) = −7.478；δ = 10.925。
  - 执行干净，三项审计（块映射、配对、台账）无缺陷。
  - 按签字设计 r5 的"审计无缺陷"支，dev 解锁暂停，等负责人裁定 [C01][C02]。
- **问询：** Codex 与 Fable 都选"照记 FAIL、暂停待裁定"[C03]。负责人另问了 Fable [C04]；协调会话事先写下了自己的判断 [C05]。
- **负责人 2026-12-01 14:37 的意见（原话要点）[N01]：**
  1. 照记 FAIL，按 r5 审计无缺陷支进入放行走查。第二对现在不训，也不在第二对上重做正对照；方案 B 和共同训练日测 m 都不做。
  2. 起草冻结设计的修订，两条，读任何 dev 标签前由负责人签字：
     - (a) dev 只对 e 写方向；块别 e_X、e_Y 只报点值与带，不写方向；e 旁报车号刀切法的标准误；
     - (b) 第二对 20261008 的触发改为"T3 触发，或首对 e 的带严格排除 0"，触发后照原合并规则。

     修订连同改动理由送 GPT 一侧做一次终审。
  3. 披露按两家意见与 Fable 的意见写：δ 不是 m；Y 块方向与预期相反；带只覆盖日间波动，不覆盖重训和车号聚类；两对同日，追加后带不一定变窄（冻结设计第 200 行 [C21]）。
  4. 若执行方只读核实 241 有空闲卡、且没有主线任务排队，可以提前训第二对；否则按触发条件训。
- **负责人 15:48：** 修好后再送一轮审查，让 Codex 核对绑定的每一条脚本和代码 [N01]。
- **起草与审查的经过：**
  - 修订 01 由 r1 改到 r4，四轮 GPT 意见都已处置 [C06][C07][C08][C09]：终审 REVISE、差异确认 REVISE ×2，最后一轮只剩一行，已在 r4 改好。
  - 裁定草稿改到 r5 [C10]。
  - **两份都还没有签字。**
- **S3 待负责人确认：** 把第二个触发条件扩到 e(H)、e(Hdel)，是审查方补充 S3；GPT 一侧原则上接受，负责人尚未确认 [C06]。不采纳时，裁定 r5 的披露里已写明要删哪几个字 [C10]。
- **最后一轮：代码审阅 CL844（16:02 前交回，结论"必须改实现，并补正数字来源"）[C11]，本会话没有把关：**
  - T3 判定、独立 oracle、测试仍只按 J 的宽度触发；
  - B7 父进程只发布阶段 pass，没有核验回执后发布追加位的正式路径；
  - M2 的四种支持 SE、逐 Q 终局判读、第二对启用流程都还没有实现；
  - 四模型共同窗要核对跨模型的录制身份；
  - 参考切片超差时，要由调用方显式阻止继续。

## 2 要读的原件

- 冻结设计 v1.0 [C12]；正对照设计 r5 [C13]。
- 训练正对照：报告 [C14]、我的把关记录 [C01]、我的独立重算输出 [C15]、逐个去掉的点值表 [C16]。
- 问询：材料 r2 [C17]、两家回答的审查 [C03]、Fable 对负责人问题的回答 [C04]、协调会话的判断 [C05]。
- 修订 01：r4 [C06]、终审 [C07]、差异确认 r2 与 r3 [C08][C09]、代码审阅 [C11]。
- 裁定草稿 r5 [C10]。
- dev 评估实现的交付与把关 [C18][C19]；dev 评估顺序讨论 r2 [C20]。

## 3 接下来的顺序

1. **把关代码审阅 CL844 [C11]。**
   - 逐条判断哪些只是实现改动（修订 r4 第 4 节已写明"实现走放行走查"），哪些要求改修订或裁定的条文。
   - 第 4.1、4.2 节（跨模型身份、参考超差的失败处理）可能需要写进放行走查的性质清单。
   - 只有条文要改时才出修订 r5；否则修订 r4 与裁定 r5 可交负责人签字。
2. **补正两处由本会话造成的记录问题（代码审阅第 2、3 节）：**
   - 2.09 mm 的车号刀切 SE 是本会话用一次性命令从 [C16] 算出的，没有存成脚本。把这个计算存成脚本、跑出输出，在裁定的下一版里绑定这份输出。
   - 我的 CL826 把关记录第 46 行 [C23] 写"未读部分不进入读数"，范围过宽：`cl826_bound.py` 决定名册、块与 cache。读数已由我按 CL799 名册独立重算、逐位相同，但那句话本身要收窄。写一份把关补记，不改原文件。
3. **负责人签字修订与裁定（含 S3 的去留）之后，进入放行走查：**
   - 实现改动派给 CL770 的执行方（交付 [C18] 的会话）；
   - WALK、EVIDENCE；
   - (v3, M_Y) 的书面指定，在 F3 之前；
   - F3 失败的补救条款；
   - 放行时 dev H5 全量 SHA 复算；
   - 以上送 GPT 一侧终审，再请负责人签字。
4. **M4 提前训练第二对：** 修订签字并完成启动走查后，由执行方只读核实 241 有空卡、且没有主线任务排队，两件都成立才开训。

## 4 本会话今天的错误（新会话不要重犯）

- 写演练的判定前没在绑定代码上跑一遍（CL826 P6 常数植入，标准误为 0）。
- 给负责人的建议没先查冻结设计 T2 第 171 行 [C22]。
- 披露里把 δ 写成整体差。
- 带向内舍入。
- 凭记忆写摘要的后半段。
- r2 把负责人 M4 的硬条件弱化成"记录"。
- 披露写"before any development label was read"，但其他线早已读过 dev 标签。
- 把封存记录里的内容当成对外公布的内容。
- CL826 把关记录里关于未读文件的说法过宽 [N01]。

```claims
C01 | sha | T5\cl826_cl417_pc_train_scoring\GATE_CL826_TRAIN_POSITIVE_CONTROL.md | 723206dc7cca5a872e4435417f6e55e5d7b6e1ad04ef7d1223021b2613d0da27
C02 | line | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md | 47 | contains "审计无缺陷：结果照记，dev 解锁暂停，等负责人裁定"
C03 | sha | T5\cl834_cl417_pc_fail_consult\REVIEW_CL834_ANSWERS.md | e933104d1ec6f52832b9e170994e74d4ce2e4509addaa9007a3cc136ed0fba0c
C04 | sha | T5\cl839_cl417_owner_question_fable\fable\RESPONSE_CL839.md | 57e697e8da6395531d305fdb3a0da09100b28000ed01bc819caf03e47cccba06
C05 | sha | T5\cl840_cl417_coordinator_view\VIEW_CL840_COORDINATOR_BEFORE_FABLE.md | ca45b90ea92e5aa8cc248cc6c0771ba94c2bd3cd76f3a9b1828315a20c96e072
C06 | sha | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r4.md | 53dba5e57f5e90bbbaf5ba1c55f1147857770103060490be65b6f7142d839bb2
C07 | sha | T5\cl844_cl417_design_amendment_01\codex\REVIEW_CL844_CODEX.md | b064d32defb6df0e14e294d19e5ae5fbc8187d971cab591348c24c1704ca0bb0
C08 | sha | T5\cl844_cl417_design_amendment_01\codex\CONFIRM_CL844_r2_CODEX.md | 289590ec50491240bdf635679b36312a1f161fee332e3cf3cd6561de15d67ca7
C09 | sha | T5\cl844_cl417_design_amendment_01\codex\CONFIRM_CL844_r3_CODEX.md | b47738000b85bbe31c8ed5f4db1c362cc23d1bc11eb58319f307929187f53ad3
C10 | sha | T5\cl826_cl417_pc_train_scoring\RULING_DRAFT_CL826_PC_FAIL_r5.md | 61b5f3c3540c6a5b46dd0e2b9c3abb4b69f829db645c2ef16f89ac3813f247ea
C11 | sha | T5\cl844_cl417_design_amendment_01\codex\CODE_REVIEW_CL844_CODEX.md | 365f1f9e55ac113828b5f2d5d5c4a8fab2e3f4c20b2e2dcf3591f1b5199b9ec5
C12 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C13 | sha | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md | a542788e6e994b122f444d73733a0eb6dec548920655c75b3e3fb086ef3413d7
C14 | sha | T5\cl826_cl417_pc_train_scoring\run_02\REPORT_CL826_TRAIN_POSITIVE_CONTROL.md | 7e839cb8731afd77842bbb27ba48d30175f266bf23bd5c6664b5e19688bdec24
C15 | sha | T5\cl826_cl417_pc_train_scoring\gate_recompute\recompute.stdout.txt | d6e806908485c4296534c40181fb8d7c92c603cc43118dd7072c89932f23cdb7
C16 | sha | T5\cl826_cl417_pc_train_scoring\run_02\CL826_OMIT_ONE_POINTS.csv | 8fa142d0d77f6401564d951e45701cab8c0d3f10633814ed8e6cec4ff013af23
C17 | sha | T5\cl834_cl417_pc_fail_consult\PACKET_CL834_CL417_PC_FAIL_r2.md | 56e184286a96b7da5b716f7fa93eb87a294908e428c44e4f047f0d1c1500826c
C18 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\REPORT_CL770_B_AND_C.md | 977df852221160084cca8e11681a8d333837da04ac6c4116d929388470aa5180
C19 | sha | T5\cl770_cl417_eval_implementation\GATE_CL770_A_B_C_DELIVERY.md | 5af3c6c60de38a70ca31152e4c00e944f9dbfc8779b73a4cd235053b60f6fcc0
C20 | sha | T5\cl768_cl417_eval_prelaunch\DISCUSS_CL417_DEV_EVAL_ORDER_20261130_r2.md | 7130e5f21df337c7d5489c21fd66f181859cbeb4c4a570497b3fe0b018379aa3
C21 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 200 | contains "带未必收窄"
C22 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 171 | contains "仅在带严格排除 0 时描述方向"
C23 | line | T5\cl826_cl417_pc_train_scoring\GATE_CL826_TRAIN_POSITIVE_CONTROL.md | 46 | contains "不进入读数"
N01 | nocode | owner's rulings as relayed in this session, the handoff plan and the outgoing reviewer's error list; not statements about code behaviour
```
