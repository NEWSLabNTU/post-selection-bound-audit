# R2 时间轴绑定（冻结 2,915 锚点范围内的 T/R）

由 `scripts\analyze_cl82.py` 生成；每条引用行均由脚本按全 SHA 重读源文件并核对行文本。服务器端同名文件的 SHA 由预检 `bound_sources` 核对（见 CL82_REPORT.md §3）。

## 1. 推导值

| 量 | 值 | 推导 |
|---|---|---|
| `starting_frame` | 0 | 读取配置 `starting_frame`；E 第 412 行 `ds.starting_frame = 0` |
| `past_len` / `future_len` | 21 / 60 | 读取配置；E CONFIG 第 41 行 |
| `trajectory_sample_interval` | 1 | 读取配置（=1：模型不再抽帧） |
| `current_time_index`（模型窗内） | 20 | c190bd89 第 315 行 `past_len - 1`（执行副本 8eb457b6 第 320 行相同） |
| `ending_frame` | 81 | c190bd89 第 162–164 行 `starting_frame + past_len + future_len` |
| 锚点的场景帧索引 | 20 | `starting_frame + current_time_index`（第 187 行切片 `[starting_frame:ending_frame]`，前提：场景长度 ≥ `ending_frame`，否则第 186 行在前端补零、索引平移） |
| 历史窗（含锚点，21 帧） | 场景帧 0–20 | `[starting_frame, 锚点]` |
| 未来窗（60 帧） | 场景帧 21–80 | `锚点+1 … ending_frame−1` |
| 评分窗（协议 +0.1–3.0 s，30 帧） | 场景帧 21–50 | 锚点 +1…+30（Δ = 0.1 s） |
| T 函数输入窗（51 帧，[−2 s, +3 s]） | 场景帧 0–50 | `锚点 − ego_eval_anchor_index` 起 `ego_eval_total_frames` 帧；函数内锚点索引 20 = 场景帧 20 |
| 采样间隔 | 0.1 s | 场景 `metadata.ts` 逐场景核对（下表）；T 函数 `model_observation_interval_us` 100,000；时间戳规则 `[idx-40:idx+121][::2]`（20 Hz 源每隔一行） |

## 2. 逐场景闭合核对（R2 实读，2,915 个）

| 核对项 | 结果 |
|---|---|
| 场景 SHA = manifest | 2915 / 2,915 |
| 读前读后 stat（size、mtime、inode）不变 | 2915 / 2,915 |
| `metadata.scenario_id` = manifest（= cbound `start_token`，即首帧 token） | 2915 / 2,915 |
| ego `valid` 长度分布 | {81: 2915} |
| 全部轨迹 `valid` 长度集合分布 | {'[81]': 2915} |
| `metadata.ts` 长度分布 | {81: 2915} |
| `ts[0:81]` 相对 0.1 s 网格最大偏差 | 0 s |
| cbound：锚点 − 首帧时间（µs，min / max） | [1991294, 2002210] |
| cbound：锚点 − 首帧在 2 s ± 25 ms（半个 20 Hz 间隔）内 | 2915 / 2,915 |
| 时间轴闭合（以上逐场景条件全部成立） | 2915 / 2,915 |

闭合不成立的场景不计算 T/R（CSV 中 `T_in` 为空并写明原因），不以任何替代位置计算。

## 3. 引用行（脚本核对）

