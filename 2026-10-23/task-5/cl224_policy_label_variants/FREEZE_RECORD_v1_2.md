# 策略流程代码冻结记录 v1.2（2026-11-16，UTC+08:00）

- 状态：**冻结**。用户 2026-11-16 12:16 同意（`T5\cl225_nonego_feasibility\RULINGS_2026-11-16_1216_three_items.md`，03876f813ff896f452e479449d381eb560e2435677666fed730341a57f61a598）。正文与候选（`FREEZE_RECORD_v1_2_CANDIDATE.md`，8dd3f1f990b81004070fdcb74b817921b717a94ba3b5bff54cdae8118ec1943a）相同，只改了标题、本条与下一条中补充说明 04 的引用。与补充说明 04 冻结版一起推送外部时间戳，两者都完成外部时间戳之后才可解锁真实标签；此后真实运行用本记录绑定的代码。v1.1（`FREEZE_RECORD_v1_1.md`，034288e07da7fab50b8ea2c8dd3da483aae05918a3071b88902da93adbade3b5）保留为历史版本。
- 依据：策略阶段登记 v1.0（3e59ed99…5a8945de）、补充说明 01–03、**补充说明 04 冻结版 v1.0**（`T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md`，68e134b9880cf4da4bcd5ef12dd8fd5c95231022673e5e39feb64009de5493bc；正文同草稿 v0.2，2373ca9fe56c43f329d3f2a5169ace7c7dde697a95748411e477b3ef9d2167a6）；用户 2026-11-16 08:51 裁定（4ff820e1907c219a3a9ec2a01ee9e034e1af5cb04a06313af7162245940e8970）；CL226 复审（fcc91457e857d61e1f8a76a47725e17b7ba1e7deb54b0094560f83b5c73cddac）。
- 实现与测试：`REPORT_CL224.md`（SHA 见 `SHA256SUMS_CL224.txt`），含末尾"补充 01"一节（T9）。补充 01 派发：`PROMPT_CL224_SUPPLEMENT_01_T9.md`（7348f8957fa63a54ecca9b645cf7ae491ece279cb4e5309157ef167d112231c0）。
- **补充 01 的改动**：只改了 `tests/test_cl224.py`（加 T9），重新打包部署 tar。流程代码一个字节都没改（逐一列在下表）。上一版候选的 tar ecd3bce6969b7a62bb4e7c170447cfea293f09d16bc3aaf885df884d257101ea 作废，存档为 `remote/deploy_v1_2_cl224_CL224_original.tar`。
- 冻结时点要求：任何真实 dev 标签连接到 v1.2 之前。

## 冻结的代码

- 部署 tar：`T5\cl224_policy_label_variants\remote\deploy_v1_2_cl224.tar`，SHA-256 **`5075597417c46b1e90dd969008ca155c8fdfc4eb6d925afd9012b734ad9f77bc`**，28 个文件。打包方法与 v1.1 相同（`build_tar.py`：排序、mtime 0、uid/gid 0、0644）。用同一方法重新打包 v1.1 源码，得到的正是 74975313…。241 上的目录：`/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code/`（#262 部署时核对过 tar 的 SHA；与 CL224 部署的 `code/` 逐个 `cmp` 了 `cl162/` 和 `inputs/` 下的文件，没有任何不同）。
- 与 v1.1（74975313f94ebdccc0180105383a19b1dd42adf2e836d6c3003dca616f8f3936）的差异：v1.1 的 26 个文件中 24 个逐字节相同；改 2 个，增 2 个。

| 文件 | v1.1 | v1.2 |
|---|---|---|
| `cl162/core.py` | 44d0ecd497666e39da15241f794acdd37fc676ac73e54ea621d8b1ce041e1eca | 933547dfeb81e5cd035ca8416772cae0f255fd37bece3e6b106a4d9cad1b6a60 |
| `cl162/run_pipeline.py` | bc484b3428fb06ebc5ad9892389b04c8a4c5cb73243aac11463794a09d2d9159 | 421fc9a43e2658855bbfb7191db5412120a56a1cbde82f604fc672d8b2f22a8e |
| `cl162/label_variants.py` | — | 6ad40be281fd4e432b5251e2b6edaf05030a57e0e0910e50d3fd3085e9b72d91 |
| `tests/test_cl224.py` | — | **20efbf96618a20f0359b73702697eba5cd2739341227ed9d995df3845484e0d3**（补充 01 加了 T9；CL224 交付时为 08ef956e…） |
| `cl162/compare.py`（未改） | f35703fafdf094463ec7383b2ee31995ecb3eff3d82dce6aa865a9bd6594bbac | 同 |
| `cl162/features_v1.py`（未改） | aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5 | 同 |
| `cl162/probe.py`（未改） | 614341e4ef7bfb99febd268c525863bc20049c760c672cc4cac28f27389e92aa | 同 |
| `cl162/__init__.py`（未改） | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 | 同 |
| `cl162/labels.py`（未改） | 8aaa2dfda3d182893436c723b9e345fd3f47d3e5b37fcc00920267e2732cae22 | 同 |
| `cl162/report.py`（未改） | 96f859966533474638c144a3a2a90a2e8dcce50582d58d50c41f5d889c70c2fa | 同 |
| `inputs/stat_inference.py`（未改） | f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df | 同 |

