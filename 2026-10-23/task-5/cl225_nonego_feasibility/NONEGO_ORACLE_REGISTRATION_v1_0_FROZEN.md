# 非自车 oracle 层补充实验登记（冻结版 v1.0）

- 状态：**冻结**。用户 2026-11-16 13:22 同意（`RULINGS_2026-11-16_1322_nonego_freeze.md`，bedd4007bb0242cc861ceca1865689c1b93ceede06dee2449d26dd3a314e4055）。正文与草稿 v0.5（21cd4db0fcf67648d8f03920ce92bab51efb98639c7ed3bc9ffbffdc1d3b9f88）相同，只改了标题与本条。此后不改动本文件，任何变更另立版本并加外部时间戳（第 7.6 条）。外部时间戳须早于策略阶段真实标签解锁。作者：审查方，2026-11-16。
- 依据：用户 2026-11-16 08:51 裁定（`T5\cl224_policy_label_variants\RULINGS_2026-11-16_0851_label_variants_and_nonego.md`，4ff820e1907c219a3a9ec2a01ee9e034e1af5cb04a06313af7162245940e8970）；用户 12:16 裁定（`RULINGS_2026-11-16_1216_three_items.md`，03876f813ff896f452e479449d381eb560e2435677666fed730341a57f61a598）；REPORT_CL225（a63631045d4d21aff56e5ed423ffe604cf85a1082fc03e86844d7119290f80aa）；REPLY_CL223（07fbaeb8722cfc1ef12c407dd98e095db5bf1421247ce4c00ddc6d526d30646a）；跨家族复审 REVIEW_CL227（cbbc43acc32a609190fb272182a68140ee7fb1f9f372e8700bdcb8f261bbb8e7）。
- v0.5 相对 v0.4（8c32ba1e0ebaa18f092674dca001c3066aa24ca8c8a8f49f4a6e95ac4cc9c22b）：按 Codex 跨家族确认 REVIEW_CL229（8cd2a77d0f79f861ba66bd73c03c4d8d3633dba7dbe411734b02cc51bcf29e4b）原样采纳甲-1（指定中心的断言分到 `preprocess` 与 `process` 两个阶段，键按字符串化匹配、原类型传入）、乙-1（第 7A.4 条末句与第 7.5 条括号的措辞）、乙-3（`check_split` 的行号）。审查方核实了写入器 `651d3030` 第 353 行 `preprocess` 返回内部字典、第 355 行起 `process` 生成记录，以及 `common.py`（26b6cd53…）第 56 行起为 `check_split`。乙-2 订正的是 CL228 的计数（第 2 节共 38 个 SHA：本机可重算 34 个，远端 4 个仅与本机清单或报告核对），不涉及本登记正文。规则组合与 v0.2 起所定一致（REVIEW_CL229 第 4 节）。
- v0.4 相对 v0.3（a3e903d08ca13911cfcc2cff0fef42ee991b8662922913beda6495c6c752e5c1）：按确认复审 REVIEW_CL228（1a80180746300943914b0064ef58fd538f521f0069b580d568f9ebdef8d2ecce）采纳甲-A（`wrap_cl168.py` 的 `--m-mm` 取值与表 4 第 2 项不报告）、甲-B（绑定 `cl172_run.py` 与 `cl172_sampler.py`，B8 不报告）及四项乙（第 7A.4 与 7.5 条在"代码冻结后、掩码预读前"的分界；期望 SHA 清单命名与"恰好一次"；第 5.3 条零扩展的写法；`tracks_to_predict` 的键类型与静默退回）。审查方在代码上核实了甲-A（`wrap_cl168.py:113`、`:125`）、甲-B（`wrap_cl176.py:161`、`:200`；`cl172_run.py:19`）。CL228 的执行会话为 Claude（非跨家族）；跨家族复审为 CL227。另记：v0.3 相对 v0.2 除采纳 CL227 外，还有 5 处未在版本说明中列出的改动（措辞修正；第 2 节增列 `cl131` 工具包与 `s0_readonly_stats.sh` 两行；第 6.5 条增加经包装脚本调用的说明），均不改变规则。
- v0.3 相对 v0.2（777c993d6c6882ee0d906e8b8f461b16bfa8606c357970cffbe9197e1c293426）：按 REVIEW_CL227 采纳甲 1–6、乙 1–17 的替换文字（审查方核对了所引代码：`cl152_desc.py:241–242` 的 `Hdel` / `Hdelall`；`native_rows.py:129–152` 只有 `ego` 与 `native` 两种模式、只有 `ego` 删除 `object_summary`）；丙 1–3 在报告与执行时处理。规则组合（R1、E-c、T-b、V-a、历史照收、阈值 2,400）不变。

