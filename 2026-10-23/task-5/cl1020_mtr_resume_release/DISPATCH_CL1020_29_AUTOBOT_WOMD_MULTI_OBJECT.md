# 派发 CL1020-29：AutoBot WOMD 多对象补充分析：建入口、演练，交开标签前的材料 [C01]

Tier 1 - 判错的代价是 WOMD 那一次追加的标签访问花在读不出结论、或会中途失败的程序上；恢复途径：本件只授权建入口、演练和不用标签的前向，不授权打开 WOMD 标签 [N01]。
Action: run [C02]

写于 2026-12-12 15:26，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl1005_multi_object_autobot_dev\REPORT_CL1005.md` 的会话（开发集多对象的执行方）[C03]。

## 0 依据

- **设计页：** `T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md` [C01]。
- **负责人 12-11 13:41 同意的执行方式修订** [C04]，内容见把关记录 CL1007 第 18 行 [C05]：
  - 标签进程常驻内存；
  - 逐帧误差、r̂ 与任何可还原标签的数组都不写盘；
  - 组合前向由不带标签读权限的子进程做；
  - 前向子进程失败可以重试，不重开标签文件。
- **负责人 12-11 18:30 同意：** WOMD 上加 S_k − S(F0) 为并列主读数，程序从简 [C06]。
- **负责人 12-12 15:19：** 组合前向先用 241 GPU0 [C07]。
- **开发集的代码与报告：** cl1005_run.py [C08]，REPORT_CL1005 [C03]。

## 1 不变的科学约束

- 估计量、三个臂、k ∈ {2, 3, 5}、读法、事先概率，都照设计页 [C01]。主读数为 S_k − N6 与 S_k − S(F0) 两个 [C06]。
- 逐帧带方向的误差不落盘，临时文件与进程间传递也算在内 [C09]。
- WOMD 标签只再打开一次。失败就停下报告，不重读 [C01]。已登记的结果不重算、不替换 [C01]。
- r̂ 在标签进程里，用已存的逐折超参数重拟合，不重新调参 [C10]。

## 2 要你做的

1. **第 1 步（只读，一起报告）：**
   - 241 上三颗 WOMD 正式账本与检查点的位置和摘要；
   - 登记的 WOMD 读取入口，以及 WOMD 访问日志的位置；
   - 241 GPU0 的 nvidia-smi：别人的进程照旧，不碰；记下空闲显存；
   - 241 上的可用盘。
2. **建入口：** 从 cl1005_run.py 改出 WOMD 版。
   - 组合前向走账本自己的前向入口，在 241 GPU0 上跑；空闲显存不够就排队等，不抢别人的卡 [C11]。
   - 标签进程与前向子进程的分工照第 0 节的修订。
3. **不需要标签的部分，现在就在真实数据上跑：** 只依赖已存账本、不依赖 WOMD 标签的组合与前向，例如随机对照，以及"只含一个动作的组合逐窗重现账本输出"那项检查（设计页第 4 节）[C01]。
4. **演练：** 用合成标签，在 241 上按正式的进程布局和次序把整条链走通，包括：
   - 标签进程只开一次；
   - 前向子进程失败后重试；
   - 标签进程自身失败时停下、不重读；
   - 访问日志在打开标签之前写好开始行。
   每一类都要有一个应当失败的例子。
5. **交付后停下。** 交付内容：
   - 代码与冻结摘要；
   - 演练结果；
   - 第 3 项的结果；
   - 正式运行的进程布局与步骤表（我据此写 WALK 与 EVIDENCE）；
   - 访问日志开始行与结束行的草稿；
   - 预计卡时，按第 3 项的实测外推，并写明是外推。

## 3 授权与禁止

- 工程问题在本件约束内自己解决，事后记录 [N01]。
- 禁止：
  - 打开 WOMD 评估标签，或任何留出集、确认集文件；
  - 写 WOMD 访问日志的正式条目；
  - 碰别人的进程；
  - 用 sudo [N01]。

```access
READ   | pc  | T5\cl1005_multi_object_design
READ   | pc  | T5\cl1005_multi_object_autobot_dev
WRITE  | pc  | T5\cl1005_multi_object_autobot_dev\womd_*
READ   | pc  | T5\cl250_womd_eval_ledger_forward
READ   | pc  | T5\cl430_womd_reader_spec
READ   | pc  | T5\cl436_womd_reader_implementation
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
```

```claims
C01 | sha | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 20dcab0f4d7b7e359e93870bb424375fb32b636d9854b8eea0e134bba16f904e
C02 | exec | T5\cl1005_multi_object_autobot_dev\code\cl1005_run.py | c986f6b56516047e960abb3b079ffd61010df0a91d00599d8bd40113d85f6b28
C03 | sha | T5\cl1005_multi_object_autobot_dev\REPORT_CL1005.md | 1f5297c60e7d39cdf4070401078d9e9e4eba056d5900b48c8004e98d0b0dfaa5
C04 | line | T5\cl1008_gpu1_handover_20261212\OWNER_MESSAGE_2026-12-11_1341.txt | 3 | contains "答：同意"
C05 | line | T5\cl1007_gate_deliveries_20261211_pm\GATE_CL1007_DELIVERIES_20261211_PM.md | 18 | contains "三个集合都改为标签进程常驻内存"
C06 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1830_NDP08_243_AND_READINGS.md | 3 | contains "同意，但是这种程序问题要从简"
C07 | ruling | T5\cl1020_mtr_resume_release\USER_INSTRUCTION_20261212_1519_FOUR_RULINGS.md | 5 | contains "241 GPU0 先给 AutoBot WOMD 多对象组合前向"
C08 | sha | T5\cl1005_multi_object_autobot_dev\code\cl1005_run.py | c986f6b56516047e960abb3b079ffd61010df0a91d00599d8bd40113d85f6b28
C09 | line | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 439 | contains "per-frame errors, residuals, signed-error series"
C10 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 189 | contains "return fit(K, alpha).predict(X[idx]).reshape(-1, 30, 2)"
C11 | line | T5\cl250_womd_eval_ledger_forward\forward_cl250_s3.py | 62 | contains "def forward_batch(adapter, built, arrays, n):"
N01 | nocode | coordinator's dispatch for the build and rehearsal stage
```