| 项 | 文件 | SHA-256 | 行 | 原文 |
|---|---|---|---:|---|
| read config starting_frame | `T5\task_D_v0_47_scene_structure_readonly\autobot_read_config.json` | `c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103` | 37 | `"starting_frame": 0,` |
| read config past_len | `T5\task_D_v0_47_scene_structure_readonly\autobot_read_config.json` | `c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103` | 34 | `"past_len": 21,` |
| read config future_len | `T5\task_D_v0_47_scene_structure_readonly\autobot_read_config.json` | `c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103` | 6 | `"future_len": 60,` |
| read config trajectory_sample_interval | `T5\task_D_v0_47_scene_structure_readonly\autobot_read_config.json` | `c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103` | 39 | `"trajectory_sample_interval": 1,` |
| E CONFIG (= read config, enforced at write) | `T5\task_D_batch6_index_gate_native_v0_6\package\E\run_dynamic_autobot_sample.py` | `74afc0e0ab19a556c31a64ed2f104ad7385ad2f24884650aa6542d7e48779e9c` | 40 | `CONFIG = {'method': {'model_name': 'autobot'}, 'starting_frame': 0, 'load_data_workers': 1,` |
| E CONFIG past/future/interval | `T5\task_D_batch6_index_gate_native_v0_6\package\E\run_dynamic_autobot_sample.py` | `74afc0e0ab19a556c31a64ed2f104ad7385ad2f24884650aa6542d7e48779e9c` | 41 | `'past_len': 21, 'future_len': 60, 'trajectory_sample_interval': 1,` |
| E writer sets ds.starting_frame | `T5\task_D_batch6_index_gate_native_v0_6\package\E\run_dynamic_autobot_sample.py` | `74afc0e0ab19a556c31a64ed2f104ad7385ad2f24884650aa6542d7e48779e9c` | 412 | `ds.config, ds.is_validation, ds.starting_frame = OmegaConf.create(CONFIG), False, 0` |
| E writer: single process_data_chunk(0) | `T5\task_D_batch6_index_gate_native_v0_6\package\E\run_dynamic_autobot_sample.py` | `74afc0e0ab19a556c31a64ed2f104ad7385ad2f24884650aa6542d7e48779e9c` | 427 | `return ds.process_data_chunk(0)` |
| writer enforces read config == W.CONFIG | `T5\cl81_b0_supplement\deploy\task_CL76_supplement_v1\run_full_autobot_h5.py` | `e7f999e01b81b05f3f9ed730a1b226de112078fe29493c7157bdab6b36f23e0f` | 222 | `if json.loads(bound(plan['read_config'], 'read config').read_text(encoding='utf-8')) != W.CONFIG:` |
| base_dataset total_steps | `T5\task_D_v0_48_streaming_feasibility\sources\unitraj\datasets\base_dataset.py` | `c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3` | 162 | `total_steps = past_length + future_length` |
| base_dataset starting frame | `T5\task_D_v0_48_streaming_feasibility\sources\unitraj\datasets\base_dataset.py` | `c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3` | 163 | `starting_fame = self.starting_frame` |
| base_dataset ending frame | `T5\task_D_v0_48_streaming_feasibility\sources\unitraj\datasets\base_dataset.py` | `c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3` | 164 | `ending_fame = starting_fame + total_steps` |
| base_dataset front padding when short | `T5\task_D_v0_48_streaming_feasibility\sources\unitraj\datasets\base_dataset.py` | `c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3` | 186 | `all_state = np.pad(all_state, ((ending_fame - all_state.shape[0], 0), (0, 0)))` |
| base_dataset slice | `T5\task_D_v0_48_streaming_feasibility\sources\unitraj\datasets\base_dataset.py` | `c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3` | 187 | `all_state = all_state[starting_fame:ending_fame]` |
| base_dataset ts truncation | `T5\task_D_v0_48_streaming_feasibility\sources\unitraj\datasets\base_dataset.py` | `c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3` | 198 | `scenario['metadata']['ts'] = scenario['metadata']['ts'][:total_steps]` |
| base_dataset current_time_index | `T5\task_D_v0_48_streaming_feasibility\sources\unitraj\datasets\base_dataset.py` | `c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3` | 315 | `ret['current_time_index'] = self.config['past_len'] - 1` |
| executed provenance copy current_time_index | `T5\cl81_b0_supplement\deploy\task_CL76_supplement_v1\base_dataset_provenance.py` | `8eb457b6c74432e0a992d125aae9375d0746180d1aaba9bca5834ae65d3427b6` | 320 | `ret['current_time_index'] = self.config['past_len'] - 1` |
| eligibility WINDOW_CONFIG model interval | `NL\task_A\code\eligibility_v1_0_1.py` | `0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945` | 22 | `"model_observation_interval_us": 100_000,` |
| eligibility WINDOW_CONFIG ego past incl. anchor | `NL\task_A\code\eligibility_v1_0_1.py` | `0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945` | 28 | `"ego_eval_past_frames_including_anchor": 21,` |
| eligibility WINDOW_CONFIG ego future | `NL\task_A\code\eligibility_v1_0_1.py` | `0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945` | 29 | `"ego_eval_future_frames": 30,` |
| eligibility WINDOW_CONFIG ego total | `NL\task_A\code\eligibility_v1_0_1.py` | `0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945` | 30 | `"ego_eval_total_frames": 51,` |
| eligibility WINDOW_CONFIG ego anchor index | `NL\task_A\code\eligibility_v1_0_1.py` | `0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945` | 31 | `"ego_eval_anchor_index": 20,` |
| eligibility function | `NL\task_A\code\eligibility_v1_0_1.py` | `0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945` | 217 | `def ego_evaluation_eligibility(` |
| eligibility 51-timestamp check | `NL\task_A\code\eligibility_v1_0_1.py` | `0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945` | 226 | `if len(timestamps_us) != WINDOW_CONFIG["ego_eval_total_frames"]:` |
| eligibility 51-valid check | `NL\task_A\code\eligibility_v1_0_1.py` | `0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945` | 231 | `if len(valid) != WINDOW_CONFIG["ego_eval_total_frames"]:` |
| eligibility future mask | `NL\task_A\code\eligibility_v1_0_1.py` | `0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945` | 234 | `future_mask = valid[anchor_idx + 1:]` |
| eligibility type reason | `NL\task_A\code\eligibility_v1_0_1.py` | `0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945` | 236 | `if track["type"] != "VEHICLE":` |
| eligibility anchor-valid guarantee | `NL\task_A\code\eligibility_v1_0_1.py` | `0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945` | 238 | `if not valid[anchor_idx]:` |
| eligibility anchor-valid reason | `NL\task_A\code\eligibility_v1_0_1.py` | `0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945` | 239 | `reasons.append("ego_anchor_invalid")` |
| eligibility no-future reason | `NL\task_A\code\eligibility_v1_0_1.py` | `0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945` | 240 | `if not np.any(future_mask):` |
| eligibility eligible = no reason | `NL\task_A\code\eligibility_v1_0_1.py` | `0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945` | 246 | `"eligible": not reasons,` |
| protocol V1.2 30 scoring times | `D:\Codex\NewsLab RTX5090\冻结实验协议与数据边界\EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md` | `9e69eb484969e2f9bf224880da41befdcbb4d35f8c71eeacc8a0110b504c9583` | 51 | `所有模型共享原始锚点清单；模型自身过滤造成的差异另表登记。同模型的各策略必须使用同一窗口及同一评分帧。评估要求+0.1至+3.0秒的30个10Hz评分时刻有效；不能通过减少评分帧提高个别动作表现。模型的实际输出时间戳必须支持该共同网格，否则先解决时间接口，不临时插值或改变指标。` |
| protocol V1.2 §2.3 item 3 | `D:\Codex\NewsLab RTX5090\冻结实验协议与数据边界\EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md` | `9e69eb484969e2f9bf224880da41befdcbb4d35f8c71eeacc8a0110b504c9583` | 67 | `3. 评估目标只取 ego；主评分未来为 anchor 后 +0.1 s 至 +3.0 s 的共同有效帧。模型若输出更长未来，只截取共同的前三秒评分，不为某模型改窗口。` |
| v0.79.1 §4 anchor = history index 20, Δ = 0.1 s | `T5\cl77_training_approval\INTERFACE_ALIGNMENT_v0_79_1_DRAFT.md` | `cdf34063614d79f62e654c4b28653f359d788965533f722a9a4e9b6bbfde44a6` | 28 | `记锚点帧为 t0（历史索引 20），Δ = 0.1 s，评分帧 k = 1…30。` |
| v0.79.1 §4 CV pair rule | `T5\cl77_training_approval\INTERFACE_ALIGNMENT_v0_79_1_DRAFT.md` | `cdf34063614d79f62e654c4b28653f359d788965533f722a9a4e9b6bbfde44a6` | 29 | `- **CV**：p0 = p(t0)。v0 = (p(t0) − p(t0−Δ))/Δ，前提是两帧均有效；否则取历史窗内最近的一对连续有效帧 (t_j−Δ, t_j)，v0 = (p(t_j) − p(t_j−Δ))/Δ，并登记 t0 − t_j；没有任何一对连续有效帧 → 该窗口"参照不可用"，从模型与参照的**共` |
| v0.79.1 §4 K=6 from the same v0 | `T5\cl77_training_approval\INTERFACE_ALIGNMENT_v0_79_1_DRAFT.md` | `cdf34063614d79f62e654c4b28653f359d788965533f722a9a4e9b6bbfde44a6` | 30 | `- **K=6**：s0 = \|v0\|，ψ0 = atan2(v0y, v0x)。模态 1 = CV。模态 2–5：ω ∈ {+0.1, −0.1, +0.3, −0.3} rad/s，速度大小不变，单车模型闭式积分 x(t) = x0 + (s0/ω)[sin(ψ0 + ωt) − sin ψ0]，y(t) = ` |
| v0.79.1 §4 subset, not population | `T5\cl77_training_approval\INTERFACE_ALIGNMENT_v0_79_1_DRAFT.md` | `cdf34063614d79f62e654c4b28653f359d788965533f722a9a4e9b6bbfde44a6` | 31 | `- **参照不可用只定义配对比较子集，不缩小评估总体**：协议评估名单及其 H5 覆盖逐条登记、不缩减；模型与参照的配对比较在参照可用的共同子集上进行，报告排除数量与涉及的 recording / day，并声明比较只适用于该子集；最低可用性门使用哪个集合在最终评分规则中写明（审查方建议：参照可用的共同子集，同时报告全` |
| 81-frame timestamp rule [idx-40:idx+121][::2] | `T5\cl63_serial_driver\dev_inputs\DEV_INPUTS.json` | `97f6c23ea25f9173815db2979b0b00ca43d33c42a0e069435c843203d56192a4` | 70 | `"task_B rule: sha256(canonical JSON of [timestamp_us for r in rows[idx-40:idx+121][::2]]), same slice and serialization as task A scan_training_candidates_v1_0_` |
| dev_judgement log read mode | `T5\cl75_driver_v4\serial_driver.py` | `567968a686765a4173adb3b8790b2ba998790c137edfbf161379917ecbcdfdd4` | 424 | `native_log = (output / 'native.log').read_text(encoding='utf-8', errors='replace').splitlines()` |
