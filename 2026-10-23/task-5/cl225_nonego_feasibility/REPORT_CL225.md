# REPORT CL225：非自车 oracle 层实验的可行性检查（只读，不碰真值）

- 派发 `PROMPT_CL225_nonego_feasibility.md`，本机实测 SHA `60a80bc6b20b7041e9cb40fcd2baadc5a88459275b7666ea85cde0fde987e469`，与用户消息一致。依据裁定 `RULINGS_2026-11-16_0851_label_variants_and_nonego.md`，实测 `4ff820e1…e8970`，一致。2026-11-16，+08:00。
- 按派发和用户的长期偏好，**没有用多代理工作流**，全部在本会话内完成。
- 对 241 只调用一次（`phase_b/ssh_log.py` #254，10:54:43–10:56:05，rc 0，密钥 BatchMode）。调用先跑 `nvidia-smi`，之后只做读取：provenance、cache_v2 的 meta json，以及 H5 中五个白名单字段（锚点帧及以前）。通过 `cl131.cache_build.H5InputSource` 读，它会拒绝白名单以外的字段。实际打开的 H5 字段为 `center_objects_id`、`center_objects_type`、`center_objects_world`、`obj_trajs_mask`、`scenario_id`。
- **没有读任何真值**（`center_gt_*`、`obj_trajs_future_*` 都没有打开），没有调用 `check_split`，没有读 confirmation 或 sealed，没有运行前向、账本或评分，没有在 241 上写文件或启停进程。因为没有读真值，没有往 `DEV_TRUTH_ACCESS_LOG.md` 追加条目。
- 标注：**甲** = 有文件、行号或实测为证；**乙** = 由甲推出的估计；**丙** = 需要未来信息，或需要运行代码才能确定。

---

## 0. 一页结论：**有条件可行**

1. **目标来源清楚，计数可以不读真值得到（甲）。** CL178 B6 的 30,763 条非自车记录，就是 dev H5（CL133 写入器 `651d3030`）里 `center_objects_id ≠ sdc` 的全部组。它们正是 `trajectory_filter` 选出的、类型为 VEHICLE 的中心对象。provenance 已经列出每个窗口有哪些（`scenario_id`、`center_objects_id`），不必打开真值。
   - 每窗个数：0 个的 **173** 窗，1 个的 189 窗，中位数 9，均值 10.55，最大 65。
   - 去掉这 173 窗后，40 天、146 条 recording 全部保留。
2. **但"是否合格"本身用了未来信息（甲）。** `trajectory_filter` 有两个条件（`base_dataset_provenance_cl133.py:1012–1015`）：
   - 有效比例 `valid_length/track_length ≥ 0.5`；
   - 车辆移动距离 `moving_distance ≥ 2 m`。
   这两个量都来自 `object_summary`，按整条 81 帧轨迹（含 60 帧未来）计算（`scenario_description.py:350–383`）。所以"合格非自车"是一个以未来为条件的集合。这与训练目标的条件相同，但登记必须写明。只用历史信息重新定义合格条件会差多少，是**丙**。
3. **动作规模与自车几乎相同（甲）。** 任一中心的候选池都是"锚点前有有效帧的全部对象，去掉中心自己"，所以 N、L、n_occ 与同窗自车完全相同。实测：30,763 条非自车记录的 `n_valid_slots` 全部等于同窗自车。
   - 每窗抽一个中心（2,742 窗）：总动作数 Σ(1+n_occ+14·L) = **1,683,374**。
   - 自车账本为 1,688,922，差 5,548，差额全部来自 173 个没有合格目标的窗口。
4. **主要成本在工程，不在算力（乙）。**
   - `cache_build` 与 `native_rows` 把"中心 = sdc"写死在多处，需要改代码或新写一个"指定中心"的路径。
   - 账本和打分本身与中心无关，只换输入即可。
   - 描述量与跨种子脚本里写死了种子 2、3 的自车 SHA 和对账目标，`cl152_desc` 还有 783 层、"ego v0"层和"30 帧必须全有效"的断言。这些要靠包装脚本加少量改动处理。
   - 算力：每颗种子账本约 25–45 分钟 GPU（实测范围），其余各步合计约 0.5–1 小时 CPU。磁盘约 29 GB，放 `/home`（剩约 5.9 TB）。
5. **主要风险（供登记写清）：**
   - (a) 合格条件以未来为条件（上面第 2 点）。
   - (b) 评分时域：B6 的 30,763 条里有 1,800 条（5.85%）30 帧掩码不全有效。每窗抽一个后会有多少窗受影响，是**丙**；按比例粗估约 160 窗（乙）。
   - (c) 自车在非自车窗口里是普通上下文对象：42% 的中心把自车放在 S0 里，其余情况下自车是候选。自车能否被删除或换入，需要审查方决定。
   - (d) "指定中心"单中心重算时，地图多段线可能因并列而排序不同。自车缓存里有 68/2,915 窗遇到这种情况，退到原生多中心模式才逐位通过；原生模式会读 `object_summary`。
   - (e) 241 当前两张卡各有 WOMD 训练（10,258 MiB）和他人进程（约 4.5–4.8 GiB），利用率 98% / 87%，共卡时的用时只能给范围。

