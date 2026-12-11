# 派发：A4 第二阶段（raw、output_only）本地准备 v1

日期：2026-11-06
依据：codec-1 验收 `POST_20261106_CODEC1_ACCEPTANCE_V1/CLAUDE_CODEC1_ACCEPTANCE_AND_REUSE_CHECK_V1.md`（`ce3ba71c…`）；用户原文“现在继续推进”。

## 固定输入（不得改动）

- codec-1 前驱：
  - 条目 `a4_codec1_task_20261106_v4`
  - checkpoint `6a315eaf…`
  - provenance `972446cb…`
  - completion `82bd16a0…`
  - producer request `5c9fe18c…`
  - 已执行的 codec 阶段 plan：以 `G1_CODEC1_PHASE_PLAN_V4_2048_DRAFT_V1.json` 定稿后、实际绑定的那份文件为准，请列出它的 SHA
- 四个最终清单 SHA、K、U 规则、预注册 `d9d617a7…`：与 codec 阶段完全相同，由 v2/v4 门禁强制继承。
- native 训练参数：full q；raw 用 `raw_waypoint`，output_only 用 `output_only_frozen_D`；seed 1001；lr 3e-4；两臂的 updates 都是 H = 19,200；V0 每 960 步验证一次，共验证 20 次。

## 要做的

1. **native 阶段 plan。** 用 G1 v2 的 native 形状：stages 依次为 raw、output_only；predecessor 绑定上面的 codec plan、completion、producer request 和 checkpoint。每个 stage 的 limits 都要填 `seconds`、`output_bytes`、`gpu_memory_cap_mib`。这三个值先留空，只给出依据和建议值，由用户决定。
2. **静态包。** native 阶段的 `phase_plan.json` 跟 codec 阶段不同，所以需要一个新的静态包条目（建议命名 `a4_native_bundle_20261106_v1`）。代码和控制文件与 v6 相同，只把 `phase_plan.json` 换掉。raw 和 output_only 共用这个包。同时说明它与 v6 的逐文件差异。
3. **两个 task 草案。** `a4_raw_task_20261106_v1` 和 `a4_output_only_task_20261106_v1`。output_only 的 `raw_task_entry` 指向 raw。两者的 codec 引用都指向 codec-1 task 根目录下已验收的三件产物。按 V3.2 的路径规则做检查。
4. **资源依据（只给建议，由用户定）：**
   - **显存上限：** native 模型（batch 32）的峰值不能用 codec 的数据推算。请先给出解析估算：参数量、优化器状态、主要激活的量级。另外准备一个测量脚本：只用合成输入，在本机 GPU（RTX 4050）上跑若干步 forward/backward 加 AdamW，记录 `max_memory_allocated` 和 `max_memory_reserved`。**这个脚本只有在用户明确批准后才能在本机 GPU 上运行**；没有批准就只交付解析估算。cap 的建议值取实测峰值或估算峰值加余量，并说明它对启动门槛（free ≥ cap + 2048）有什么影响。
   - **时限：** 参考 codec-1 在共卡下实测的约 26 ms/步（只作参考，两个模型的规模不同），以及本机测量得到的每步耗时（如果测了的话）。估算 19,200 步训练加 20 次 V0 验证（每次 78,437 条记录）的总时间，并给出单臂时限的建议值。
   - **产物上限：** checkpoint 大小按参数量计算；provenance 包含 record ID（codec 那次约 9.5 MB）、逐步日志和验证记录。据此给出 `output_bytes` 和 `return_bytes` 的建议值。
5. **走查。** 在 policy 副本上用真实的 gate 和 runner，依次走 upload（native 包）、raw task、output_only task，各自走到注入的 SSH Popen。native 前驱要用真实回传的 codec-1 产物和 completion，由真实 v6 entry 跑 preflight，结果必须 PASS。另外要测试：如果篡改 codec checkpoint、completion 或 producer request，任何一项都必须被拒绝。
6. **交付。** 提交 `A4_NATIVE_PREP_DELIVERY_REQUEST_V1.md`，交 Claude 复审。资源建议值单独列成一节，供用户决定。

## 禁止

不连服务器，不查询服务器 GPU，不启动任务；没有用户批准，不在本机 GPU 上运行任何东西；不改预注册和合同；不释放 `read2-final-20261105-hold`；不改动任何已登记的科学参数；不冻结 U。
