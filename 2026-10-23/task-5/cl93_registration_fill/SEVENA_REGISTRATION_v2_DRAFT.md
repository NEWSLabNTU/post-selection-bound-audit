# 7a 逐窗 N / L / A 登记 v2（C1–C3；可签版草稿；DRAFT_NOT_FROZEN）

状态：**DRAFT_NOT_FROZEN**。"可签版"只表示供审阅，不表示门已通过（CL v0.86 批准附言第 14 行）。属协议 V1.2 第 290 行第 4 条第 1 道门的计数部分；协议第 181 行原文"只对获批train/development数据登记逐窗N、L=max(N−K,0)、A=K×L、有效recording/day及分位数。confirmation仍关闭。"。本记录只登记定义、枚举单位、工具与本地测试；**服务器扫描未执行**（提示 P3 第 48 行：本任务不执行）。CL v0.93 从 v1 派生：只改状态栏与来源栏，追加「来源」小节和逐行变更清单；v1 原件不动；裁定日期取实际日期，不倒签；批准项仍全部未勾选。

## 0. 依据

| 文件 | SHA-256 | 用到的位置 |
|---|---|---|
| `cl68_training_gates\REGISTRATION_DRAFT_v0_68_1.md` | `4f13fa5c359b94b1edb22266d1567b21f54bb783c392d1e07a23603e755bdbcc` | §C 第 76–107 行 |
| `cl77_training_approval\INTERFACE_ALIGNMENT_v0_79_1_DRAFT.md` | `cdf34063614d79f62e654c4b28653f359d788965533f722a9a4e9b6bbfde44a6` | §6 第 42–47 行 |
| `pretraining_readiness_2026-10-21\SEVENA_INPUT_CONTRACT.md` | `f0c3ff2617fd555c3dad37ff41497c403bc556375eb3b90b523e5bbbb5b0981f` | 第 9–32 行 |
| `pretraining_readiness_2026-10-21\code\seven_a_tools.py` | `b895a37136231f4ad37d57b1e810c4b6e902b51b6964ef87e49c6ca9fa382d40` | 第 19、65、128–144 行 |
| `pretraining_readiness_2026-10-21\window_manifest_template.csv` | `f4f7f0f5662554885ea0fca15c60e24f344c34bf5e6dad0758b9becc4bbb1bd1` | 表头 |
| `cl80_local_prep\CL80_REPORT.md` | `bbad3f76235f57003a5b6ae843d0761da69cf5fa8e3b6885fb1ce0980613ecfb` | §5 第 197–252 行；#21–#23 第 280–282 行 |
| `cl80_local_prep\cl78_window_counts.py`（v1，未改） | `affe4af46e2c44640578907a873f76b183d6ae70d964adb17e19ff8a6b739b01` | — |

## C1. 定义（v0.68.1 第 78–80 行原文）

> - 沿用 `SEVENA_INPUT_CONTRACT.md`（SHA f0c3ff26…）：N = A3 的候选池大小；L = max(N−K, 0)；A = K×L。
> - K：AutoBot 14、Wayformer 31。

契约原文：第 16 行 `N` = "原生 Top-K 截断之前、历史至少一帧有效的非目标候选数"；第 22–24 行"Wayformer `K=31`，AutoBot `K=14`。""`L=max(N-K,0)`；不合格窗口强制 `L=A=0`。""`A=K×L`，`N<=K` 时无合法 swap。"；`seven_a_tools.py` 第 19 行 `MODEL_K = {"wayformer": 31, "autobot": 14}`、第 65 行 `outside = max(n - k, 0) if eligible else 0`。

源码核对（CL80_REPORT 第 199–208 行）：按 `base_dataset.py`（c190bd89）第 600–624 行，登记定义与源码**一致**；N = 历史窗内有效对象数 − 1；同场景各目标 N 相同；当前帧无效的候选保留并单独计数。

## C2. 枚举单位与 S 的来源（v0.68.1 第 82–104 行原文）