---

## 1. 非自车目标从哪里来

**选取方式（甲）**
- `cl178_b6.py:73–91`：自车 = cache_v2 中 2,915 个窗口绑定的 H5 组（meta 的 `h5_group`、`sdc_id`）；非自车 = provenance 里**其余全部组**。脚本断言计数 33,678 = 2,915 + 30,763，且非自车的 `center_objects_type` 全为 1（`cl178_b6.py:43`、`:95–106`）。
- 这些组由 CL133 写入器一次生成（`REPORT_CL133.md` 第 9、50–54 行）：
  - 读取配置 `autobot_read_config.json`（`c9986209…`，即绑定值）里 `only_train_on_ego: false`、`object_type: ["VEHICLE"]`、`past_len 21`、`future_len 60`、`max_num_agents 15`。
  - `preprocess` 在 `tracks_to_predict` 为空时调用 `trajectory_filter`（`base_dataset_provenance_cl133.py:323–337`）。
  - `get_interested_agents` 再只留锚点帧有效、类型在 `object_type` 里的对象（`:659–681`）。
- 所以 B6 的非自车记录 = dev H5 里通过 `trajectory_filter`、锚点有效的 VEHICLE 非自车中心。这就是派发说的"符合训练目标条件"。
- CL133 的 B1 豁免只对 `k == sdc` 生效（`B1_EXEMPTION.diff`）。因此非自车的合格条件与训练所用写入器 `8eb457b6` 相同。CL133 报告第 101 行也记录了：新旧 H5 的非自车记录集合完全相同。

**每窗分布（甲，#254，只读 provenance 与 cache meta）**

| 量 | 值 |
|---|---|
| provenance 行数 | 33,678（字段：`center_objects_id`、`group_name`、`n_valid_slots`、`scenario_id`、`slot_object_ids`） |
| 每窗恰有 1 条自车行 | 2,915 / 2,915 |
| 每窗非自车数 k_w | 0 个：**173** 窗；1 个：189 窗；q25 4，**中位数 9**，均值 10.553，q75 15，**最大 65**；合计 30,763 |
| k_w ≥ 1 的窗口 | 2,742，覆盖 40 / 40 天、146 / 146 条 recording（丢掉 k_w = 0 的窗口不会丢掉任何一天） |
| 同一场景内中心 ID 重复 | 0 |
| H5 里的 `center_objects_id`、`scenario_id` 与 provenance 不一致 | 0 |
| 中心类型 | 全为 1（VEHICLE），30,763 |
| 中心锚点帧有效 | 30,763 / 30,763 |
| 中心的历史有效帧数（`obj_trajs_mask[0]`，21 帧） | 21 帧：26,321（85.6%）；1–20 帧：4,442，每档约 180–260 条 |
| 锚点速度（`center_objects_world` 第 7、8 列） | 中位数 3.18 m/s，q25 **0.0**，最大 23.0 |
| 到自车的锚点距离 | 最小 2.81 m，中位数 40.1 m，最大 83.6 m |

完整分布见 `s0_stats.out`。

**能否在打开真值之前得到**
- 能得到"哪些对象合格"这份清单（甲）：provenance 与 H5 组名已经物化，读它们不涉及 `center_gt_trajs*`。
- 但合格判断本身用了未来信息（甲）：
  - `valid_ratio` 按整条轨迹（81 帧）的有效帧数计算（`base_dataset_provenance_cl133.py:1012`；`scenario_description.py:367`、`:379`）；
  - `moving_distance` 按整条轨迹全部有效帧的位移之和计算（`:1014–1015`；`scenario_description.py:363–366`）。
  - 侧证：合格中心里至少 25% 锚点速度为 0，它们要靠锚点以外的移动（过去或未来）才过了 2 m 的条件。
- **丙**：
  - 有多少合格对象是因为未来的移动或有效帧才合格，需要读未来轨迹，我没有读。
  - 生成 dev 场景文件的 scenarionet 版本里 `object_summary` 的定义，是否与我读的本机副本 `f4b440f4…` 一致，没有核对。核对需要打开场景 pkl，pkl 里含未来轨迹。
- 写入器还有一个副作用（甲，`REPORT_CL133.md` 第 125–134 行）：凡是通过过滤的对象，第 80 帧（未来第 60 帧）的有效位会被清零。这只影响未来最后一帧，不在 30 帧评分时域内。

## 2. 以非自车为中心的输入如何构造

**B6 的 `generic_forward`（甲，`cl178_b6.py:147–159`）**
- 直接读该 H5 组的 `obj_trajs`、`obj_trajs_mask`、`map_polylines`、`map_polylines_mask`、`track_index_to_predict`。不做任何重算，也没有动作。
- 33,678 条记录按组名排序，每 128 条一批，**一个批次里混有不同窗口**。

