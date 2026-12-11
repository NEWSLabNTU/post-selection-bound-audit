# CL999A 走读增补 01：`apply_heldout_r2.py` 与 `load_heldout.py`

补充（不取代）`WALKTHROUGH_CL999A.md`（65fca04e）。这里只写相对 `apply_heldout.py`（ea55d505）的改动，以及新载入器怎么走。没提到的段落与 P1 期走读相同。

## 1 运行顺序（`run()`）

1. **标准流检查。** 0/1/2 号描述符必须都指向 `/dev/null`，否则拒绝。这是第一步，此时什么都没读。
2. **`verify_code(CODE)`。** 代码根逐文件按内嵌摘要表比对。摘要表共 34 个模块：P1 期的 33 个，加 `CL999A_LOADER` 里的 `load_heldout.py`（04643ffd）。表外文件、表外目录、缺文件、摘要不符，都拒绝。驱动自身（`DRIVER_NAME`）不在表里，它的摘要另行记入证据。
3. **`fix_import_path()`。** 导入只从代码根和解释器自己的库目录来。
4. **`import load_heldout as LH`。** 只为下一步用到 `LH.check_spec`（纯函数，不做 I/O）。
5. **`load_config(path, sha, LH)`，配置阶段（裁定 2）。** 顺序如下，任一步不符即 `Refused`，不再往下：
   1. 配置文件摘要等于派发给的值；
   2. schema 为 `cl999a-apply-config-v2`；模式对只能是 `(dev_rehearsal, standin)`、`(dev_heldout_loader, standin)` 或 `(heldout, real)`；系统恰为三个；
   3. 所列输入齐全（`declared_entries`）：
      - 参照、安全键、受保护回执、暴露；
      - 载入器模式加逐窗属性文件；
      - 真实模式加批准草稿与已签记录；
      - 每系统的绑定、交接物、公开回执；
   4. 路径都是绝对路径，且不含禁用片段（P1 期的列表照旧）；拒绝探针在所列输入之外；
   5. **只在真实模式：** 批准草稿和已签记录在配置里的摘要，必须等于驱动内嵌的 816d8a18 和 14ecc30a；`authorized_split` 必须是非空字符串，且不是 `dev`、`train`、`synthetic`。非真实模式出现这两项即拒绝；
   6. **只在载入器模式：** 每系统的 `heldout_inputs` 过 `LH.check_spec`（键集精确、任何键名或字符串值含 `fold` 即拒、摘要 64 位、路径绝对）。此外，规格里的属性摘要必须等于配置项，split 必须在允许集里，缓存目录和账本目录必须落在所列读根内；
   7. **按摘要核所有所列文件：** 读出字节，算 SHA-256，与配置比对。交接物在这里只算摘要，不解码；
   8. 每系统读公开回执（JSON），核状态、系统号、v5 清单。交接物和绑定在配置里的摘要，必须等于回执里的；
   9. **受保护回执（裁定 3）：** `protected_receipt_fields` 必须恰好给出三个角色（`safe_keys_sha256`、`coverage`、`source`）的字段名。回执里必须有这三个名字，按名取出的安全键摘要必须等于配置所列 `safe_keys` 的摘要。字段名由配置给，驱动不自定。
6. **配置阶段通过后的后续步骤：**
   - 导入其余已绑模块；
   - 进 Landlock 读隔离（读根 = 代码根、配置文件、所列输入、读根、运行库）；
   - 拒绝探针。

   以上与 P1 期相同。
7. **逐系统处理：**
   1. 读回执和绑定；
   2. **先载入无标签输入：** 载入器模式走 `load_heldout_system`，开发演练模式走 P1 期的 `load_dev_system`；
   3. **然后才** `load_handoff` 解码交接物；
   4. 交接物的 F0 列序和检查点，必须等于载入器给出的。

   之后的套用、封存与 P1 期相同。账本绑定在载入器模式下取自规格里的两个账本摘要。

## 2 `load_heldout_system`

- 绑定字节摘要必须等于回执，绑定里的系统号必须对。
- 规格的检查点摘要必须等于绑定的检查点摘要。
- 读逐窗属性文件（按配置摘要），建 `LH.HeldoutInputs`，把 `HeldoutRefused` 转成 `Refused`。
- `batch_from_rows`：录制、车日、城市取自载入器的逐窗行；车辆和日期由录制名解析，规则与 P1 期 `windows()` 相同；窗口顺序必须等于 `dev.window_id`。
- 账本访问器读 `spec['ledger_dir']` 里的分片，只取 `a_type`、`traj[:, :, :30, :2]`、`probs`。

## 3 `load_heldout.HeldoutInputs`（裁定 1）

**输入**只有三样，不读折文件，也不读开发特征表：
- 规格：缓存与账本目录及其摘要、split、工具摘要、检查点、属性摘要；
- 逐窗属性 CSV 字节；
- 允许的 split。

**输出**的字段名和语义与 `cl449.inputs.LabelFree` 相同：`dev`、`F0`、`f0_names`、`Y0`、`S0S`、`TS0`、`PS0`、`YALL`、`KIND`、`r_idx`、`lrows`、`n_actions_kept`、两个表头，另加 `rows`。

