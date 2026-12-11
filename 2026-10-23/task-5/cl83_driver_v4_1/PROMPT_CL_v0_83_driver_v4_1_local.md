# 执行任务 CL v0.83：串行驱动 v4.1（C-2 续跑例外）本地实现与测试（只本地；不连服务器、不部署、不启动）

状态：DRAFT_FOR_REVIEW。依据：`CL81_REPORT.md`（d28b627f…）P2 与待裁定 #10–#13；`cl81_c2_resume\SERIAL_CONFIG_C2_DRAFT.json`（3dd2951a…）；v4 代码集（PAYLOAD_MANIFEST 2afe0f9f…；`serial_driver.py` 567968a6…）；用户 10/29 11:14 裁定（方案 1，须承认其为新增续跑例外）。

## 0. 定性（写进代码注释、配置 schema 与报告）
- v4.1 **新增一条续跑例外**：允许在一个未获验收的前序 dev 批次（dev-v1，账本 CLOSED_RESIDUAL）之后继续构建独立的训练批次。理由是把待裁定的 dev 残留隔离保留、不让它阻断独立训练批的构建；**不是**把 CLOSED_RESIDUAL 当作另一种 ACCEPTED，也不改变 dev-v1 的验收状态。
- 例外只适用于本次 dev-v1，由配置显式绑定：`batch_id`、`token`（9e73a61c…）、`output_root`、残留树 SHA（c9257f7b…）、失败回执 SHA（49df3b1b…）、结算（close_held）回执、用户裁定记录（文件 + SHA）。不泛化为「任意 CLOSED_RESIDUAL 都可续跑」。
- 其他前序批仍按原规则核验（COMMITTED / ACCEPTED）；任何其他失败状态的前序批仍拒绝。
- dev-v1 残留与旧 HELD 973eb53b… 继续计费；A5 与训练冻结门仍未完成——v4.1 不触碰这些。

## 1. 实现（新目录 `cl83_driver_v4_1\`；不改 `cl75_driver_v4\` 任何文件）
- 从 v4 代码集复制后修改，只改必要处：
  - `load_config`：起点不再写死为第 9 批，改为由配置 `resume.start` 给出，并校验其属于登记顺序；
  - 前序核验：对执行列表之前的每一批，状态为 COMMITTED / ACCEPTED 通过；否则仅当该批在 `resume.stopped_pending_ruling` 中被显式列出、且 RPC `status` 读到的 `state == CLOSED_RESIDUAL`、`token`、`output_root`、残留 `tree_state_sha256` 与配置绑定值**全部一致**时通过；任一不一致、状态已变、未列出、列出但账本无此条 → 拒绝启动（START_REFUSED，写明原因）；
  - **区分「完整登记顺序」与「本次执行列表」**：配置保留原 `sequence`（登记顺序，不改），新增 `execution_list`，v4.1 严格只执行 `execution_list`（2 → 3 → 4 → 5 → 1），不自动进入 dev，不对 dev 做任何 RPC 之外的操作；执行列表须是登记顺序的子序列且不含 `stopped_pending_ruling` 中的批次，否则拒绝；
  - `schema` 改为 `cl75-serial-config-v4.1`；旧 schema 的配置被 v4.1 拒绝，v4.1 配置被 v4 拒绝（各一例测试）；
  - 其余（预占公式、外壳参数、writer、checker、provenance、supervisor、四闸）**一字不改**；给出相对 v4 的 diff 全文与行号。
- `common_utils.py` 绑定（待裁定 #9）：核实际导入路径与依赖关系（哪些部署件 `import common_utils`；补证工具 fa3c6266、确认外壳草案是否也调用），把它加入 `code_sha256` 绑定与 PAYLOAD 清单；本地 SHA（上游 LF f26f3866…）不能证明远端实际使用的是它——远端核验列入 C-2 预检项，不重跑已完成批次。
- C-2 配置：从 3dd2951a… 派生 v4.1 配置（schema、`execution_list`、例外绑定字段、`code_sha256` 含 v4.1 驱动与 `common_utils.py`），给出逐键对照与新 SHA；状态 DRAFT_NOT_FROZEN。

## 2. 测试（本地 + WSL 真实驱动；全部必须通过）
- 正例：绑定一致 → 通过前序核验，执行列表 2→3→4→5→1 按序进入第 2 批的预占（在夹具账本上），不触碰 dev。
- 反例（各自拒绝并写明原因）：错 token；错 output_root；错残留树 SHA；账本状态非 CLOSED_RESIDUAL（如已变 ACCEPTED / HELD / 不存在）；配置未列出例外但账本有 CLOSED_RESIDUAL；列出了例外但缺任一绑定字段；执行列表遗漏一批 / 重复一批 / 含 dev / 含非登记批；起点或终点越界；另一前序批为其他失败状态（如 FAILED_HELD_CLOSED 非例外批）仍被拒绝；旧 schema 配置；`sequence` 被改动。
- 回归：`cl75_driver_v4\stage_c\test_decide_c.py` 等原测试在 v4.1 上原样通过；WSL 真实驱动演练（沿 `cl81_c2_resume\tests\rehearse_c2_wsl.py` 改）：v4.1 + v4.1 配置在夹具账本上通过 `load_config` 与 `start_problems`，账本只收 `status`。
- 四闸仍为快照演练（09:07:41 账本快照），结论只写「快照演练 / 夹具测试通过」，实时项待服务器预检。

## 3. 交付
`cl83_driver_v4_1\STAGE_A_REPORT_v4_1.md`：diff 全文、新文件 SHA（驱动、配置、PAYLOAD 清单草案）、测试结果（含全部反例）、`common_utils.py` 导入关系核查、例外定性原文、未决项（待裁定）、C-2 预检项清单（含远端 `common_utils.py` 核验）；交付后停。部署（阶段 B）、预检（R3）、启动（阶段 C）各自另批。