**这些张量是怎么来的**（写入器 `get_agent_data`，`base_dataset_provenance_cl133.py:543–657`；自车与非自车走同一段代码）

| 步骤 | 做法 | 行号 |
|---|---|---|
| 坐标变换 | 平移到中心对象锚点的 (x, y, z)，按其航向旋转，速度一起旋转 | `:550–555`、`:683–715` |
| 候选范围 | 只留锚点前至少有一个有效帧的对象 | `:607–612` |
| 最近 K | 按锚点帧到中心的距离 argsort 取前 15；锚点帧无效的对象距离设为 1e10，排在最后 | `:627–630` |
| 目标位置 | 中心距离为 0，排第 0 槽；`track_index_to_predict` 恒为 0 | `:642` |
| 地图 | 以中心前方 30 m 为参考点取最近多段线 | `center_offset_of_map`，`:744–795` |

- 实测：30,763 条非自车的 provenance 第 0 槽全部是中心本人（#254 `slot0_is_centre`）。CL133 的自检对全部 33,678 组也通过（`REPORT_CL133.md` 第 54 行）。

**目标是否出现在自己的上下文里**
- 只在第 0 槽出现一次，不会作为另一个非目标行重复出现。
- AutoBot 适配器从第 0 槽取 `ego_in`，`agents_in` 包含全部 15 槽（`model_adapter.py:34–43`）。这一点自车与非自车相同。

**与自车窗口构造的不同**

| 方面 | 自车 | 非自车 | 影响 |
|---|---|---|---|
| one-hot 第 4 通道（"是 sdc"） | 在第 0 槽 | 在自车所在的槽（42% 的中心把自车放在 S0 里），或不在 S0 里 | 甲：模型只用 xy 和掩码（`model_adapter.py:39–42`），**不影响模型输入** |
| 过滤 | B1 豁免移动距离条件 | 必须满足 ≥ 2 m | 两类目标的选择条件不同 |
| 批次 | B6 主路径重建账本第一批（S0 加 127 个动作，不混窗口） | 通用路径，128 条混窗口 | 非自车实验若走账本，S0 会与 B6 记录有批次组成造成的差异（A4 容差 1e-3 m；B6 实测自车约 0.03 mm）。与 CL178 `records.csv` 对账只能用批次容差，不能用 T5 |
| 历史帧 | 窗口表 `ego_hist_valid_frames` 多为 21 | 14.4% 不足 21 帧，最少 1 帧 | 见第 6 节 |
| 30 帧掩码 | 全部有效（`cl178_b6.py:286–295` 断言过） | 1,800 / 30,763 不全有效 | 见第 6 节 |

## 3. 工具链需要改什么

本机 `cl131` 包的 `tools_sha256` 实测为 `914a27ae…6c26`，与 cache_v2 头部绑定值一致，所以下面的行号对应 241 上实际在用的版本。

