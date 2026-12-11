# CL v0.94 rev2 报告：结构化导入报告 + 精确批准条目表（只本地）

状态：**可审查、可测试的本地实现候选。** 没有连接服务器，没有部署，没有运行 T0 或 T1，也没有填写任何批准条目。D0、T-pack 和正式训练都没有批准。交付后停。

**一句话结论：** 附言第 1–5 项已完成。环境问题现在按六类结构化记录；批准表默认为空，只接受逐项精确条目；Windows 470 个测试通过（4 个跳过，已在 WSL 覆盖），WSL 全部通过，161 个注入故障第一轮全部抓到。范围仍限于替身、夹具和本机进程，不说明服务器环境有没有问题。

## 依据

| 文件 | SHA-256 |
|---|---|
| `APPROVAL_NOTE_CL_v0_94_rev2.md`（用户 16:35 原文） | 3400b4965398a7fa15c3328059c5cb0b7c03de2e2835c1eae64f860be71a6251 |
| `rev1\DELIVERY_MANIFEST_rev1.sha256`（66 项相符） | 19ef8a11dd1c8bd706d3ba2a4fda0094f4c88a93219fd261b66fdf8d9cfaecea |
| `rev1\REPORT_rev1.md` | f1da106b1384cf2d704fe38a81d0b98a6286eebcd23fca448449d730da0d9e81 |

开工前全部核对，相符。

## 1. 对 rev1 报告的更正

`REPORT_rev1.md` §1 写「预计会在服务器首跑时就触发」，并把三项标为「高」把握。**这个判断过强，以用户 16:35 的更正为准：**

- 代码没有直接导入 `metadrive`、`scenarionet`。只有它们实际被传递导入、且加载文件确实位于 purelib 外，才会触发冲突。
- CL92 也不能证明 `lightning_fabric` 的运行时元数据查询必然失败。

所以本轮不预填例外，**也不预定 T1 必须返回 9**。rev1 报告按要求保持不动，此更正优先。rev2 的计划副本已写明：用空表申请 T0＋T1；返回 0 就保留空表推进；因环境问题返回 9 再依据完整读数集中裁定；不强造失败，也不强加第二次 T1。

## 2. 五项的落实

| 项 | 落实 | 位置 |
|---|---|---|
| 1 结构化报告 | 六类：`version_attribute_missing`、`metadata_missing`、`version_conflict`、`outside_purelib`、`outside_unitraj_root`、`early_heavy_import`。每条记 `module`、`raw_path`、`real_path`、`sha256`、`version_attribute`、`metadata_version`，缺的值写明确的 null。旧的文本列表 `conflicts`、`missing` 保留 | `src\entry_env.py` `import_report`、`make_issue` |
| 2 批准表 | 配置字段 `approved_environment_exceptions`，模板值 `[]`。匹配种类、模块、实际路径、SHA；版本类再匹配两个版本字段。拒绝通配符、整类、缺字段、多余字段、非列表。字段缺失直接拒绝，不当作空表。缺证据不放行 | `approved_entry_problem`、`evaluate_environment`；`src\entry_config.py` |
| 2 配置绑定 | 改表会改变配置文件 SHA，也改变 `binding_config_sha256` | 未加入 `BINDING_OUT` |
| 3 不豁免完整性 | 表在 `sha_problems` 之后才读取；启动器和配置 SHA 比对更早。启动器、账本、结算、迁移模块都不读这张表 | `src\train_entry.py` `run_inner` |
| 4 运行判定 | 有未匹配项就退出码 9，不预占、不建根、不训练。报告分列 `raw_issues`、`matched`、`unmatched`、`unused_approved_entries`；未出现的条目只列出，不抵消问题，也不单独导致停止 | 同上，写入 stdout 和 `import_report.environment` |
| 5 范围 | 只改 `entry_env.py`、`entry_config.py`、`train_entry.py`。迁移、结算、账本接口、模型、数据定义和资源参数都字节未变 | `DIFF_cl94_rev1_to_rev2.diff` |

批准表不证明兼容性、可重复性或训练正确性；计划副本里也写了这一句。

## 3. 我作的决定（请审）

1. **「purelib 外」现在同时看加载路径和解析后路径。** rev1 只看加载路径。根内一个指向根外的符号链接，rev1 算在内，现在算在外，因为附言说的是文件「确实位于」purelib 外。这只会多停，不会少停。`unitraj` 根同样处理。
2. **批准表进入恢复绑定。** 后果：父运行和恢复运行的表必须相同，T5、T6 中途改表，恢复会被拒绝。这符合「批准表属于配置绑定的一部分」，但申请时要知道。
3. **条目只认实际路径，路径按字符串精确比较，不做大小写归一。** 按加载路径写的条目不匹配。
4. **一个模块缺两项版本信息记两条问题**，要两个条目。
5. **批准表字段归入 `stage_needed` L**：默认值已定（空表），条目等实测后批。