## 0. 地位

1. 这是看过三颗种子自车 dev 结果之后提出的**补充实验**，不是原登记的确认性检验：不改变 θ1–θ4，不触碰 confirmation 或 sealed，只在 dev 上做；结论只到 oracle 层，不检验非自车的决策时可兑现性。
2. **是否执行不取决于策略阶段的结果**：本登记冻结后，计算在策略阶段结束后进行。"策略阶段结束"指策略阶段真实标签结果的报告交付之时；策略阶段若因任何原因中止，本实验仍照常执行。除第 7 节的停止条件外，不因任何结果取消、扩大或改变。
3. 提出时已知：自车 oracle 层三颗种子的全部描述量与跨种子结果；B6 中三颗种子的非自车 S0 误差（600.6 / 605.7 / 594.9 mm，按 B6 的记录聚合口径）；REPORT_CL225 的计数与分布（无任何收益）。任何非自车的动作收益都没有被看过。
4. 种子选 20261007、20261008：两者在同一主机训练，按最小规模先检查训练实例之间的共享性，并少一个主机差异的解释（CL223 建议）。这不估计主机效应，也不代表更多种子。

## 1. 问题

在同一冻结预测器（AutoBot，种子 20261007、20261008）上，把预测中心换成非自车车辆，自车上观察到的 oracle 层结构是否仍然出现：hindsight headroom 的大小（绝对与相对各自 S0）、删除与替换的关系、窗内可加性、两颗种子之间的共享与迁移。

## 2. 输入与代码绑定（全部先核 SHA，不符即停）

**数据与模型**

| 输入 | SHA-256 |
|---|---|
| dev H5（241 `/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5`） | `ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa` |
| 同目录 `provenance.jsonl` | `06a8e24cda9a623c5c0ded4a8622e1837abcf58184be564c848903185f8e3173` |
| H5 写入器 `base_dataset_provenance_cl133.py`（CL133） | `651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7` |
| 读取配置 `autobot_read_config.json` | `c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103` |
| 自车 cache_v2 `HEADER.json` / `WINDOWS.jsonl` | `b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002` / `0cf183635e72775fd0af649e20944f0ecfd4889335539ca3cc54add5ae5abc57` |
| 场景清单（241 副本 / 原件） | `8b6ee1db2a069c4a9aaefb69f0fc67412bc7bbb24e0c1bdf5b0505878f6d093c` / `31a32838fb822309991d4b085fbd55dd5780b3941bf8a8ff446df2be46015e75` |
| 窗口 CSV `dev_targets_ego.csv.gz` | `b8437ddb1b3bac204eeed86d3a992d6efeeb65127414cdf5af593395439c8b28` |
| 种子 20261007 epoch 100 checkpoint（REPORT_CL135） | `e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645` |
| 种子 20261008 epoch 100 checkpoint（REPORT_CL165） | `2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381` |
| `bound_seed2.json`（模型加载与 unitraj 绑定，同 CL165 / CL178） | `f8ef0dcbeb9ed7c8e9edf39d649e6940afca32f4212139b81ed92e97bcd1c0b6` |
| B6 `records.csv`：种子 20261007 / 20261008（REPORT_CL178） | `428796bdc37c3ec312af925120aebaf5b551d90b076fd11ae9f84201260d06e4` / `242e06e3776ec59b7cebd24f0dadbedad844b454416c01dcf99b6424728d643d` |
| 自车 `window_quantities.csv`：种子 20261007（CL152）/ 20261008（CL167） | `bb77c1e11aaa24c514e015a7764952a44e0eaa15c2c2b83b33b2f71d7a55c767` / `31e802aaee06d38600833bd7301904e0680eb16cff7d87a9fff637a99089127d` |
| 城市表 `development_v2_full_recordings.csv` | `8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df` |

**既有代码（定义以这些文件的现行实现为准；新代码只能包装调用，不得改写其中的计算）**