| 文件:行 | 写死的内容 | 改法 | 类别 |
|---|---|---|---|
| `common.py:150–152` `window_id(rec, anchor, track='ego')` | 默认 track = 'ego' | 传 `track=<中心 ID>` 即可，主键格式本来就留了这一位 | 只换输入 |
| `cache_build.py:77–90` `read_window_list` | 调用 `window_id` 时不传 track，恒为 `…|ego` | 窗口表加中心列，或另写读取函数 | 改代码 |
| `cache_build.py:168` `sdc = scene['metadata']['sdc_id']` | 后续全部以 sdc 为中心 | 改为参数"中心 ID" | 改代码 |
| `cache_build.py:171` `NR.count_pool(hist, sdc, PAST)` | 池子去掉 sdc | `count_pool` 本身按传入 ID 排除（`native_rows.py:164–175`），传中心 ID 即可，自车会自动进入池子 | 只换输入（调用处要改） |
| `cache_build.py:174–186` | 按 `center == sdc` 找 provenance 行，断言 `slot_ids[0] == sdc` | 改为中心 ID | 改代码 |
| `cache_build.py:189–191` 先用 `centers='ego'`，再用 `'native'` | `'ego'` 模式靠 `only_train_on_ego` 把 sdc 设为唯一中心（`native_rows.py:137–141`） | 两种选择：<br>(i) 直接用 `'native'`，把中心 ID 传进 `recompute`（`native_rows.py:150` 按传入 ID 找记录），这样无需改动，但原生中心集合是按 `object_summary`（含未来信息）选出来的；<br>(ii) 新写"指定中心"模式：往只含历史的场景元数据里放 `tracks_to_predict={中心}`，走 `preprocess` 第三分支（`base_dataset_provenance_cl133.py:338–345`），不读 `object_summary` | (i) 只换输入；(ii) 新写 |
| `cache_build.py:211` `pool = [o for o in order if o != sdc]` | 去掉 sdc | 改为去掉中心 ID | 改代码 |
| `cache_build.py:117–138` `object_features` 与 `ego_features` | 计算都基于第 0 槽和中心坐标系，本身对任意中心成立 | 只有字段名 `ego_speed_t0_mps` 等是自车命名，可以照用 | 只换输入（命名） |
| `native_rows.py:129–161` `recompute` | 参数名叫 `sdc_id`；`'ego'` 模式只能以 sdc 为中心 | 见上面两种选择 | 改代码或新写 |
| `semantics.py` 全文 | 没有写死自车：`check_identity` 收 `center_id`（`:223–242`），中心永远是第 0 槽 | 无 | 无需改动 |
| `ledger.py:55–60`、`:85–87` | 中心取 `slot_ids[0]`，断言 `track_index == 0` | 无；主键从缓存来 | 只换输入 |
| `ledger.py:185–199` `align` | 要求两份账本基于同一个缓存，动作身份相同 | 两颗种子共用一份非自车缓存；抽样规则必须与种子无关 | 只换输入 |
| `scoring.py:55–71` `H5Truth` | 按 meta 的 `h5_group` 找组 | 非自车缓存 meta 里存非自车组名即可 | 只换输入 |
| `scoring.py:79–82` | 30 帧不全有效就记为不可评分 | 取决于有效性规则：若规则是"不全有效就放弃该窗"，不用改；若要按有效帧评分，就要改 | 视规则而定 |
| `scoring.py:153` | 写出 `ego_speed_t0_mps` 列 | 命名问题 | 只换输入 |
| `cl152_desc.py:44–51` `REGISTERED`（actions、windows SHA）、`CL151` 对账常数 | 种子 2 的自车值 | 照 CL167、CL182 的包装脚本做法替换（`REPORT_CL167.md` 第 22 行） | 只换输入（包装） |
| `cl152_desc.py:87–97` `load_783` | 用 `…|ego` 拼窗口 ID | 非自车 ID 下 `in783` 恒为 0，783 层（`:438–439`）没有意义 | 改代码（去掉或中性化） |
| `cl152_desc.py:202` | 不全有效直接抛 `InvariantFailed` | 同 `scoring.py:81` | 视规则而定 |
| `cl152_desc.py:235`、`:434–437` | 读 `ego_speed_t0_mps`，层名 "ego v0" | 数值是第 0 槽（即中心）的速度，含义变成"中心 v0" | 改标签 |
| `cl169_store.py`、CL155/158 包装 | 按窗口与动作身份建库；SHA 现算 | 本次没有逐行审计 CL155/158 本体（派发没有列出） | 丙 |
| `cl172_run.py`、`cl172_analysis.py`、`cl172_sampler.py`（`e4afc1bb`，已绑定） | 抽样器的子流键是 `"20261113|<model>|<window_id>|<design>|<m>"`（`cl172_sampler.py:5`、`:23–26`） | 窗口 ID 一换，随机流就换，但抽样器文件不用动；`cl172_run` 按 `windows.csv`、store 运行 | 只换输入 |
| `cl168_cross.py:32–45` `REGISTERED`、`RECON` | 种子 2、3 的自车 SHA 和 H̄、H̄^del 目标 | CL189 的 `wrap_cl168.py` 已经实现"替换 registered/recon 后调 `main(argv, registered, recon)`"（`wrap_cl168.py:132–147`） | 只换输入（包装） |
| `cl176_cross.py:29–46` `REGISTERED`、`TARGET`、`SAME_A_TARGET` | 自车值 | `wrap_cl176.py` 同理 | 只换输入（包装） |
| 窗口数 2,915 | 有的脚本只写在说明文字和注释里（如 `cl176_cross.py:7`、`:293`）；有的写死在计数断言里（`cl178_b6.py:43`） | 非自车只有 2,742 窗，用到的脚本要换成参数 | 改代码（少量） |
| 已有的 `predictor_quality.py:24–27` `nonego_forward` | 旧的非自车前向，排除 sdc，没有动作 | 可作参考，不必用 | — |

**小结（乙）**
- 只换输入：账本、打分本体、跨种子（经已有包装）、可加性。
- 需要改代码或新写：缓存（中心参数、池子、provenance 行选取，以及"指定中心"重算），还有描述量的 783 层、v0 标签、30 帧断言。
- 打分和描述量是否要改，取决于有效性规则。

## 4. 候选与动作规模（不读真值）

- **L、n_occ 与中心无关（甲，代码加实测）**
  - 池子 = 锚点前有有效帧的全部对象减去中心（`native_rows.py:164–175`；写入器 `:607`）。中心锚点有效，自然在"有效对象"里，所以对任一中心，池子大小都等于"有效对象总数 − 1"，即同窗自车的 N_w。
  - #254 的三项实测：
    - 30,763 个中心全部在同窗自车的 S0（10,300）或自车候选（20,463）里，"两者都不在"的为 0；
    - `n_valid_slots` 与自车相同：30,763 / 30,763；
    - 自车在非自车中心的 S0 里：12,981；不在：17,782，这些情况下自车是候选。
  - 满出（L > 0）的窗口在 K = 14 时 S0 必满，与自车相同。
- **每窗一个中心时**