- 流程代码三个文件（`core.py` 933547df…、`run_pipeline.py` 421fc9a4…、`label_variants.py` 6ad40be2…）在补充 01 前后 SHA 相同：本机和 241 的 `supp01/logs/v12_supp01_sha256.txt` 都可核对。
- 补丁：`DIFF_v1_1_to_v1_2.patch`（1,085 行，8aba83bf0b1654ba5743e6b277441f52374096a9bb452cc61bff551ff177779b；比 CL224 版多的只是 T9 的测试代码，CL224 版存档为 `remote/DIFF_v1_1_to_v1_2_CL224_original.patch`）。打到 v1.1 tar 解包目录上，结果与 v1.2 全树逐文件相同。逐文件 SHA 对照：`FILE_SHA_v1_1_vs_v1_2.txt`。

## v1.2 相对 v1.1 的行为

- `--label-variant own`（默认）：执行的语句与 v1.1 相同，输出逐字节相同（T1：夹具 75 个文件；241 planted 合成表 75 个文件，SHA 清单 b16ef132…，`MANIFEST.json` 5f8f0852…，都与 v1.1 一致）。
- `--label-variant additive|loso_mean --diag-out DIR`：主流程照旧写入 `--out`，与 `own` 逐字节相同；另外在 `DIR` 里运行 G_direct 的标签变体诊断（`G_direct_V_add` ／ `G_direct_V_loso`），只跑五个外折的嵌套程序。
- 读表入口（`labels.py`）、解锁规则、`--delta` 默认值都没变。

## 补充说明 04 v0.2 第 6 节逐条：实现位置与合成标签验证证据

行号指 v1.2 文件。