| 代码 | SHA-256 |
|---|---|
| `cl131` 工具包：`cache_build.py` / `common.py` / `ledger.py` / `native_rows.py` / `scoring.py` / `semantics.py` / `model_adapter.py` / `invariants.py` | `b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3` / `26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa` / `45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5` / `a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa` / `3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231` / `ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289` / `24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb` / `d63d43a6b1d8c9a5b403f10f91bb9ec58232e1a5153344c99b183781fe17bfc0` |
| `ego_scorer.py` / `reference_predictors.py` | `2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5` / `c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb` |
| `stat_inference.py` | `f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df` |
| `cl152_desc.py`（`agg`、`band`、`window_row`） | `072fa085b7e8fe954778b7593d1cc9791fbf472b5cb209f978f1d754d5905e59` |
| `cl169_store.py`（逐动作存储） | `cfdd44d38d3f333d6e9de1602de4deee549ecbe1ae4d3cc7f5da5dd26914c959` |
| `cl172_analysis.py`（`full_fit`） | `60965bf642cfe674b2268a7f3ab4c124f09b9b0658bae2557cbe2172f7ee6b0f` |
| `cl172_run.py`（产出 B7 逐窗表，供 `wrap_cl176.py` 使用） / `cl172_sampler.py`（`cl172_run.py` 的依赖） | `33310765ebf7c760e2b43209b7cb0bfe3d36da2ecc7dd99a6413ca333a78c449` / `e4afc1bb0156cb2c395bb818ec3bb036c5ed1d3eedc1bf063f015c3712399d08` |
| `cl168_cross.py` / `cl176_cross.py` | `ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902` / `20dabc5ac06602f08116a4d72be4981822ed92b9020c1e6b46f78057f0abfc0d` |
| `wrap_cl168.py` / `wrap_cl176.py`（CL189 冻结） | `2396758924f8eb9dc1498192686e6959fa76d8d3f36faa244618acf0064d5301` / `73866feb3d791da302740d5d19af0adf165c57a78e8d34d688c072a647ce1dbf` |
| R1 计数的参照实现 `s0_readonly_stats.sh` | `aa5c52c4acb690f7c42531dc61cdf63724232b97e670448b49a7592ce22c153b` |

**数值协议**：与自车账本相同，并写定如下：`cl131.ledger` 的 `--batch-size 128`、`--store full`、`--matmul-precision highest`；确定性算法开启，`CUBLAS_WORKSPACE_CONFIG=:4096:8`；模型经 `cl131.model_adapter.load_checkpoint_model` 加载，unitraj 根目录与 `bound_seed2.json` 同 CL165 / CL178。两颗种子都用这一组参数，账本 `HEADER.json` 的 `batch_size`、`store` 必须相同，不同即停。同一输入重复前向的差 ≤ 1e-5 m（T5）。

## 3. 窗口、合格中心与抽样

1. 窗口集合：自车 cache_v2 `WINDOWS.jsonl` 的 2,915 个窗口；窗口所属的 `scenario_id` 与 `sdc_id` 取自车 cache_v2 该窗 meta 的字段（同 `s0_readonly_stats.sh:50–53`）。
2. 合格中心：provenance 中该 `scenario_id` 下 `center_objects_id ≠ sdc_id` 的全部行；即 dev H5 中通过 `trajectory_filter`、类型 VEHICLE、锚点帧有效的非自车中心（REPORT_CL225 第 1 节）。**合格条件按整条 81 帧轨迹计算，含未来帧**（有效比例 ≥ 0.5、移动距离 ≥ 2 m），与训练目标条件相同；全部结论只适用于这一以未来为条件的集合。
3. 抽样（R1）：每个窗口在合格中心中取 `SHA-256(UTF-8 字符串 "cl225|" + ego_window_id + "|" + center_id)` 的十六进制小写串最小者；`ego_window_id` 为自车 cache_v2 `WINDOWS.jsonl` 中该窗的 `window_id` 原样字符串（`recording|anchor|ego` 形式）；`center_id` 为 provenance 的 `center_objects_id` 的字符串形式；完全相同时取 `center_id` 的 UTF-8 字节序较小者。
4. **计数复现（构建缓存之前）**：用 provenance 与自车 cache_v2 的 meta，按 `s0_readonly_stats.sh` 第 98–109 行的算法复现：有合格中心的窗口 2,742；R1 抽中者的同窗自车动作数之和 Σ(1 + n_occ + 14·L_w) = 1,683,374；没有合格中心的窗口 173。不符即停。缓存建成后另做逐窗断言（第 8.2 条）。
5. 历史不足 21 帧的中心照收（与训练条件一致）。
6. 窗口主键：`common.window_id(recording_id, anchor_us, track=center_id)`，即 `recording_id|anchor_us|center_id`。缓存 meta 存 `h5_group`、`center_id`、`sdc_id`、`ego_window_id`，构建时逐窗断言与 provenance、H5 一致；`ego_window_id` 用于同窗对照与 B6 对账。