| 量 | 值 |
|---|---|
| 有中心的窗口 | 2,742 |
| L 的分布（这 2,742 窗） | 最小 0，q25 13.25，**中位数 34**，均值 42.82，q75 58，最大 292 |
| 其中 L = 0 | 316 窗：只有 S0 和删除，没有替换 |
| Σ(1 + n_occ + 14·L) | **1,683,374**（自车账本 1,688,922，为其 99.67%） |
| 自车全部 2,915 窗按同一公式重算 | 1,688,922，与账本一致 |

- 不同抽样规则下（第 7 节），只要规则只决定"抽谁"、不另外去掉窗口，动作数都是 1,683,374。规则若加了只用历史信息的限制，则会去掉部分窗口：R3 为 1,680,800，R4 为 1,650,790。
- **丙**：L 是由 N 推出的。N 本身的逐窗相等，要在新缓存构建时由 `|E| == L` 断言（`cache_build.py:226–227`）实际核对。

## 5. 算力与时间

**自车各步实测（甲）**

| 步骤 | 种子 2 | 种子 3 | 种子 1（与 WOMD 共卡） | 来源 |
|---|---|---|---|---|
| cache_v2 构建（与种子无关，CPU） | 19:42，2,357,324,640 B | — | — | `REPORT_CL135.md` 第 164、167 行；#254 `du` 2,357,324,640 |
| 账本（GPU，批 128） | 35:47 | 25:15.6（空卡） | **45:02.7**（卡上另有 2 个进程，约 13 GiB） | CL135 第 300 行；CL165 第 85 行；CL181 第 94 行 |
| 账本磁盘 | 12,452,154,388 B | 同 | 12.45 GB | #254 `du`；CL165 第 111 行 |
| 打分 `cl131.scoring`（CPU） | 10:01 | 4:55 | 8:05 | CL151 第 56 行；CL167 第 33 行；CL182 第 35 行 |
| `actions.csv` | 473,660,475 B | 474,254,138 B | 474,028,085 B | CL151 第 77 行；CL167 第 248 行；CL182 第 48 行 |
| 描述量 `cl152_desc`（CPU） | 7:24 | 3:06 | **18:05**（CPU 共用） | CL152 第 187 行；CL167 第 224 行；CL182 第 77 行 |
| 回放库 store（读真值） | 2:48 | 2:43 | — | `cl169…/results/store/store_s*.time` |
| store 文件 | — | — | 148,887,916 B | CL182 第 252 行 |
| 可加性 `cl172_run`（每遍） | 7:04 / 6:52 | 7:54 / 8:13 | — | CL172 第 28 行 |
| 跨种子 `cl168_cross` | 8.15 s | | | CL168 第 7 行 |
| 跨种子 `cl176_cross` | 1.25 s / 1.31 s | | | `cl176…/results/r*.time` |

**非自车版本的估计（乙），两颗种子**

- **缓存**（一次，两颗种子共用）：自车为 19:42。非自车版本如果走"原生多中心"模式，每个场景要按全部约 11.6 个中心处理地图，用时可能明显增加；如果新写"指定中心"模式，用时应与自车相近。我估计 0.3–3 小时，**丙**，需要几个窗口的实际计时才能收窄。磁盘约 2.4 GB（乙，动作结构相同）。
- **账本**：每颗种子动作数为自车的 99.67%。按实测，空卡约 25 分钟，共卡约 45 分钟。两颗种子可以分别放 GPU0、GPU1 并行（CL178 先例）。账本进程约 4.4 GB 显存，现在每张卡空闲约 17.5 GiB。磁盘每颗约 12.4 GB。
- **打分、store、描述量、可加性（两遍）、跨种子**：每颗种子合计约 25–45 分钟 CPU，共卡时可能更长（CL182 描述量是平时的 2.4–6 倍）。磁盘每颗约 0.65 GB。
- **合计**
  - 计算：缓存 0.3–3 h，加上每颗种子约 1–1.5 h，并行时墙钟约 2–4.5 h。
  - 磁盘约 2.4 + 2 × 13.1 ≈ **29 GB**，放 `/home`（#254 `df`：剩 5,915,903,004,672 B）。
  - 不要放 `/mnt/evo`：已用 88%，只剩 243,399,983,104 B。
- **无法精确估计的部分（丙）**
  - 241 现状（#254，10:54）：GPU0 和 GPU1 各有一个 WOMD 训练进程（PID 835080、1108797，各 10,258 MiB）和 waynecheng191 的进程（4,842 / 4,476 MiB），利用率 98% / 87%。
  - 账本与 WOMD 训练抢 GPU 时，双方各慢多少没有测过。CL181 只给出了账本一侧约 1.8 倍的例子。
  - CPU 步骤受同机负载影响很大（3 到 18 分钟都出现过）。
  - 他人进程随时会变。
  - 新写的缓存路径开发和测试所需的人工时间，不在上面的计算时间里。

## 6. 身份与有效性风险（建议规则供选，不作决定）