> 窗口与 S 的来源
> - 窗口 = S 中的应有目标（冻结锚点内）。每个窗口标记 H 是否覆盖。
> - S 的取用规则：
>   - 第 8–20、2–5、1 批：取各批产物 `expected_set.json`（绑定 SHA）。这是各批完成后的取用规则，不是这些文件已全部生成的陈述。
>   - 第 6、7 批：取 CL v0.76.2 的 `expected_set.json`。
>
> dev 的两个候选总体
> - dev 对两个候选总体都枚举，并分别汇总：
>   - (a) H5 内 ego；
>   - (b) 全部评分资格 ego，含 FILTER_CONFIRMED 缺失者。
> - 不等 A5 裁定。
>
> N 的计算
> - 候选池 = 历史窗（21 帧含锚点）内至少一帧有效的非目标对象。
> - 审查方推断：同一场景内各目标的 N 相同，等于历史有效对象数 − 1。执行方按 `base_dataset.py` 第 600–624 行核对后登记。
> - L = max(N − K, 0)，A = K × L。
>
> 汇总、窗口清单与执行条件
> - 汇总用 `seven_a_tools.py`（b895a371…），写入 `window_manifest`（模板 f4f7f0f5…）。
> - 只读，不经 preprocess，不改任何场景文件。
> - 服务器扫描在阶段 C 退出后进行，另批。

### C2.1 各批 S 的来源现状（本地已知部分）

| 批 | S 来源 | SHA-256 | 状态 |
|---|---|---|---|
| 第 6 批 r2 | CL v0.76.2 阶段 B 收回的 `expected_set.json` | `50fb893878793ae327f5d6a54d0660e844fb1ba754463dbc591d1f43bf3f43f4` | 已知（`cl81_b0_supplement\STAGE_B_REPORT.md` 第 307、751 行；本地副本在该目录证据区，本任务未读） |
| 第 7 批 | 同上 | `49797108e4bec221662fba3c54e68b493e93273dc46ca6a71dbd0892ad88d74a` | 已知（同报告第 549、746 行） |
| 第 8 批 | 规则写"取各批产物 `expected_set.json`"；第 8 批由 v3 驱动写出，产物目录无 EXPECT 产物，唯一的 S 是 B-3 验收控制目录中的 `expected_set.json` | `28c539f09a57f9365d3bb68955101edb28d14e704ff17ee1cffbaebb55b680ca`（`cl74_contract_revision\ACCEPTANCE_LEDGER.jsonl` 第 1 行字段 `expected_set_sha256`；`cl75_driver_v4\stage_b3\STAGE_B3_REPORT.md` 第 264 行） | 来源规则原文已核（用户 2026-10-30 13:57，1357 第 26 行）：取正式 ACCEPTANCE 记录中 `expected_set_sha256` 绑定的 ACCEPT_EXPECT `expected_set.json`，同时核 token、产物身份、规则版本和接受结果，按内容 SHA 定位。这些核对未做；左栏 SHA 取自本机账本行，与服务器 ACCEPTANCE 的逐字段对应未比对（CL86_REPORT 第 165 行）。与 C2 规则字面的关系：C-13 |
| 第 9–20 批 | 各批产物目录 `expected_set.json` | **未找到**（本地依据文件无此 SHA；在服务器产物与回执中） | 扫描时从回执核出并绑定 |
| 第 2–5、1 批 | 同上 | 待 C-2 回执 | 文件在 C-2 完成后才可能存在 |
| dev (a) H5 内 ego | H 身份集取自 CL82 R1 真实读取：`cl82_dev_v1_evidence\R1_H5_IDENTITY_BY_SCENE.csv` | `cdbcbcfe8ec610560c8f8937e86e333261a0c89e9781b11cd9da6f9ef552a2c6`（CL82_REPORT 第 331 行） | 转成工具 `h5_identities` 输入的规则：**待裁定** |
| dev (b) 全部评分资格 ego | dev 名单 `inputs/dev_targets_ego.csv.gz` + dev 场景清单 `inputs/dev_scene_manifest.json` | `b8437ddb1b3bac204eeed86d3a992d6efeeb65127414cdf5af593395439c8b28` / `31a32838fb822309991d4b085fbd55dd5780b3941bf8a8ff446df2be46015e75`（STAGE_B_REPORT 第 40–41 行，部署集清单） | 名单即 T 的代理来源；T 的登记来源仍待裁定（CL81_REPORT 第 279–280 行 #7、#8） |