## 4. 动作与输入构造

1. S0：抽中中心在 dev H5 中那一组的原生上下文（写入器按原生规则以该中心为中心选出的 K = 14 个对象及其顺序）。缓存重建的 S0 必须与 H5 该组逐位相同（T1）。
2. 候选池与候选：与自车 cache_v2 的定义相同（REPORT_CL131_A 第 121 行；`cache_build.py:211`、`:224–227`；`native_rows.py:164–175`），只把"自车"换成"抽中的中心"：候选池为重算得到的历史有效对象减去中心；E_w = 候选池 − S0，按对象 ID 的 UTF-8 字节序排列；断言 `|E_w| == L_w`；只在未来出现的对象不入池；中心本身不入自己的上下文或候选。
3. 动作：删除 D(o)、替换 R(o, i)，压紧语义，与自车审计相同。L_w = 0 的窗口没有替换，只有删除。
4. **自车的角色（E-c）**：自车是普通对象，可被删除、可被换入，输入照 H5 原样（不做任何额外处理）。
5. **两种重算模式与退回（T-b）**：
   - **指定中心模式**：在只含历史的场景副本上删除 `metadata['object_summary']`，置 `metadata['tracks_to_predict'] = {center_id: …}`，`only_train_on_ego = False`，`max_num_agents` 照 `native_rows.recompute` 提到场景轨迹数，走写入器 `651d3030` 的 `preprocess` 第三分支（第 338–345 行）。
   - **原生模式**：即 `native_rows.recompute(…, centers='native')`，按 `center_id` 取记录。
   - 指定中心模式先在历史场景副本 `sc['tracks']` 的原始键中，寻找满足 `str(k) == str(center_id)` 的唯一键 `k`；构造时断言恰好找到一个，设置 `metadata['tracks_to_predict'] = {k: {}}`，保持该键的原始类型和取值。写入器不读取该字典的值。调用 `internal = preprocess(sc)` 后，断言 `internal['tracks_to_predict']['track_index']` 恰好含一个索引，且该索引指向的 `internal['track_infos']['object_id']` 元素与 `k` 同型同值。键或预测中心选择断言失败属于构造错误：停止（第 7.4 条），不得退回原生模式。
   - 上述断言通过后，按 `native_rows.recompute` 的次序设置 `max_num_agents` 并调用 `records = process(internal)`；正常返回时断言恰好一条记录，且 `str(records[0]['center_objects_id']) == str(center_id)`，中心身份断言失败按第 7.4 条停止，不并入退回异常。每窗先试这一指定中心模式；已通过键和预测中心选择断言后的重算报错，或 T1 任一字段不逐位相同，才试原生模式。两者都不过记无效（原因：缓存），`t1_attempts`、`t1_centers` 与后续分类计数照原条款。meta 记 `t1_attempts`（两次尝试各自失败的字段与报错）与 `t1_centers`（最终通过的模式）。
   - 报告：指定中心通过数、退回原生后通过数（T-b 计数）、两者都不过数，后两类按失败字段分。
   - 原生模式读 `object_summary`（含未来），只用于确定中心集合，不进入任何张量；只有退回的窗口会读。
6. 缓存：新目录、新头部（含"中心 = R1 抽中者"规则、两种模式的规则与本登记 SHA），两颗种子共用同一份缓存。构造过程中不读真值，只读白名单字段（与自车缓存相同）。

## 5. 评分、有效性与总体

