# 执行任务 CL v0.85：dev-v1 独立过滤确认外壳（阶段 A 本地定稿与测试 → 阶段 B 服务器部署与运行）

状态：DRAFT_FOR_REVIEW。两个阶段各凭一条粘贴行启动：
- 阶段 A：「批准 CL v0.85 阶段 A：确认外壳本地定稿与测试」；
- 阶段 B：「批准 CL v0.85 阶段 B：确认外壳部署与运行（工具 <阶段 A 交付的工具 SHA>）」——须绑定阶段 A 交付的工具与清单 SHA。
未见对应粘贴行不开始该阶段。

依据（全 SHA 以各自报告与清单为准，执行方先核）：
- CL81 P1(e) 草案：`cl81_dev_v1\DEV_V1_P1_DRAFT.md`（ed8e499b…）§(e)；`tools\dev_confirm_standalone_draft.py`（8d8eecf1…）；`tests\test_dev_confirm_standalone.py`（114dec1e…）；`tools\handoff_binding.py`（a2d2dac0…）。
- CL84：`cl84_r14_r2\CL84_REPORT.md`（4c3aa0d5…）；`R14_R2_MAPPING_14.json`（5072a085…）；`R14_R2_PROOF.json`（c35feff4…，含 `print_site_scan` 与限制 L1–L5）；`r14_rule_r2.py`（bc7b75fb…）。
- v4 部署件（PAYLOAD_MANIFEST 2afe0f9f…）：`serial_driver.py`（567968a6…；`dev_judgement` 第 483–512 行，请求表达式第 485–489 行，`devfilter_plan` 第 254–262 行，`accept_residual` 第 1200–1335 行）；`dev_filter_confirm.py`（c2751410…）；`supervisor.py`；`ledger_client.py`。
- `cl75_driver_v4\HANDOFF.json`（9c20b9ec…）：残留树 SHA 只取 `stop.close_held.residual.tree_state_sha256`（c9257f7b…），不得把 `batches[]` 中的 null 当作无需绑定；dev-v1 回执 49df3b1b…；token `9e73a61cde494566b926dd8424c1418b`；残留 22,548,795,392 B；输出根 `P/data/h5/dev-v1-autobot-full`。
- 用户裁定：10/29 09:41、09:52、11:14、11:27、13:57、15:55（CL v0.84 批准附言 cd12c520…），以及用户对 CL84 §6 第 1、2 项的裁定（见 §0.3）。