### C2.2 CL80 #21–#23 在工具副本中的落实

裁定来源：提示 P3 第 48 行写"把 CL80 #21–#23 的裁定落实到工具副本"，并列出三点：`eligible` 只表示 S 成员资格；`city` 从已绑定的 split 映射文件取；`starting_frame` 从生产读取配置 c9986209 核出并绑定。三点的用户裁定原文已核：1859 第 70 行（2026-10-28 18:59:18）。工具副本是 CL v0.86 按提示实现的；原文绑定**不等于**实现已验收。

工具：`sevena\cl78_window_counts_v2.py`。SHA-256 `c5a099e586dbe35f20f7b4c1915459c36451b5991524f6dafdec3cd0ad1d23f9`，20,573 B，由 v1 复制后只改下列三点；原文件 `cl80_local_prep\cl78_window_counts.py`（`affe4af4…`）未改。

| CL80 待裁定 | v1 行为（CL80_REPORT） | v2 落实 | 原文 |
|---|---|---|---|
| #21 `eligible`（第 280 行） | 一律为 1（取 S 成员资格）；契约要求的其他"历史 / 监督完整性规则"在 v0.79.1 §6 中未给出 | 显式按成员资格计算：train 为 S 成员，dev 为 dev 名单成员；`exclusion_reason` 留空；报告新增 `eligible_semantics` 字段 | 原文存在但与登记文本有差异（1859 第 70 行；C-02、C-03） |
| #22 `city`（第 281 行） | 本地未找到来源，填 `UNRESOLVED` 并计数 | 从已绑定的 split 映射文件取。train 窗口查 `train_pool_v2_recordings.csv`，dev 窗口查 `development_v2_full_recordings.csv`。查不到 → `UNRESOLVED` 并计数；只在另一 split 中查到 → 拒绝。窗口明细另记 `city_status`；另报告 `vehicle_day` 与映射文件不一致的条数（只计数，不拒绝） | 原文已核（1859 第 70 行） |
| #23 `starting_frame`（第 282 行） | 取 0；生产读配置 c9986209 在工具中未核 | 只从绑定的读取配置取（键 `starting_frame`）。读取配置 SHA 须为 c9986209，且其 `past_len` / `future_len` 须等于工具的 21 / 60。运行配置另带 `starting_frame` 键 → 拒绝（只认一个来源）。报告记录取值与来源 SHA | 原文已核（1859 第 70 行） |
| #23 `window_id` 格式 `recording\|ts\|track` | — | 未改（提示未列入），仍待裁定 | — |

**绑定文件**

`city` 的来源文件。两者同时登记在 `pretraining_readiness_2026-10-21\dependency_audit.json`（`dfc371ae…`）字段 `inputs` 与 `split_registration_v2\SHA256SUMS.txt`，SHA 已写死在工具中：
- `D:\Codex\NewsLab RTX5090\数据集\split_registration_v2\splits\train_pool_v2_recordings.csv`：`ce7d2a1fb5bc6c0a4f7a74d00ef5b7517b9f21d29268b4a678edc533c30f387b`
- `D:\Codex\NewsLab RTX5090\数据集\split_registration_v2\splits\development_v2_full_recordings.csv`：`8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df`

两份文件的内容（本任务只读复算，不是登记值）：

| 文件 | 行数 | recording 唯一 | `city` 计数 | `city_status` 计数 |
|---|---:|---|---|---|
| train | 564 | 是 | las_vegas 161 / pittsburgh 119 / boston 117 / singapore 134 / 未认证 33 | inferred_from_archive_name 389 / unauthenticated_test_archive 33 / inferred_from_unique_vehicle_in_city_archives 142 |
| dev | 146 | 是 | las_vegas 71 / pittsburgh 21 / boston 18 / singapore 23 / 未认证 13 | inferred_from_archive_name 133 / unauthenticated_test_archive 13 |

契约第 13 行："`city` | 登记层；test 保持'未认证'"。映射文件对 test 归档的 recording 填"未认证"（`city_status` = `unauthenticated_test_archive`），与契约一致。