1. 评分：中心的 Top-1 ADE，+0.1–3.0 s（30 帧），mm；Top-1 为预测概率最大的模式；与自车相同（`cl131.scoring`）。
2. **评分时域（V-a）**：抽中后，若中心的 30 帧评分掩码不全有效，该窗记为无效（原因：评分时域），不补抽、不按部分帧评分。
3. **分析总体**：有合格中心、缓存有效、评分时域全有效的窗口。无效原因依次判定：无合格中心 → 缓存 → 评分时域；一窗只计第一个原因。无效窗口**从总体中剔除，不按 0 计入**；有效窗口中 L_w = 0 的照常计入：H、W、E_rand、H_same、H^del、H^{−ego} 记 0；H^{del,all} 按其定义（全部删除）计算，不记 0。缓存与评分掩码都与种子无关，两颗种子的分析总体相同；"共同有效窗口"即分析总体。报告无效窗口按原因与按天的计数。
4. 真值读取：经 `check_split('dev', 'scoring', unlock)`；unlock 绑定本登记冻结版的 SHA 与路径（所绑定 `common.py:56–77`，其中第 70–76 行校验用途、短语、登记 SHA 与路径）；用途字符串一律为 `scoring`；每次读取单独写入 dev 真值访问记录，注明"非自车补充实验"、种子与用途。
5. 与 B6 的对账：以缓存 meta 的 `h5_group` 连接 `records.csv` 的 `group` 列，断言 `center_id` 相同、`kind = nonego`、`n_valid_30 = 30`；比较 `top1_ade_mm`，容差 1.0 mm（= 1e-3 m，同一输入、不同批次）。不过时停止，报告不过的窗口数、最大差，以及其中 Top-1 模式索引是否不同。

## 6. 报告（两颗种子分别报告，另报两种子算术平均，点值）

聚合与自车相同：窗口 → recording → vehicle-day 日等权（`cl152_desc.agg`），在分析总体上进行。标量日等权均值附名义带（`cl152_desc.band`，`stat_inference.py`，城市分层日级学生化重抽，98.75%，城市表见第 2 节），只作精度描述；比值、份额、相关、分位数、分层值只报点值。

1. 计数：合格中心分布；抽中窗口；无效窗口（按原因、按天）；分析总体的天与 recording 覆盖；L_w 分布；第 4.5 条的两种模式计数。
2. 主量（定义与 `cl152_desc.py` 第 236–261 行同义）：
   - S0 Top-1 ADE；
   - H̄：H_w = max(0, max D_swap)，L_w = 0 记 0；
   - H̄^del：H^del_w 与自车 `Hdel_top1` 同义：L_w ≥ 1 时为 max(0, max_o D(D(o)))，L_w = 0 时记 0；另报 H̄^{del,all}（与 `Hdelall_top1` 同义：全部窗口上 max(0, max_o D(D(o)))，只作参照）；
   - W̄：W_w = max(0, max(−D_swap))；E_rand：14·L_w 个替换的 D 的算术平均；两者在 L_w = 0 时都记 0；
   - H̄、H̄^del 另报相对 S0 的比例（两个日等权均值之比）。
3. 模态不变的 headroom：与自车 `H_same`（`cl152_desc.py:261`，CL152 表 3 第 3 项）同口径——只在 Top-1 模式索引等于 S0 Top-1 模式索引的替换中取最优，下限 0；L_w = 0 记 0。
4. 窗内可加性：经 `cl172_run.py`（调用 `cl172_analysis.full_fit`）对每颗种子运行两次，要求输出逐字节相同（同 CL172）；只报告 B7 全表分解的下列量，`cl172_run.py` 同时产出的 B8（廉价估计器）结果不报告、不查看；B7 逐窗表另作 `wrap_cl176.py` 的输入。分解用普通全表分解（不用 F 表），读法取 CL172 正文口径（读法 1）。报告 R²_w、自由度校正的交互占比、SS_o/SST（换出项）、SS_i/SST（换入项）的三级聚合均值与加权四分位数，只报点值。定义域 L_w ≥ 2，不做零扩展；SST = 0 的窗口单独计数。
5. 两颗种子之间（经 `wrap_cl168.py` / `wrap_cl176.py` 调用冻结的 `cl168_cross.py` / `cl176_cross.py`）：
   - 期望 SHA：本实验各步产物（两颗种子的 `actions.csv`、`windows.csv`、`window_quantities.csv`、逐动作存储、B7 逐窗表，以及 CL168 输出的表 3、表 4）的 SHA，按产出顺序只追加写入本实验的清单 `SHA256SUMS_NONEGO_STAGE.txt`，条目名为 241 绝对路径；包装脚本以 `list::` 从该清单读取。每次调用前，对所用的每个条目数出现次数，必须**恰好一次**，不以包装器的检查代替。表 4 没有期望 SHA 参数，调用 CL176 前先从清单取期望 SHA 核对表 4 文件，再以普通路径传入（同 CL183 v5）。
   - `wrap_cl168.py` 的 `--m-mm` 取 3.2495481599264366（与 CL183 v5 相同，只为满足包装脚本的取值核对）；CL168 表 4 第 2 项（以 m 为界的迁移收益分类）**不报告**，因为该界来自自车 S0，对非自车没有含义。
   - H_w 的 Spearman 主报告在 L_w ≥ 1 的窗口上，另报全部窗口（同 CL168 表 1）；
   - 窗内动作排序的 Spearman；最优替换相同的窗口数；
   - 最优替换双向迁移收益：在分析总体上零扩展取日等权均值（同 CL176 第二部分），源种子 H_w = 0 时弃权记 0；保留比例 = 迁移均值 / 目标种子 H̄（两个日等权均值之比）；并列与弃权照冻结稿乙部通用规定与补充说明 1；名义带只附在两个迁移均值上（同 CL168）；
   - 迁移收益按目标种子可加拟合的删除 / 加入 / 交互拆分（同 CL176）。