**处理顺序**（与 `LabelFree` 同序；去掉的只有折相关的几步）：

1. **规格与属性。**
   - `check_spec`；
   - 属性字节摘要；
   - `read_attributes`：列名含 `fold` 即拒；必须有 `window_id`、`recording_id`、`vehicle_day`、`city` 四列；有 `model` 列时只取 `autobot` 行；窗口重复即拒；城市为空或为 `UNRESOLVED` 即拒；
   - split 在允许集里。
2. **缓存身份。** 以下与 `LabelFree` 相同：
   - `HEADER.json`、`WINDOWS.jsonl` 摘要；
   - 规范化表头摘要（`common.sha256_json`）；
   - 索引行数；
   - 窗口按字节排序。

   此外，窗口集合必须与属性行的窗口集合完全相同。
3. **账本身份。** 与 `LabelFree` 相同：
   - 表头和索引摘要；
   - 表头各项（split、store、version、批大小、工具摘要等于 `common.tools_sha256()` 且等于缓存表头、缓存表头摘要、检查点摘要与文件名、精度与确定性）；
   - 账本窗口与缓存窗口一致。
4. **逐窗元数据。** 先做 `LabelFree` 的几项核对：
   - 行状态与 npz 摘要；
   - `L_w = max(N_w − K, 0)`；
   - 槽位与候选个数。

   另加一条：属性行的录制和车日必须等于缓存元数据里的，不等即拒（负对照 ④ 就是验这一条）。
5. **`HeldoutDev`。** 复现 `cl162.core.Dev` 被套用路径读到的属性，全部由缓存元数据算出：
   - 分组：日、录制、录制→日、`alpha`、`win_share`、`L`、`repl`、`v0`；
   - 特征表布局，与 CLI 相同：可替换窗按窗口序排，`row_off`、`cand_off`、`row_window`。

   然后对每个窗：
   - 经 `CB.load_window`（CL131 的路径守卫照旧）读入；
   - 跑 `FV.ego_precheck`；
   - **只对可替换窗：**
     - 跑 `FV.window_features` 和 `FV.mechanical_checks`。`finite`、`x_o_identical`、`r_i_permutation`、`s0_dist_nondecreasing` 四项必须全真；
     - 填 `x_oi`、`x_o`、`row_o`、`row_i`；
     - 跑 `FV.hcv_window`，得到 `m_o` 和 `m_i`（`None` 记为 NaN，与 CLI 相同）。

   最后：
   - H_cv 用已绑的 `PC.Dev._hcv(self)` 原样调用；
   - 算 `prox`，与 `Dev` 同式；
   - 有限性检查；
   - 断言 `fold`、`day_fold`、`fold_days`、`fold_counts`、`feat_dir`、`manifest` 一个都不在对象上。
6. **Pass 1a。** 从 `LabelFree` 逐行搬过来，实质不变：
   - 分片身份；
   - 动作键等于 `semantics.enumerate_actions`；
   - 候选序与删除序；
   - S0 Top-1，经 `cl240_core.top1_xy`；
   - S0 汇总，经 `cl244_core.s0_summary`；
   - 替换菜单顺序与特征行一致；
   - 非有限即 `HeldoutNonFinite`。
7. **F0。** 36 列，列序与 `LabelFree` 相同：18 个 ctx（取自 `x_o` 每窗第一行）、`N_w/100`、`L_w/100`、`v0`、15 个 S0 汇总。`check_f0_names` 按名比对交接物的列序（负对照 ⑦）。

## 4 已绑模块

一个都没改：
- `features_v1`、`core`、CL131 各模块、`cl240_core`、`cl244_core`、`cl449.inputs` 都按摘要原样落盘，由 P0 核对；
- 新代码只在 `load_heldout.py` 和 `apply_heldout_r2.py` 两个新文件里。

## 5 检查工具（新版本，旧版本与结果保留）

- **`tools/loader_controls.py`**：裁定 1 的正负对照。正对照在同一进程内对比 `LabelFree`（加特征表）与 `HeldoutInputs`。负对照有七种单处改动。
- **`tools/acceptance_checks_02.py`**：
  - P0：新增载入器的翻转；
  - P1 v2：裁定 4 方案 A；r1 轨迹只复跑检查；
  - P2、P3、P4；
  - P5：加扫载入器；
  - `stream`：标准流拒绝；
  - P8：配置阶段，真实模式替身配置加九种违规，再加两次进程级 strace；
  - `cmpneg`：比较器的植入差异。
- **`tools/prep_rehearsal_inputs_02.py`**：
  - 三份 r1 替身照原法重建，落盘时与 r1 逐字节比对；
  - 逐窗属性替身：城市取开发表的 `city_stratum`；
  - 载入器配置；
  - 真实模式替身配置。
- **`tools/make_launch_02.py`**：生成 241 脚本 `launch/r2_*_241.sh`。等载入器对照的脚本 `r2_g_wait_controls_241.sh` 是手写的，等待上限及其依据写在脚本头。