| 风险 | 事实 | 可选规则 |
|---|---|---|
| **目标身份** | 中心 ID 是 provenance 的 `center_objects_id`，场景内不重复（甲，重复 0）；H5 组名与 ID 一一对应（不一致 0） | I-1：窗口主键 = `recording_id|anchor_us|<中心 ID>`（`common.window_id` 的第三位）；缓存 meta 存 `h5_group`、`center_id`、`sdc_id`，构建时逐窗断言三者与 provenance、H5 一致 |
| **目标不进入自己的候选或上下文** | 写入器只在第 0 槽放一次（甲）；`semantics.check_identity` 已拒绝"候选 = 中心"（`semantics.py:236–238`） | I-2：池子与候选显式排除中心 ID（替换 `cache_build.py:211` 的 sdc），保留 T4 |
| **自车在非自车窗口里的角色** | 自车在 S0：12,981 / 30,763；其余情况下是候选（甲）；模型输入不含 sdc 标志（甲） | E-a：自车当普通对象，可被删除、可被换入（动作数如第 4 节）<br>E-b：自车不得作 o 也不得作 i（动作数会变，需要重算）<br>E-c：照 E-a 计算，另报"涉及自车的动作"分层 |
| **缓存键** | `shard_key = sha256(window_id)[:24]`（`common.py:155–156`）；缓存头部绑定 `tools_sha256`（`cache_build.py:287`） | I-3：新目录、新头部（加"中心规则"字段与抽样规则 SHA）；两颗种子共用同一份缓存（`ledger.align` 的要求） |
| **T1 逐位**（缓存 S0 = H5） | 自车有 68 窗在单中心模式下只差多段线并列顺序，退到原生模式才通过（甲，`REPORT_CL135.md` 第 61 行）；原生模式会读 `object_summary`（未来派生，只用来定中心集合，不进张量） | T-a：只用"指定中心"模式，T1 不过就放弃该窗（计数）<br>T-b：允许退到原生模式（与自车缓存同口径），登记写明原生模式读 `object_summary`<br>是否会出现以及出现多少，都是**丙**，要构建时才知道 |
| **评分时域**（+0.1–3.0 s，30 帧） | 自车 30 帧全有效（甲）；非自车 1,800 / 30,763 = 5.85% 不全有效，30 帧全无效 0 条（`REPORT_CL178.md` 第 1 节）；抽中的中心里有多少不全有效是**丙**，粗估约 160 窗（乙） | V-a：先按与收益、未来都无关的规则抽一个；30 帧不全有效就把该窗记为无效，不补抽，报计数（`scoring.py:81` 和 `cl152_desc.py:202` 不改，但后者要从抛错改为记 NA）<br>V-b：抽样前先把候选限制在 30 帧全有效的对象里（不读位置，只读未来有效位）；这样补抽不会丢窗，但抽样会依赖未来有效位<br>V-c：照抽，按有效帧评分（与 B6 同口径）；`scoring.py`、`cl152_desc.py` 要改，D、H 的时域会不一致<br>V-d：V-a 加放弃条件（见下） |
| **历史不足** | 中心历史有效帧 < 21 的占 14.4%（甲） | 照收（与训练条件一致）；或只收 21 帧全有效的（规则 R3）；或另报分层 |
| **对账** | 抽中中心的 S0，与 CL178 `records.csv` 是同一输入、不同批次（甲） | 对账容差按 A4 批次容差（1e-3 m），不按 T5；或照 CL178 的做法重建"主路径" |

**建议写进登记的放弃条件（审查方选阈值）**
- 有中心的窗口少于预定数，或丢掉某一天；
- 无效窗（V-a）超过预定比例；
- 缓存的 T1 或 `|E| == L` 断言有任何一窗不过（按 T-a / T-b 处理）；
- 两颗种子的动作身份不一致（`ledger.align` 失败）。

## 7. "每窗抽一个"的候选写法

在 #254 上对全部 2,915 窗计算。只用 provenance、cache meta 和锚点帧及以前的 H5 字段；列出的都是计数和描述量，没有收益。

| 规则 | 确定性写法 | 有中心的窗口 | 动作数 | 抽中者到自车距离中位数 | 抽中者在自车 S0 里的比例 | 历史 21 帧的比例 | 优点 | 缺点 |
|---|---|---|---|---|---|---|---|---|
| **R1** | 合格非自车中取 `SHA-256("cl225|"+window_id+"|"+center_id)` 最小者，并列按 ID 字节序 | 2,742（没有合格目标 173） | 1,683,374 | 40.7 m | 44.5% | 86.0% | 与收益、种子、几何都无关；分布接近全部合格对象（全体中位数 40.1 m、在自车 S0 里 33.5%、21 帧 85.6%）；可复算 | 抽中的多是远处车辆，与自车的交互弱；前缀字符串要在登记里固定 |
| **R2** | 取锚点帧离自车最近者，并列按 ID 字节序 | 2,742 | 1,683,374 | **12.5 m** | **88.7%** | 96.6% | 只用锚点位置，与收益无关；目标与自车场景强相关，便于和自车结果对照 | 偏向近处、历史完整的车辆，不代表全部非自车；88.7% 的中心本来就在自车上下文里，与自车的动作重叠多；实测没有完全并列（0），但要预先写并列规则 |
| **R3** | R1，但只在历史 21 帧全有效的合格对象中抽 | 2,716（没有合格目标 199） | 1,680,800 | 37.9 m | 47.3% | 100% | 去掉历史不全的目标，输入质量与自车接近；仍与收益无关 | 多去掉 26 个窗口；合格条件又加了一层 |
| R4（对照） | R1，但排除在自车 S0 里的对象 | 2,206（没有合格目标 709） | 1,650,790 | 51.9 m | 0% | 79.3% | 与自车实验的动作重叠最少 | 少 536 窗，偏向远处；不建议，只作对照 |