| 第 6 节条目（对应第 1–4 节） | 实现位置 | 证据（`tests/test_cl224.py`，本机与 241 都通过；另有 241 planted 运行） |
|---|---|---|
| 变换只在训练标签路径（§1 第 2 段，§2） | `core.py:439–457` `TrainTable`：`own` 下 `y = lab['D'][s,0,rows]`，变体下 `y = variant_target(...)`，行和权重不变；`core.py:474–501` `train` 只是把变体传给训练表，÷100、FP32 未改；`core.py:719` `variant_target`（V-add 闭式、L_w = 1 复制、V-loso 取 (a+b)/2，float64）。评分函数 `candidate_table`（615）、`window_values`（266）、`components`（278）、`report.py` 都没改，也不接收变体参数 | T2（V-add 与闭式解／独立 `lstsq` 最大差 ≤ 8.5e-14，L_w = 1 完全相等）；T3 `test_average_of_other_two`（逐动作严格相等）；T5（评分调用拿到的都是原始 `lab` 对象，25 次拟合都用变体目标） |
| 外／内折标签隔离（§3） | 沿用 v1.1 `nested` 的折划分（`core.py:654` 起）：内层 fit_days = 训练天 − 折 b，外层 = 全部 − 折 a；`variant_target` 只读本次拟合训练窗口的标签 | T4：(a) 改外层留出折（三个系统）不影响该外折的拟合、选择、动作；(b) 改训练天上的非目标标签会改变 V-loso 拟合；(c) 改内层折 b 上的非目标标签不影响该内层拟合 |
| 目标系统真实收益用于候选评分（§1、§3） | `core.py:696` `candidate_table(dev, lab, si, ...)` 用原始 `lab` 的目标系统；`core.py:697` 独立选 T*、τ*；`core.py:698–700` 外层只拟合到该 T* | T5：内层候选 U、外折 U／Del／F 按原始标签独立重算，完全相等；只改非目标系统，评分收益不变 |
| 随机流按拟合重建（§2 "随机性"） | `core.py:487` 每次拟合 `stream_seeds(derived_seed(sysv, a, b))`，与 v1.1 相同，不加变体编号 | T8 `test_T8_sampling_indices_shared`：own、V-add、V-loso 在 25 次拟合、181 个公共更新步中抽样索引逐步相同；`test_T8_determinism`：同一变体两次运行逐字节相同 |
| 诊断不产出最终模型、不覆盖主策略标识（§1 第 3–4 段） | `run_pipeline.py:284–302`：主 `MANIFEST.json` 写完之后才调用诊断，输出到独立的 `--diag-out`（`run_pipeline.py:93–96` 参数约束）；`label_variants.py:138` `run_diagnostic` 只调用 `nested(..., variant=...)`，不调用 `final_policy`；`core.py:669、704` 变体下不生成 forced、E-sel | T6（夹具与 241 planted）：主 `--out` 与 `own` 逐字节相同；诊断目录 11 个文件，没有 `final/`、权重、标准化文件、forced、Esel，也没有 theta*／positive_control／B_star／E_sel／E_prox／migration 键；75 次拟合中没有 a′ = 5 的最终拟合 |
| 形状、动作绑定、切片、有限性检查失败即停止（§2 V-loso） | `core.py:756` `variant_binding_check`，在任何拟合前调用（`run_pipeline.py:122`，`label_variants.py:142`）；`core.py:39` `VariantRefused` 让运行停止，不记作拟合失败 | T3 `test_shuffled_binding_stops`（打乱系统动作绑定／切片顺序错位／特征行 (o, i) 调换／第一维为 4，都停止）；`test_pipeline_stops_on_bad_system_order`（在任何拟合前停止，诊断目录为空）。合成表的检测范围有限，见 REPORT_CL224 §1.3 第 2 条 |
| 报告清单与配对差、不可用带（§4） | `label_variants.py:47` `system_block`（U、Del、F 带；出手率两种口径点值；配对差只针对 U，`day_series` 显式保存；T*、τ* 摘要；Δ 位置）；`label_variants.py:76` `build_report`（三系统：U、Del、F 用 `Reporter.average` 的日平均序列带；配对差先逐日平均再一次重抽；缺系统记 NA）；`label_variants.py:123` CSV。带一律经 `Reporter.band` 调用冻结的 `stat_inference.py` | T7 `test_T7_report`（序列逐日正确；三系统带等于对平均序列直接算带；全零差时带不可用并给出原因，没有 [0, 0]）；`test_T7_fit_failure_is_NA`（失败保留，三系统记 NA，rc = 1，主输出不变）；T6 中报告键集合为固定清单 |
| 变体运行只跑 G_direct（补充 01） | 不改代码：`run_pipeline.py` 原有的 `--policies` 参数；主 G_direct 结果直接交给诊断（`run_pipeline.py:288–289`） | T9（本机与 241）：`--policies G_direct` 时 rc = 0；`--diag-out` 11 个文件与完整模式逐字节相同；主 G_direct 的 `actions/G_direct_s*.csv` 和 `selection/G_direct_s*.json` 共 6 个文件，与完整模式和 own 完整运行都逐字节相同 |
| 关闭变体时逐字节相同（§1 第 4 段） | 新参数默认 `'own'`，新分支只在非 `own` 时进入；主 `CONFIG.json` 不加键 | T1（夹具与 241 planted；被排除的键：无） |

## 真实运行的前提与必须遵守的事项

1. 补充说明 04 冻结；本记录冻结；两者推送外部时间戳。之后才解锁真实标签。
2. v1.1 冻结记录第 2–5 条继续有效：Δ 固定为数值，**运行时显式传 `--delta 3.1852250056378315`**，事后核对 `delta_source` 不是 `synthetic`（主 `CONFIG.json` 和诊断 `CONFIG.json` 都记有）；解锁文件由审查方或用户签发；`--clip none`、`--band-scope listed`、`--band-strata dev` 不变。
3. **运行方式（用户选择，补充 01）**：
   - 主结果只取 `--label-variant own` 的完整运行（不限策略）。
   - V-add、V-loso 各运行一次：`--label-variant additive`（或 `loso_mean`）`--policies G_direct --diag-out <新目录>`，其余参数与 own 运行相同（同一份 `--delta 3.1852250056378315`、同一张表、同一个解锁文件、同一平台和线程数）。
   - 每次变体运行结束后，核对其 `--out` 中 `actions/G_direct_s{20261006,20261007,20261008}.csv` 与 `selection/G_direct_s{…}.json` 共 6 个文件，与 own 运行的对应文件逐字节相同。**不同就停**，报告，不在几份结果之间选择。
   - 变体运行 `--out` 里的其余文件（含 G_direct 的 `final/`、`report_P7.json`、`report_P8.json`）不作为任何结果使用；诊断结果只取 `--diag-out`。
4. 诊断结果只按补充说明 04 第 4 节报告，按第 5 节解释；不进入 θ、阳性对照、B*、主 E-sel、主强制出手诊断和主迁移表。
