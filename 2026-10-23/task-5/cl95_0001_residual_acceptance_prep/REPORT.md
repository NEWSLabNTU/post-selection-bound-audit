# CL v0.95 报告：第 0001 批残留验收路线的本地可行性准备

执行日期 2026-10-31。依据：批准附言（0495dc0f…，六点全部适用）优先，附言未改动的部分按提示（cd82f751…）。

## 0. 结论

**原样路径可行（待服务器步骤）。** 含义仅是：本地审查未发现结构性阻点，待服务器条件与验收结果，**不等于产物已合格**。

- 条件闭合表 24 行 + 补充 13 行，没有「不满足」，未触发提示 §0 的停止条件（不需要改驱动、验证器、检查器、规则版本，也不需要放宽判据）。
- S、H、D、字段差异、VERIFY 结果都还不存在，只有实际运行才能得出；它们仍可能使验收被拒。
- **全程未连接服务器。** 未调用 `accept_residual`、ACCEPT_EXPECT、ACCEPT_VERIFY。残留、驱动、验证器、判据、既有配置未改；没有制作可直接运行的远端脚本；配置未部署。

## 1. 依据（闭合表每行的来源见可行性文档）

三份批准文件的 SHA 开工前已核，全部相符。输入清单先于其他产物生成：`INPUT_INVENTORY.md`，本机 62 项，不符 0，首次登记 9；还列了 7 项只在服务器上的记载值。结束时重算，62 项 SHA 不变（`evidence\inventory_before.json`、`inventory_after.json`）。

## 2. 六点的落实

| 点 | 落实 | 位置 |
|---|---|---|
| 1 配置 | 保留 0008，仅新增 0001，字节级插入。结构差异只有 `$.acceptance[1]`（added）；前后字节相同，无格式变化；`batch_id` 不重复；原件未动 | `SERIAL_CONFIG_C2R_v4_1_ACCEPT_0001_DRAFT.json`（109,657 B，629c3473…）、`DIFF_config_0dc9a652_to_ACCEPT_0001_DRAFT.diff`、`CONFIG_DRAFT_STRUCTURAL_COMPARE.json` |
| 2 `25a1e50d…` | 只写「已核为 SHA 绑定历史 close_held 回执中记录的树值」，作草稿候选；不写成当前树实测值或已批准的生产期望值 | 可行性文档 §2 |
| 3 v4.1 入口前绑定 | 11 个 `code_files` + `common_utils.py` + `cross_stage_ledger.py` + 实际部署报告，都有完整路径与 SHA；DRAFT 清单只作登记来源 | `INPUT_INVENTORY.md` §D、§E、§F |
| 4 夹具 | 未调用 `accept_residual`；`load_config` 在本地路径下运行且通过；输出只在 cl95，未在源码旁生成字节码 | `FIXTURE_RESULTS.md`（45/45） |
| 5 先例 | 两版 `accept_residual` 函数体相同；schema、`load_config`、`check_code`、版本记录不同，已列；814 s 写明是整次入口运行总时长，各段另列，不用于预测 | 可行性文档 §6、§7 |
| 6 未来写入 | 列齐（含失败情形）；ACCEPTANCE 只在 PASS 后才有；本地登记簿单列为 runner 操作；部署、写入与预算、验收、本地登记都留给后续审批 | `SERVER_PLAN_ACCEPT_0001.md` §1、§4、§5 |

## 3. 这次核出的、前序文件没写明或需要留意的事