- 四个规则都保留了 40 天、146 条 recording。
- R1 与 R2 抽中的窗口集合相同，所以 L 的分布也相同：中位数 34，L = 0 的 316 窗。
- **没有合格目标的窗口**：173（R1、R2）；用 R3 是 199，用 R4 是 709。
- 抽中的中心里有多少 30 帧不全有效，三种规则都是**丙**。

---

## 8. 本次写入与调用

- 本目录新写：
  - `s0_readonly_stats.sh`（`aa5c52c4…`，即 #254 的 request）
  - `s0_stats.out`（`d3a9fb62…`）
  - `s0_stats.err`（0 字节）
  - 本报告
  - `SHA256SUMS_CL225.txt`
- **本目录以外**：
  - 日志：`ssh_log.py` 按惯例把 #254 写进 `cl131_post_seed2_tools/phase_b/ssh_log/0254_10.4.42.241/`，并在 `index.jsonl` 追加一行。这是该包装器固定的行为，不是另外写的文件。#254 的 request、stdout、stderr、meta 的 SHA 见下表。
  - 语法检查：抽出内嵌 Python 做语法检查时，在本机用户临时目录写过一个临时文件 `cl225_check.py`，不在 T5 里。
- 241：没有写文件，没有起停进程，没有动 WOMD 训练与 `nvidia-cuda-mps-server`，没有用 sudo。

## 9. 读过的文件及 SHA