6. 分层（只报点值）：
   - 涉及自车的动作：o_id = sdc_id 的删除与替换，或 i_id = sdc_id 的替换。报告：(1) 这些动作的数目；(2) H_w > 0 的窗口中，最优替换（并列按账本顺序）涉及自车的窗口数；L_w ≥ 1 且 H^del_w > 0 的窗口中，最优删除涉及自车的窗口数；(3) H̄^{−ego}：H^{−ego}_w = max(0, 不涉及自车的替换中的最大 D)，没有这类替换时记 0（含 L_w = 0），日等权均值。
   - 中心历史是否 21 帧全有效：各层窗口数与 H̄。
   - 中心锚点速度：v = ‖S0 `obj_trajs[0, 20, 0:2]` − `obj_trajs[0, 19, 0:2]`‖ / 0.1 s（m/s；0 起计的帧号，第 20 帧为锚点；中心坐标系，米）；`obj_trajs_mask[0, 19]` 或 `[0, 20]` 为假则记"未知"。分层：v < 0.5、0.5 ≤ v < 5、v ≥ 5、未知，切点与自车 `cl152_desc.V0_LAYERS` 相同；各层窗口数、S0 与 H̄。此层不使用输入张量中的速度通道，与自车的"ego v0"层定义不同，不作并列比较。
7. 与自车的同窗对照：经 `ego_window_id` 映射，在分析总体上重新聚合两颗种子已有的自车 `window_quantities.csv`（第 2 节 SHA；不重新计算任何前向）：自车 S0 取 `S0_top1`，H̄ 取 `H_top1`，H̄^del 取 `Hdel_top1`，H̄^{del,all} 取 `Hdelall_top1`；报告这些量及其相对比例，与非自车并列。
8. 全部结果固定报告，包括零收益、方向相反与失败。

**不做**：策略阶段、确认集、Δ 的判定（Δ = 3.1852250056378315 mm 依自车 S0 固定，不作为非自车的实用边际）、其他种子、全部 30,763 个中心、合格条件的改写。

## 7. 停止条件

1. 第 3.4 条的计数复现不符：停止。
2. 分析总体少于 2,400 个窗口，或任何一个 vehicle-day 没有有效窗口：停止，写报告，不计算收益。此判断只用缓存计数与评分掩码；评分掩码属于真值字段，按第 7A 节第 5 步单独读取并记录。
3. 两颗种子的动作身份不一致（`ledger.align` 失败），或账本头部的 `batch_size`、`store` 不同：停止。
4. 任何断言失败（中心身份、中心不入自身池、`|E| == L`、第 8.2 条的等式、打乱未来帧后缓存不变、B6 对账）：停止。
5. 构造错误的修复：**在任何真值读取之前**发现的，可按版本记录修复后重做（若已过第 7A 节第 4 步，须按该步关于第 5 步之前修复的规定，重做第 8 节全部测试并重新出具冻结记录）；**在真值读取之后**发现的，停下报告，由用户裁定，不得自行修复重跑，更不得以收益为由更换目标或规则。第 7A 节第 5 步的掩码预读算作第一次真值读取。
6. 因本节停止后，任何恢复或改变（含有效性规则、阈值）都作为本登记的新版本，另行冻结并加外部时间戳，在报告中与原版本并列说明。