1. **提示所写的本地副本目录里，`serial_driver.py` 是 v4（567968a6…），不是 v4.1。** 其他 10 个文件与清单相符。v4.1 本地副本取 `cl83_driver_v4_1`。
2. **代码目录的实际部署报告是 `cl83_3_stage_b\STAGE_B_REPORT.md`（c22a1792…，退出码 5，已写入）。** `cl83_stage_b\STAGE_B_REPORT.md`（01a31cd6…）退出码 3，未写入，不是部署依据。`STAGE_B_DEPLOY_REPORT.md`（cb402d00…）只部署配置，代码目录只读核对。
3. **更正 CL90 表 #12 的写法：** 验收路径不单独判 EXPECT 回执 `status == WORKER_EXIT_0`（那是第 498 行正常路径），第 1556、1562 行判的是 `receipt_clean`，另有 rc 0 与退出证明。
4. **第 0001 批走了先例没走过的分支：** `start_tokens` 进 `expected_set`，以及 `compare=false`。第一项的 schema 和 1,416 锚点身份字段已用本地副本核过，不符数 0（场景内容未读）；第二项只有逻辑夹具，在已查的 cl75、cl81、cl82 报告中未见服务器实跑记录（未全盘搜索）。
5. **ACCEPT_EXPECT 失败后，第 1552 行仍运行 ACCEPT_VERIFY。** 失败情形的写入与时长要按两个外壳算。
6. **`load_config` 不查 `acceptance` 重复 `batch_id`。** 第 1474 行取第一条，所以唯一性靠本次差分核。
7. **B-3 的预检不能照搬：** 它要求控制目录只有配置文件，现在已有运行记录。
8. **草稿的 `status`、`revision` 按附言未改：** 仍是 `DRAFT_NOT_FROZEN`，文本不提 0001 验收。草稿身份靠 SHA。

## 4. 仍未核、不能由本任务得出

- 当前 `tree_state`、当前进程引用、当前账本行、服务器上各文件现状。本表引用的都是 10-30、10-31 的历史读数。
- 现存 `0.h5` 是否等于 `checker_plan.json` 记载的 0f6540fe…；`identities.json` 内容；1,416 个场景的真实读取。
- 真实 Landlock 下的第三层。
- 本批 WRITE 的 -9 原因与 OOM 原因，继续未定。外壳参数不改，这一风险已写入计划，不给概率。
- 阶段 A 既有测试未重跑。

## 5. 待裁定与待批

1. 配置候选（含 `25a1e50d…` 的登记）是否接受：G0。
2. 配置部署、只读预检、一次验收、本地登记：G1–G4，各自另批。
3. G3 启动方式（先例方式或 `launch-accept`）、等待上限、写入预算：G3 批准时定。

## 6. 执行偏差与 cl95 外痕迹

- **cl95 外文件：** 第一次搜索输出过大，Claude Code 把这段 PowerShell 输出存到了会话目录 `C:\Users\12254\.claude\projects\D--Codex-2026-10-18\8a894cce-64de-40b3-9ec9-7299c9ef2418\tool-results\bw3tpcar6.txt`（路径与哈希列表，不含回执或配置内容）。这不是任务产物，属于工具自动行为，未再引用。其他输出、临时文件都在 cl95 内。
- **记忆目录：** 只用来定位 `task-5` 目录（读了两份记忆文件）。绑定值与结论都取自已核文件，没有使用其中的版本。本次也未向记忆目录写入，以遵守「输出只在 cl95 内」。
- **字节码：** 所有 Python 都以 `-B -I` 运行；核对的 cl83、cl76 部署目录、cl75、cl88.1 下 `__pycache__` 运行前后都是 0 个；cl95 内也没有 `.pyc`。
- **回执：** base64 只在内存解码，未落盘。
- **本地 `pickle`：** `dataset_mapping.pkl`（ddd3190c…）在本机只读加载，用于路径推导核对；该文件与配置绑定 SHA 相符。
- **工具修正：** 夹具脚本改过两次（见 `FIXTURE_RESULTS.md` 过程登记），未改任何被测源码。

## 7. 交付清单

`REPORT.md`、`INPUT_INVENTORY.md`、`ACCEPTANCE_FEASIBILITY_0001.md`、`SERVER_PLAN_ACCEPT_0001.md`、`SERIAL_CONFIG_C2R_v4_1_ACCEPT_0001_DRAFT.json`、`DIFF_config_0dc9a652_to_ACCEPT_0001_DRAFT.diff`、`CONFIG_DRAFT_STRUCTURAL_COMPARE.json`、`FIXTURE_RESULTS.md`、`evidence\`、`tools\`、`DELIVERY_MANIFEST.sha256`。

交付后停。

重写后备：两条路线的服务器产物都要成为第 0001 批的登记产物，结果只能取其一；本地准备可并行，服务器运行是否可并行未评估。