`starting_frame` 的来源文件：`D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_E\v0_11_dynamic_autobot_writer\config\autobot_read_config.json`，`c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103`（本机有多份同 SHA 副本，取此份）。原文：
- 第 37 行 `"starting_frame": 0,`
- 第 34 行 `"past_len": 21,`
- 第 6 行 `"future_len": 60,`

服务器路径见 v4 配置 `cl75_driver_v4\stage_b\SERIAL_CONFIG_v4_BOUND.json`（`0fb017ff…`）字段 `read_config.path`。

**与契约的差异（待裁定）**：契约第 15 行写"`eligible` | 只由冻结的历史/监督完整性规则决定"。v2 只按 S 成员资格赋值，没有另加任何"历史 / 监督完整性规则"，因为 v0.79.1 §6 未给出这类规则。两者如何对齐（改契约措辞，还是补规则）：待裁定。1859 第 70 行只说 `eligible=1` 不能替代其他条件，未裁定如何对齐（C-02）。

### C2.3 本地测试（2026-10-30；`python -B`；临时目录在会话 scratchpad，测后已删）

| 测试 | 结果 | 证据 |
|---|---|---|
| CL80 原 4 项（`cl80_local_prep\tests\test_p5_window_counts.py` `92e17466…`，只读导入、未改；只把其 `run_tool` 指向 v2，去掉运行配置的 `starting_frame` 键，补两个 v2 绑定） | 4/4 PASS；各项 `details` 与 CL80 证据 `cl80_local_prep\evidence\test_p5_window_counts.out.json` 逐项相等 | `sevena\evidence\test_cl78_window_counts_v2.out.json`（`f45baeb9520c6a2303a366bf397daeb690ac5ee8fbed56df8ce733547a85b004`）；stderr 空 |
| 新增 city（真实 split 文件中 train 五个城市各取一个 recording、dev 取两个；一个未登记 recording；五种拒绝） | PASS：城市逐一等于映射文件；未登记 1 条为 `UNRESOLVED`；train 窗口用 dev recording、映射 SHA 不符、缺映射键、映射行属另一 split、recording 重复 → 均拒绝 | 同上 |
| 新增 starting_frame（真实读取配置；五种拒绝；取值进入帧切片） | PASS：报告记录 `starting_frame` = 0 与来源 SHA c9986209；运行配置自带键、非 c9986209、同 SHA 名义下文件被改、缺读取配置、`past_len` 不符 → 均拒绝；`starting_frame` = 1 时锚点帧落在原第 21 帧（函数级核对） | 同上 |
| v1 原样回归（CL80 测试文件原样运行于 v1） | 4/4 PASS；输出与 CL80 证据逐字节相同 | `sevena\evidence\regression_cl80_test_p5_v1_unchanged.out.json`（`b54919c89578e84cf25cb5cddb2a78c6050c8c798f6a8097b6c515fbee47d069`，= CL80 证据 SHA） |