## 7A. 执行顺序（不得调换）

1. 计数复现（第 3.4 条，不读真值）。
2. 缓存构建与第 8.2 条测试（不读真值）。
3. 两颗种子的账本与第 8.3 条测试（不读真值）。
4. **全部**后续代码写完，在合成数据上通过测试，与第 1–3 步的结果一起记 SHA，写入冻结记录。冻结之后、第 5 步之前发现构造错误时，可按版本记录修复，但必须重新出具冻结记录（新 SHA）并重做第 8 节全部测试，之后才能进入第 5 步。"后续代码"包括：掩码预读、打分、描述量包装、逐动作存储、可加性、跨种子包装、分层与同窗对照脚本、报告生成。除上述第 5 步之前按版本记录修复、重做第 8 节全部测试并重新冻结的情形外，这些代码到交付为止不得改动；自第 5 步开始，发现需要改动即按第 7.5 条后半处理。
5. 掩码预读：经 `check_split('dev', 'scoring', unlock)`，只读第 1–3 步后的候选窗口中心组的 `center_gt_trajs_mask` 前 30 帧，不读 `center_gt_trajs`。这是第一次读真值，写入访问记录。按第 7.2 条判断：不满足就停止，写计数报告。
6. 两颗种子各自打分（`cl131.scoring`，只对分析总体的窗口）、与 B6 对账（第 5.5 条）、描述量、逐动作存储，每颗种子每一步各记一条访问记录。
7. 可加性、跨种子、分层、同窗对照（不读真值；按既有做法记一条"查看由 dev 标签算出的量"）。
8. 运行次数：每个读真值的步骤用冻结的代码运行一次。为了核对可复现，可以再运行一次并要求输出逐字节相同；不同即停。结果只取第一次完整运行。

## 8. 接真值之前必须通过的测试（不读真值）

1. 第 3.4 条计数复现。
2. 缓存：T1（含两种模式的计数）；中心身份断言；中心不入自身池；`|E| == L`；每个 cached 窗口的 `N_w`、`L_w`、`n_occ` 与同窗自车相同，候选池 ∪ {中心} 等于同窗自车的候选池 ∪ {sdc}，该窗动作数 = 1 + n_occ + 14·L_w；只读白名单字段。打乱未来帧后缓存逐字节相同：该测试在指定中心模式下做，`object_summary` 保持原值；退回原生模式的窗口另以"缓存只依赖 `object_summary` 而不依赖未来轨迹"做一次同类测试。
3. 账本：两颗种子各跑一次，动作身份逐窗相同，头部 `batch_size`、`store` 相同；每颗种子对 20 个窗口重复前向，差 ≤ 1e-5 m。
4. 第 7A 节第 4 步列出的全部代码，与上述测试结果一起冻结并记 SHA，之后才接真值。

## 9. 解释边界

- 结论只适用于这两颗种子、这一以未来为条件的合格集合、R1 抽样与上述有效性规则，以及"中心在 +0.1–3.0 s 的 30 帧全部有效"这一同样以未来为条件的有效性规则。
- 与自车方向一致：扩大对 oracle 层结构的经验支持；不一致：把相应规律限定于自车目标并如实报告。比较时以相对各自 S0 的比例为主，绝对毫米为辅。
- 无论结果如何，都不推出非自车的决策时策略能否兑现。
- 已知未确认（REVIEW_CL227 丙级）：指定中心模式的 T1 通过率与两种模式都不过的窗口数要构建时才知道；dev 场景所用 scenarionet 版本里 `object_summary` 的定义是否与本机副本一致未核对（影响合格条件披露的准确性，不影响实施）；B6 对账可能因批次差造成的 Top-1 模式翻转而不过，按第 5.5 条记录。

## 10. 资源（参考，不是约束）

每颗种子账本 25–45 分钟 GPU，其余各步约 0.5–1 小时 CPU，磁盘约 29 GB（`/home`）；缓存构建 0.3–3 小时，以试跑计时为准（REPORT_CL225 第 5 节）。GPU 使用照既有共卡规则。