## 0. 边界（两阶段均有效）
- 0.1 性质：本任务只产出一项诊断证据——冻结 `trajectory_filter` 对 dev-v1 全部 783 个缺失 ego 的独立确认结果。不接受任何缺失，不改 dev-v1 账本状态（CLOSED_RESIDUAL 不变），不验收残留，不裁定 A5，不写补充产物。确认结果、残留接受、A5 是三个不同决定（用户 13:57）。
- 0.2 登记方式：采用 CL81 待裁定 #5 的 (A) 加本机诊断登记簿——结果只写控制目录文件，不进账本；本机 `DEV_CONFIRM_LEDGER.jsonl` 每条记录写 `effect = "DIAGNOSTIC_ONLY_NO_ACCEPTANCE"`，不得赋予 ACCEPTED 效力（用户 11:14）；(B)/(C) 方案不采用，不新增账本语义。此项须在批准阶段 A 时一并确认。
- 0.3 阶段 B 启动前提：用户对 CL84 §6 第 1 项（是否采用 R14-r2 映射）与第 2 项（上下文证据组合）的裁定已保存为绑定文件 `cl85_dev_confirm\R14R2_RULING.md`（由委托方保存，SHA 写入工具配置）。用户不采用映射或不接受上下文证据时，确认外壳不启动——启动闸沿用原规则：存在阻断类别即不启动。
- 0.4 不与任何写入任务并行（用户 09:41）：阶段 B 开始前与运行中，服务器上不得有 `serial_driver`、C-2 或其他本项目写入进程，账本不得有 ACTIVE 预占；有则停。
- 0.5 首次真实运行：`dev_filter_confirm.py` 从未在生产中运行（dev-v1 时外壳未启动）。阶段 B 是它第一次真实运行，失败即停，不现场改代码，不重试，不写成重复确认。
- 0.6 通用：产物只读；账本只经 RPC `status`；SSH 只用 `-i` + `BatchMode=yes` + `StrictHostKeyChecking=yes`，先 `nvidia-smi`；不 sudo；不装包；不 kill；不向已有终端输入；新工作放新目录，不改 `cl81_dev_v1\`、`cl84_r14_r2\`、`cl75_driver_v4\` 已有文件；未决项标「待裁定」；不得为通过测试放宽 v0.74、dev 判定或 R14-r2 的任何定义。

## 阶段 A：本地定稿与测试（新目录 `cl85_dev_confirm\`；不连服务器）
- **A1 工具定稿**：从草案派生 `dev_confirm_standalone.py`，草案文件不改。
  - 入口仿 `accept_residual`：账本只经 `StatusOnly`（只读 `status`，不调用任何账本写接口）；产物只读；写域只有控制目录 `C/dev_confirm/9e73a61cde494566b926dd8424c1418b/run-*`（`C = P/runtime/task_CL75_h5_serial`）；worker 用部署件 `dev_filter_confirm.py` 原样；plan 用 `serial_driver.devfilter_plan` 原样（导入已绑定的部署件，不复制改写）。
  - 请求：全部 783 项，表达式逐字取自 `serial_driver.py` 第 485–489 行，顺序与回执一致。
  - 启动闸：沿用草案 `start_gate`。EXCEPTION_IN_NATIVE_LOG 项只有同时满足以下三条才不再阻断：在 `R14_R2_MAPPING_14.json` 中为 MAPPED；绑定的 `R14R2_RULING.md` 存在且 SHA 相符；A2 的 L 核验通过。UNVERIFIED / NOT_MAPPED / UNEXPLAINED → 不启动。
  - 残留绑定：沿用草案 `residual_problems`。RPC `status` 的 dev 行没有树 SHA，树 SHA 必须对残留目录只读实测，并与结算回执记录值分列；账本行 CLOSED_RESIDUAL、token / 字节 / 输出根一致；无进程引用；检查不能运行即视为问题。
  - 输出：沿用草案 `post_rows`，两栏分开记录、可同时成立——
    - `filter`：冻结过滤器 `verdict`，以及由 worker 记录的输入导出的全部原因码（`F_TYPE_NOT_VEHICLE_PEDESTRIAN_CYCLIST`、`F_VALID_RATIO_LT_0_5`、`F_VEHICLE_MOVING_DISTANCE_LT_2M`、`F_NOT_VALID_AT_ANCHOR`）；DROPPED 却导不出原因 → 不确认；
    - `anchor_step`：锚点步有效性与类型条件（来源 `sdc_filter_input`，summary type）；`track_infos.object_type` 未被记录的限制照原样登记。
  - 只有 `EGO_DROPPED` + id 相符 + 一致，才记为 FILTER_CONFIRMED；无结果行 → 783 项全阻断；769 项不默认已确认。汇总只给计数与逐项表，不写「缺失已接受」「dev 通过」之类结论。
- **A2 L1/L2 核验脚本**（只读；供阶段 B 预检运行；闭合 CL84 的限制 L1、L2，并复核 L4）：
  - 对服务器 `unitraj_root` 下 `common_utils.py`、`types.py`、`utils/__init__.py`、`utils/visualization.py` 计算 SHA，与本地同一上游提交 dea7c744 的 LF 副本比对；期望值在本阶段从本地副本算出，写进配置。对 `autobot_dataset.py` 复核绑定 SHA 620f04d3…。
  - 在 v4 代码目录、`unitraj_root`、worker 所用解释器的 site-packages 中，按字节检索精确文本 `Warning: object type in data is not a selected type for scene_id=`。期望命中集合取自 `R14_R2_PROOF.json` 的 `print_site_scan`：已执行代码中只有 `base_dataset_provenance.py` 第 671 行；其余命中必须是证明中已判定为不执行的文件。出现期望外命中 → L 核验失败。
  - 输出 `L_CHECK.json`。任一项不符 → 失败，阶段 B 不启动确认外壳，停下报告；此时按 CL84 敏感性，11 项转回 UNVERIFIED。L3（C 层输出不进 native.log）与 L5（只给含义、不给类型值）只登记，不在此核验。
- **A3 测试**：
  - 草案原有 7 组照旧通过。
  - 新增：真实 `R14_R2_MAPPING_14.json` + 裁定夹具 → 启动闸 0 问题；无裁定文件或裁定 SHA 不符 → 14 个问题；L 核验失败 → 不启动；L 核验脚本对夹具目录，期望外命中、SHA 不符、文件缺失各判失败；工具源码不含任何账本写接口调用（静态检查）；登记簿记录的 `effect` 恒为 `DIAGNOSTIC_ONLY_NO_ACCEPTANCE`；HANDOFF null 绑定判失败。
  - 若本地有真实场景副本与可用依赖，在 WSL 中用真实 supervisor 外壳对 2–3 个场景跑通 worker；做不到就标「未做」并说明原因（此时阶段 B 是 worker 首次真实运行，按 §0.5 处理）。
- **A4 部署集**：目标代码目录 `P/code/task_CL85_dev_confirm/`；`PAYLOAD_MANIFEST_CL85.json`（全部文件完整 SHA）；配置（绑定 `R14_R2_MAPPING_14.json`、`R14R2_RULING.md`、L 核验期望值、HANDOFF、回执的 SHA）。
- **A5 交付** `cl85_dev_confirm\STAGE_A_REPORT.md`：文件与 SHA、相对草案的 diff、测试结果、未决项；交付后停。

## 阶段 B：服务器部署与运行（凭阶段 B 粘贴行）
- **B1 部署前只读检查**：`nvidia-smi`；无 `serial_driver`、C-2 或其他本项目写入进程；RPC `status` 无 ACTIVE 预占，dev-v1 行 CLOSED_RESIDUAL 且 token / 字节 / 输出根一致，旧 HELD 973eb53b… 仍在；目标代码目录与控制目录 `dev_confirm/` 都不存在（存在即停，不覆盖）。
- **B2 部署**：只传部署集与配置；远端逐文件核 `PAYLOAD_MANIFEST_CL85.json` 的完整 SHA，不符即停。
- **B3 预检**：残留目录只读实测树 SHA = c9257f7b…；无进程引用；运行 A2 的 L 核验，全部 PASS 才继续。
- **B4 运行**：确认外壳对 783 项；写域只有控制目录；产物只读；记录耗时、memory.peak、退出码。
- **B5 收尾与交付**：残留树 SHA 复测不变；RPC `status` 的 dev-v1 行不变；写本机诊断登记簿。交付 `cl85_dev_confirm\STAGE_B_REPORT.md`：确认计数（FILTER_CONFIRMED 与各类 NOT_CONFIRMED）、原因码分布、filter × anchor_step 交叉表、全部不确认项清单、L 核验原文、证据边界、提示与附言与实际部署文件的绑定关系；交付后停。
- **B6 失败处理**：任一预检不符、L 核验失败、外壳或 worker 非预期退出、输出缺字段 → 停止，保存现场，报告；不改代码，不重试，不扩大写域。

## 不在本任务内
dev 缺失接受；dev-v1 残留验收；A5（补充产物或总体修订）；R14-r2 之外的规则修改；C-2；任何训练。