## 4. 看到但按范围没改

- **SHA 只绑定模块入口文件。** `sha256` 取 `module.__file__`，通常是包的 `__init__.py`。一个 `metadrive` 条目不绑定包内其他文件。要绑定其他文件，用已有的 `bound_import_sha256`。批准条目时请留意这一点。
- **没有 `__file__` 的模块不做位置检查。** 例如命名空间包：版本问题仍会记录（SHA 为 null，无法被批准），但版本信息齐全时不产生任何问题，位置检查被跳过。这是 rev1 已有的行为，我没有新增规则。
- **T1 上完整性错误不带完整报告。** `check_bound_sources` 或 `sha_problems` 不符时，入口退出码 2，stdout 只有拒绝原因，没有导入报告。**这与附言「不值得先花一次服务器机会再补读」有张力：** T1 若因绑定 SHA 不符而停，就读不到环境读数。附言第 3 项要求这类错误按原规则拒绝，所以没有改。若要在拒绝的同时带上报告，改动很小，但需要你批准。
- **早期导入的证据是事后读的。** `early_heavy_import` 的路径和 SHA 取自 import 之后的模块对象，首行只记录了模块名。
- **测试模式仍只在 `--stop-after imports` 处判定**，这是补充 1 允许的。

## 5. 测试结果

输出在 `evidence\`：`local_test_output.txt`、`wsl_output.txt`、`mutation_check.json`。

| 范围 | 结果 |
|---|---|
| Windows，15 个测试模块 | 470 个：466 通过，4 跳过 |
| WSL，`test_ledger_contract`、`test_ledger_migration`、`test_settle_held` | 106 个通过 |
| WSL，`wsl_launcher_check.py`、`wsl_landlock_sentinel.py` | 9 项、8 个通过 |
| WSL，新增 `wsl_env_issue_check.py` | 6 项通过：真实符号链接算在根外，两个路径都记录，条目只按实际路径匹配 |
| 变异 `mutation_check.py`（在 rev2 上全量跑） | 161 个，第一轮全部抓到 |

4 个跳过：3 个需要真实 `/proc` 或符号链接，rev1 已有，在 WSL 跑过。第 4 个 `test_link_leading_out_of_the_root_is_outside` 在 `test_env_approvals.py` 里，该文件依赖 numpy，WSL 跑不了；同样内容由 `wsl_env_issue_check.py` 和不依赖平台的 `test_link_rule_on_any_platform` 覆盖。

**`test_env_approvals.py` 的 50 个测试只在 Windows 跑。** 其余变化：`test_launcher_spec.py` 的环境停止测试改为结构化断言；`mutation_check.py` 换掉 3 个已不适用的 rev1 注入项，新增 27 项。

**反例覆盖：** 空表（六类各一）；正确匹配（六类各一）；种类、模块、路径、SHA、版本属性、元数据版本各自不符；空版本值也要相符；缺路径或缺 SHA 不放行（即便条目也写空）；部分匹配仍停；未出现的条目不抵消；通用绕过（`all`、`{"conflicts": "ignore"}`、`*`、缺字段、多余字段、相对路径、短 SHA）；已绑定文件不符、读不到、已绑定源文件不符、启动器不符、配置 SHA 不符，都不能靠表绕过；改表改变配置和绑定 SHA。

**真实进程走查：** `test_real_process_stops_then_passes_only_on_exact_entries` 用未打补丁的代码，经启动器在独立进程运行。替身环境产生真实差异：空表退出 9；按报告逐字写全条目退出 0，原始问题仍在；少一条退出 9。这是本机替身的结果，**不代表服务器的问题清单**。

**未覆盖：** 真实 Lightning、H5、GPU；服务器上的真实问题清单；任何条目是否该批。

## 6. 边界核对

- rev1 的 66 项按清单复核全部相符，清单和报告 SHA 未变；更早的交付也未改。
- 全部产出在 `rev2\`，无 `__pycache__`。
- 交付：`src\`、`tests\`、`RUN_CONFIG_TEMPLATE_v2.json`（60 个字段，新增的批准表字段值为 `[]`）、`SERVER_TEST_PLAN_CL94_v2.md`、`LEDGER_ADAPTATION_PLAN_A.md`（未改）、`RULING_MECHANISM_TEST.md`、`TEST_MAPPING.md`、`DIFF_cl94_rev1_to_rev2.diff`、`evidence\`、`DELIVERY_MANIFEST_rev2.sha256`。