| 文件（T5 相对路径，另注明者除外） | SHA-256 |
|---|---|
| `cl225_nonego_feasibility/PROMPT_CL225_nonego_feasibility.md` | `60a80bc6b20b7041e9cb40fcd2baadc5a88459275b7666ea85cde0fde987e469` |
| `cl224_policy_label_variants/RULINGS_2026-11-16_0851_label_variants_and_nonego.md` | `4ff820e1907c219a3a9ec2a01ee9e034e1af5cb04a06313af7162245940e8970` |
| `cl178_b6_ego_vs_nonego/cl178_b6.py` | `ad152d17a84eff6983999817a932c8e1cc4f05a0f99ed749408f31a296bba495` |
| `cl178_b6_ego_vs_nonego/REPORT_CL178.md` | `4d5ed9573bf6c1bce29da967a948c027e1f1261a7111aca80237b5824125945f` |
| `cl178_b6_ego_vs_nonego/results/s2/run1.time` | 只读计时 |
| `cl133_dev_to_241_and_783/tools/base_dataset_provenance_cl133.py` | `651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7` |
| `cl133_dev_to_241_and_783/B1_EXEMPTION.diff` | 只读 |
| `cl133_dev_to_241_and_783/REPORT_CL133.md` | `8d1bbe7858178109c48bfffeadc0242116b5c7b6c417f31341a67490f3ca419b` |
| `cl133_dev_to_241_and_783/deploy/inputs/autobot_read_config.json` | `c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103` |
| `task_D_v0_48_streaming_feasibility/sources/metadrive/scenario/scenario_description.py`（本机副本） | `f4b440f479bd022e22f69f4dba19ba66d01d0559f1892147e18ec391ceacacdf` |
| `cl131_post_seed2_tools/tools/cl131/common.py` | `26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa` |
| `cl131_post_seed2_tools/tools/cl131/semantics.py` | `ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289` |
| `cl131_post_seed2_tools/tools/cl131/cache_build.py` | `b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3` |
| `cl131_post_seed2_tools/tools/cl131/native_rows.py` | `a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa` |
| `cl131_post_seed2_tools/tools/cl131/ledger.py` | `45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5` |
| `cl131_post_seed2_tools/tools/cl131/scoring.py` | `3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231` |
| `cl131_post_seed2_tools/tools/cl131/model_adapter.py` | `24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb` |
| `cl131_post_seed2_tools/tools/cl131/predictor_quality.py` | `e49f026fc27575b713547537ebb0c34b03a3a4e4fd23c5e737001e0593f5db4e` |
| `cl131_post_seed2_tools/tools/cl131/` 包整体 `tools_sha256` | `914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26`（= cache_v2 头部绑定值） |
| `cl131_post_seed2_tools/phase_b/ssh_log.py` | 只读用法 |
| `cl152_seed2_oracle_descriptives/cl152_desc.py` | `072fa085b7e8fe954778b7593d1cc9791fbf472b5cb209f978f1d754d5905e59` |
| `cl172_additivity_and_cheap_estimators/cl172_run.py` | `33310765ebf7c760e2b43209b7cb0bfe3d36da2ecc7dd99a6413ca333a78c449` |
| `cl172_additivity_and_cheap_estimators/cl172_analysis.py` | `60965bf642cfe674b2268a7f3ab4c124f09b9b0658bae2557cbe2172f7ee6b0f` |
| `cl172_additivity_and_cheap_estimators/cl172_sampler.py` | `e4afc1bb0156cb2c395bb818ec3bb036c5ed1d3eedc1bf063f015c3712399d08` |
| `cl168_cross_seed_s2_s3/cl168_cross.py` | `ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902` |
| `cl176_cross_seed_additivity/cl176_cross.py` | `20dabc5ac06602f08116a4d72be4981822ed92b9020c1e6b46f78057f0abfc0d` |
| `cl169_seed3_posthoc_replication/cl169_store.py` | `cfdd44d38d3f333d6e9de1602de4deee549ecbe1ae4d3cc7f5da5dd26914c959` |
| `cl189_cross_seed_wrappers/wrap_cl168.py` | `2396758924f8eb9dc1498192686e6959fa76d8d3f36faa244618acf0064d5301` |
| `cl189_cross_seed_wrappers/wrap_cl176.py` | `73866feb3d791da302740d5d19af0adf165c57a78e8d34d688c072a647ce1dbf` |
| `cl189_cross_seed_wrappers/REPORT_CL189.md` | `a4818de571b713cb38b5b8d99f671dc66ff07b6549deee9c664154aff50164f2` |
| `cl135_seed2_formal_labelfree/REPORT_CL135.md` | `0f5ac15aa2dfee736d65f3f20d948a76fdbc5445ab0cfb9ba13969dd08a5d974` |
| `cl135_seed2_formal_labelfree/results/s3_cache_v2_windows.csv`（只看表头） | `5455716dcd09b5b047338b2b759d1fa757b8e05da8fc504680c8c105078cd580` |
| `cl165_seed3_formal_labelfree/REPORT_CL165.md` | `0969b912ecdc1455b16a81024e07fbffac5948eba27c252abe45c5c52c6440cc` |
| `cl151_seed2_dev_scoring/REPORT_CL151.md` | `94d77ab9f065f38fdec9d0881fa837686654a753d7c290fb15b29efcd4061f36` |
| `cl152_seed2_oracle_descriptives/REPORT_CL152.md` | `dafd75a5535648be0eb5f9871ffb3fbb3d3c6e927de3e6db7add677fd2ceeebd` |
| `cl167_seed3_scoring_and_descriptives/REPORT_CL167.md` | `206ef91b27ddb77fc5112517101221cedcf5990b01cf0a4b4fde56496b928e35` |
| `cl169_seed3_posthoc_replication/REPORT_CL169.md` | `6237b372d9bb1bb8b53d2c2cd3eb5179470082d918208ed40437fa72515556b8` |
| `cl169_seed3_posthoc_replication/results/store/store_s*.time`、`results/s3/*.time` | 只读计时 |
| `cl172_additivity_and_cheap_estimators/REPORT_CL172.md` | `4e71e829470c9b4253ba96df60bed892b9f97afcad91fe2a237e70573ab0df83` |
| `cl168_cross_seed_s2_s3/REPORT_CL168.md` | `db732e331bca89b1a605b064d09872137fe3a5ccc28587a1fe0de8ba1f262dce` |
| `cl176_cross_seed_additivity/REPORT_CL176.md`、`results/r*.time` | `076dcd28ae433d816763fad11a27c30fa8216846a1882cf2476ec64af2aae073` |
| `cl181_seed1_labelfree_and_gate/REPORT_CL181.md` | `9c0f4f728d99de701aba8fed0c61e6563825aae626a379a75171c108c92020b2` |
| `cl182_seed1_scoring_store_b6/REPORT_CL182.md` | `9284754f3b6c3e3d210fd8224ce70e2701b0b709e143a8c8edcb313f71744b79` |
| 241：`…/dev_cl133/h5_b1/provenance.jsonl` | `06a8e24cda9a623c5c0ded4a8622e1837abcf58184be564c848903185f8e3173`（#254 实测，= cache 头部绑定值） |
| 241：`formal_s20261007/cache_v2/HEADER.json` | `b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002` |
| 241：`formal_s20261007/cache_v2/WINDOWS.jsonl` 及 2,915 个 meta json（`load_window` 逐个按 SHA 核对） | `0cf183635e72775fd0af649e20944f0ecfd4889335539ca3cc54add5ae5abc57` |
| 241：`…/h5_b1/0.h5`（只读五个白名单字段） | `ab698b23…`（CL133 值；本次没有重算整个文件） |
| ssh_log #254：request / stdout / stderr / meta | `916a3113…a97cf` / `c34b6346…0bee` / `e3b0c442…b855` / `754b5ece…8d00` |