测试读取的 9 个只读根目录（CL80 代码与测试、`cl75_driver_v4\tests`、cl76 部署集、E、v0_48 sources、6 个本地场景所在目录、PR `code`、split 目录、读取配置目录）：测前测后共 449 个文件的 SHA、大小与 mtime 全部相同。没有新增 `__pycache__`。两个原已存在的 `__pycache__` 目录（PR `code\` 与 2026-10-07 场景目录下的 `code\`）内容不变。

## C3. B 线 40 天 full 的派生（v0.68.1 第 106–107 行原文）

> - 合格日数、截断日数、候选动作标签量由同一产出派生（补登记 §6.2 第 2 条）。

本任务未产生任何计数；派生方式随服务器扫描结果另行登记。

## 服务器扫描

只读扫描提示草稿：`sevena\PROMPT_CL_v0_78_server_scan_DRAFT.md`（本任务不执行）。

## 批准项（全部待用户勾选）

- [ ] C1 定义（未改）
- [ ] C2 枚举单位与 S 的取用规则；C2.1 第 8 批 S 来源（原文已核，1357 第 26 行；规定的核对未做）
- [ ] C2.2 工具副本 v2 的三点落实（#21–#23 原文见 1859 第 70 行；#21 差异 C-02、C-03）与契约第 15 行差异的处理
- [ ] C3 派生方式
- [ ] 服务器扫描提示草稿（另批执行）

批准日期：________（待用户签署当日填写）

## 相对 v0.68.1 §C 的改动

| 位置 | v0.68.1 | v1 | 依据 |
|---|---|---|---|
| C1 | 原文 | 未改；补契约行号与源码核对出处 | — |
| C2 | 原文 | 未改；新增 C2.1（各批 S 来源现状，第 8 批不符登记为待裁定）、C2.2（#21–#23 落实与原文待核）、C2.3（测试） | 提示第 48 行 |
| C3 | 原文 | 未改 | — |

## 来源（CL v0.93 新增）

| 简称 | 文件 | SHA-256 | 实际日期 |
|---|---|---|---|
| 1859 | `cl86_training_gate_prep\RULINGS_2026-10-28_1859.md` | `2a9855f766a591de96e3a901a2a3f8865b706f4b8088f210a894ba25dcbc7406` | 原发送 2026-10-28 18:59:18；2026-10-30 14:02 重贴存档 |
| 1357 | `cl86_training_gate_prep\RULINGS_2026-10-30_1357_training_config.md` | `23f4994a9b0f4316d55bdfe56ebad551a40bab6a35ef4579c93b853f91b68d10` | 2026-10-30 13:57 |
| 1403 | `cl86_training_gate_prep\RULINGS_2026-10-30_1403_entrypoint_rules.md` | `d516e78159d0d75a4ed412b8e44a1f90f27c49e838e44c30ed5bf49a784e16ca` | 2026-10-30 14:03 |
| 1409 | `cl86_training_gate_prep\RULINGS_2026-10-30_1409_shell_lineage_coverage.md` | `c0c765c917187fb5aa491c8cb42c95be72d1d944fda8862446a6202a719260c0` | 2026-10-30 14:09 |
| 1417 | `cl86_training_gate_prep\RULINGS_2026-10-30_1417_closeout.md` | `5d451fe198a3d100c070a1815adb5366381a6a3e9c0ac9857e7598e916fe0a53` | 2026-10-30 14:17 |
| 附言 86 | `cl86_training_gate_prep\APPROVAL_NOTE_CL_v0_86.md` | `6a9f4199d29215293fd87dfce6f62143c3e5fbd55e205093f9ed1f8009ac2212`（本次首次登记） | 2026-10-30 09:47 |
| 0141 | `cl91_pretraining_plan\RULINGS_2026-10-31_0141_parallel_prep.md` | `c58fd5d260c64b7b8aec8d2bfb824d8ab8c9046511d9ee616c60d88ef762505a` | 2026-10-31 01:41 |

路径相对 `D:\Codex\2026-10-23\task-5`。冲突编号 C-nn 指 `cl93_registration_fill\REPORT.md` 第 4 节。

| 项 | 原文位置 | 状态 |
|---|---|---|
| #21 `eligible` | 1859 第 70 行 | 原文存在但与登记文本有差异：C-02、C-03 |
| #22 `city` | 1859 第 70 行 | 原文已核 |
| #23 `starting_frame` | 1859 第 70 行；第 41 行（「city 与 starting_frame 先完成绑定，不能带占位值进入正式统计」） | 原文已核 |
| `window_id` 格式 | 无 | 仍待裁定（v1 第 73 行不变） |
| 第 8 批 S 来源 | 1357 第 26 行 | 原文已核；规定的核对未做 |
| C1–C3 总体 | 1859 第 41 行 | 原文已核；「服务器扫描仍另批」 |

## v1 → v2 逐行变更清单（v1 `c94082f108e71d70cdff484418cdb7b120b4cdd952741b5a1f65075af6024f72`；由脚本比对生成，其余行逐字未变）

**第 1 行**

旧文：

> # 7a 逐窗 N / L / A 登记 v1（C1–C3；可签版草稿；DRAFT_NOT_FROZEN）

新文：

> # 7a 逐窗 N / L / A 登记 v2（C1–C3；可签版草稿；DRAFT_NOT_FROZEN）

**第 3 行**

旧文：

> 状态：**DRAFT_NOT_FROZEN**。"可签版"只表示供审阅，不表示门已通过（CL v0.86 批准附言第 14 行）。属协议 V1.2 第 290 行第 4 条第 1 道门的计数部分；协议第 181 行原文"只对获批train/development数据登记逐窗N、L=max(N−K,0)、A=K×L、有效recording/day及分位数。confirmation仍关闭。"。本记录只登记定义、枚举单位、工具与本地测试；**服务器扫描未执行**（提示 P3 第 48 行：本任务不执行）。

新文：

> 状态：**DRAFT_NOT_FROZEN**。"可签版"只表示供审阅，不表示门已通过（CL v0.86 批准附言第 14 行）。属协议 V1.2 第 290 行第 4 条第 1 道门的计数部分；协议第 181 行原文"只对获批train/development数据登记逐窗N、L=max(N−K,0)、A=K×L、有效recording/day及分位数。confirmation仍关闭。"。本记录只登记定义、枚举单位、工具与本地测试；**服务器扫描未执行**（提示 P3 第 48 行：本任务不执行）。CL v0.93 从 v1 派生：只改状态栏与来源栏，追加「来源」小节和逐行变更清单；v1 原件不动；裁定日期取实际日期，不倒签；批准项仍全部未勾选。

**第 56 行**

旧文：

> | 第 8 批 | 规则写"取各批产物 `expected_set.json`"；第 8 批由 v3 驱动写出，产物目录无 EXPECT 产物，唯一的 S 是 B-3 验收控制目录中的 `expected_set.json` | `28c539f09a57f9365d3bb68955101edb28d14e704ff17ee1cffbaebb55b680ca`（`cl74_contract_revision\ACCEPTANCE_LEDGER.jsonl` 第 1 行字段 `expected_set_sha256`；`cl75_driver_v4\stage_b3\STAGE_B3_REPORT.md` 第 264 行） | **待裁定**：规则字面与第 8 批实际不符，是否以验收运行的 S 为准 |

新文：

> | 第 8 批 | 规则写"取各批产物 `expected_set.json`"；第 8 批由 v3 驱动写出，产物目录无 EXPECT 产物，唯一的 S 是 B-3 验收控制目录中的 `expected_set.json` | `28c539f09a57f9365d3bb68955101edb28d14e704ff17ee1cffbaebb55b680ca`（`cl74_contract_revision\ACCEPTANCE_LEDGER.jsonl` 第 1 行字段 `expected_set_sha256`；`cl75_driver_v4\stage_b3\STAGE_B3_REPORT.md` 第 264 行） | 来源规则原文已核（用户 2026-10-30 13:57，1357 第 26 行）：取正式 ACCEPTANCE 记录中 `expected_set_sha256` 绑定的 ACCEPT_EXPECT `expected_set.json`，同时核 token、产物身份、规则版本和接受结果，按内容 SHA 定位。这些核对未做；左栏 SHA 取自本机账本行，与服务器 ACCEPTANCE 的逐字段对应未比对（CL86_REPORT 第 165 行）。与 C2 规则字面的关系：C-13 |

**第 64 行**

旧文：

> 裁定来源：提示 P3 第 48 行写"把 CL80 #21–#23 的裁定落实到工具副本"，并列出三点：`eligible` 只表示 S 成员资格；`city` 从已绑定的 split 映射文件取；`starting_frame` 从生产读取配置 c9986209 核出并绑定。三点的用户裁定原文**本机未找到**（推测在研究日志 §47.14，本机无此文件），以下标「原文待核」。本任务按提示实现工具副本，**不等于**这些裁定已核实。

新文：

> 裁定来源：提示 P3 第 48 行写"把 CL80 #21–#23 的裁定落实到工具副本"，并列出三点：`eligible` 只表示 S 成员资格；`city` 从已绑定的 split 映射文件取；`starting_frame` 从生产读取配置 c9986209 核出并绑定。三点的用户裁定原文已核：1859 第 70 行（2026-10-28 18:59:18）。工具副本是 CL v0.86 按提示实现的；原文绑定**不等于**实现已验收。

**第 70 行**

旧文：

> | #21 `eligible`（第 280 行） | 一律为 1（取 S 成员资格）；契约要求的其他"历史 / 监督完整性规则"在 v0.79.1 §6 中未给出 | 显式按成员资格计算：train 为 S 成员，dev 为 dev 名单成员；`exclusion_reason` 留空；报告新增 `eligible_semantics` 字段 | 待核 |

新文：

> | #21 `eligible`（第 280 行） | 一律为 1（取 S 成员资格）；契约要求的其他"历史 / 监督完整性规则"在 v0.79.1 §6 中未给出 | 显式按成员资格计算：train 为 S 成员，dev 为 dev 名单成员；`exclusion_reason` 留空；报告新增 `eligible_semantics` 字段 | 原文存在但与登记文本有差异（1859 第 70 行；C-02、C-03） |

**第 71 行**

旧文：

> | #22 `city`（第 281 行） | 本地未找到来源，填 `UNRESOLVED` 并计数 | 从已绑定的 split 映射文件取。train 窗口查 `train_pool_v2_recordings.csv`，dev 窗口查 `development_v2_full_recordings.csv`。查不到 → `UNRESOLVED` 并计数；只在另一 split 中查到 → 拒绝。窗口明细另记 `city_status`；另报告 `vehicle_day` 与映射文件不一致的条数（只计数，不拒绝） | 待核 |

新文：

> | #22 `city`（第 281 行） | 本地未找到来源，填 `UNRESOLVED` 并计数 | 从已绑定的 split 映射文件取。train 窗口查 `train_pool_v2_recordings.csv`，dev 窗口查 `development_v2_full_recordings.csv`。查不到 → `UNRESOLVED` 并计数；只在另一 split 中查到 → 拒绝。窗口明细另记 `city_status`；另报告 `vehicle_day` 与映射文件不一致的条数（只计数，不拒绝） | 原文已核（1859 第 70 行） |

**第 72 行**

旧文：

> | #23 `starting_frame`（第 282 行） | 取 0；生产读配置 c9986209 在工具中未核 | 只从绑定的读取配置取（键 `starting_frame`）。读取配置 SHA 须为 c9986209，且其 `past_len` / `future_len` 须等于工具的 21 / 60。运行配置另带 `starting_frame` 键 → 拒绝（只认一个来源）。报告记录取值与来源 SHA | 待核 |

新文：

> | #23 `starting_frame`（第 282 行） | 取 0；生产读配置 c9986209 在工具中未核 | 只从绑定的读取配置取（键 `starting_frame`）。读取配置 SHA 须为 c9986209，且其 `past_len` / `future_len` 须等于工具的 21 / 60。运行配置另带 `starting_frame` 键 → 拒绝（只认一个来源）。报告记录取值与来源 SHA | 原文已核（1859 第 70 行） |

**第 97 行**

旧文：

> **与契约的差异（待裁定）**：契约第 15 行写"`eligible` | 只由冻结的历史/监督完整性规则决定"。v2 只按 S 成员资格赋值，没有另加任何"历史 / 监督完整性规则"，因为 v0.79.1 §6 未给出这类规则。两者如何对齐（改契约措辞，还是补规则）：待裁定。

新文：

> **与契约的差异（待裁定）**：契约第 15 行写"`eligible` | 只由冻结的历史/监督完整性规则决定"。v2 只按 S 成员资格赋值，没有另加任何"历史 / 监督完整性规则"，因为 v0.79.1 §6 未给出这类规则。两者如何对齐（改契约措辞，还是补规则）：待裁定。1859 第 70 行只说 `eligible=1` 不能替代其他条件，未裁定如何对齐（C-02）。

**第 123 行**

旧文：

> - [ ] C2 枚举单位与 S 的取用规则；C2.1 第 8 批 S 来源（待裁定）

新文：

> - [ ] C2 枚举单位与 S 的取用规则；C2.1 第 8 批 S 来源（原文已核，1357 第 26 行；规定的核对未做）

**第 124 行**

旧文：

> - [ ] C2.2 工具副本 v2 的三点落实（#21–#23 原文待核）与契约第 15 行差异的处理

新文：

> - [ ] C2.2 工具副本 v2 的三点落实（#21–#23 原文见 1859 第 70 行；#21 差异 C-02、C-03）与契约第 15 行差异的处理
