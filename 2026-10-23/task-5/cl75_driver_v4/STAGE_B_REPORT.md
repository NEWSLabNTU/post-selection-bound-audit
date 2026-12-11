# CL v0.75 阶段 B 报告：部署、读取绑定 devkit、第 8 批验收（一次 SSH）

## 0. 结论

**阶段 B 停在第 2 步（读取绑定 devkit 五处），第 8 批验收未启动。**

- 14 项 §2.5 语义核对中，13 项成立，1 项不成立：`vehicle_parameters: half_length = length / 2`。
- 由 pacifica 字面值算出的 `rear_axle_to_center` 为 1.461 m，这一项成立。
- 依据 v0.75 阶段 B 的停止规则（原文见 §4.2）停止，因此：
  - `accept_residual` 未启动；
  - 服务器上没有写 ACCEPTANCE 记录；
  - 本地 `cl74_contract_revision\ACCEPTANCE_LEDGER.jsonl` 未创建；
  - 验收各层、S / E_recalc / A / D 计数、VERIFY 均未运行。
- 未重试，此后未再连服务器。阶段 C 未开始。

**不成立项的现状**（只依据已登记的原文）：

- 服务器上的 `VehicleParameters` 继承自 `BoxParameters`（`class VehicleParameters(BoxParameters):`，第 31 行）。
- 类体内有 `self.length = front_length + rear_length`，但没有 `half_length` 的定义。
- `rear_axle_to_center` 是 property，返回 `self.half_length - self.rear_length`。
- 因此 `half_length` 来自类外，按继承关系来自基类 `BoxParameters`。`BoxParameters` 在哪里定义、原文是什么，本次都没有登记：同文件第 1–30 行（`VehicleParameters` 之前）未取回，它可能在这一段中定义，也可能由这一段 import 自其他模块。
- 判断：**无法判断**。本次既没有核实 `half_length = length / 2`，也没有任何证据表明它与 §2.5 不同。
- 根源在我的核对范围：脚本只在 `VehicleParameters` 类体内找定义，不跟进基类。阶段 B 前的两套本地夹具（WSL 演练与 `test_devkit_checks.py`）都没有基类，所以本地没有暴露这个缺口（§6）。

---

## 1. 执行记录

| 项 | 值 |
|---|---|
| SSH 次数 | 1（`evidence\attempt_01.json`；`evidence\SSH_EXIT.json` 已写，`run_stage_b.py` 不会再连） |
| 服务器时间（CST，UTC+08:00） | 2026-10-28 13:18:16.353 开始（`nvidia_smi`）→ 13:18:17.963 结束（`done`） |
| 本机时钟（仅作对照） | 2026-10-28T05:22:11Z → 05:22:14Z（= CST 13:22:11 → 13:22:14）。两机时钟相差约 4 分钟；本报告的时间一律取服务器时间 |
| 远端退出码 | **5**（`devkit_mismatch`；`done.acceptance = "NOT_RUN"`） |
| stdin（脚本 + 载荷）SHA-256 | `313aee4c5f68ecd9309102afc6f8e7ed0fd7d453b44f767d5209523f462ca08b`（10,455,821 字节） |
| 绑定配置 SHA-256 | `0fb017ff90be8f529b45283915c0c7e8d6a1308428351d98028096a5634d01c3`（`stage_b\SERIAL_CONFIG_v4_BOUND.json`，status `BOUND_FOR_STAGE_B`） |
| 远端脚本 `stage_b\remote_stage_b.py` | `2f36083aaabebfcd23b843b90d8fd517c20d72377bc8ad0eabf8b29f1253f8a5` |
| 输出 | stdout 26,817 字节（`evidence\stdout.jsonl`），stderr 0 字节 |
| 事件序列 | `nvidia_smi → identity → server_clock → code_deployed → config_written → devkit_five_places → devkit_mismatch → done` |
| 身份 | `thsxw@newslab-server243`；远端解释器 `P/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -S -` |

**`nvidia-smi`（第一步执行，rc 0）**
- 驱动 580.105.08，GPU 为 RTX 5090，显存占用 155 MiB / 32607 MiB，利用率 0%。
- 进程只有 `/usr/lib/xorg/Xorg`（4 MiB）和 `/usr/bin/gnome-shell`（123 MiB）。
- 本次未启动任何 GPU 进程，未触碰任何其他进程。

SSH 参数沿用 v0.50/r2/v0.72/v0.73（`BatchMode=yes`、`StrictHostKeyChecking=yes`、ed25519 主机密钥、`ConnectTimeout=15`），没有查看或传输私钥。

---

## 2. 部署（逐文件 SHA）

部署规则：
- 目标目录：代码 `P/code/task_CL75_h5_serial_v4/`，控制目录 `P/runtime/task_CL75_h5_serial/`。
- 两个目录在部署前均不存在，所以 exit 3 拒绝条件没有触发。
- 每个文件先核对载荷 SHA，再以 `'xb'` 新建写入，`fsync` 后重读并核对 SHA，最后改为 0444。
- 不含 `__pycache__` 和 `.pyc`。

核对结果：服务器回报的 15 个 SHA 与 `evidence\PAYLOAD_MANIFEST.json` 逐项相同，与绑定配置 `code_sha256` 也相同（`run_stage_b.build_payload` 在发送前断言过）。

| 服务器路径 | 字节 | mode | SHA-256 |
|---|---:|---|---|
| `P/code/task_CL75_h5_serial_v4/base_dataset_provenance.py` | 55,011 | 0o100444 | `8eb457b6c74432e0a992d125aae9375d0746180d1aaba9bca5834ae65d3427b6` |
| `P/code/task_CL75_h5_serial_v4/d_parent.py` | 17,776 | 0o100444 | `1f6d777b9ee3aa4209fa339c72ee06cd87f7e4d3b70b94a34e184410fbe7dc03` |
| `P/code/task_CL75_h5_serial_v4/dev_filter_confirm.py` | 7,039 | 0o100444 | `c2751410426a99b5e2aec662c993fe33d1d4b9b117ccf32d4ead0cde76608dc0` |
| `P/code/task_CL75_h5_serial_v4/expected_set.py` | 20,358 | 0o100444 | `99d29000aa949bea1eeae9c390687d0066cce1cbe7fb19af2a8e2484a08f0568` |
| `P/code/task_CL75_h5_serial_v4/ledger_client.py` | 2,311 | 0o100444 | `b048aabe884bdafe7c627fd6a7977b5b8f7bd74296b0bc255b14cc11296b2805` |
| `P/code/task_CL75_h5_serial_v4/run_full_autobot_h5.py` | 18,427 | 0o100444 | `e7f999e01b81b05f3f9ed730a1b226de112078fe29493c7157bdab6b36f23e0f` |
| `P/code/task_CL75_h5_serial_v4/serial_driver.py` | 84,076 | 0o100444 | `567968a686765a4173adb3b8790b2ba998790c137edfbf161379917ecbcdfdd4` |
| `P/code/task_CL75_h5_serial_v4/shared_budget.py` | 2,474 | 0o100444 | `69d650f2bc327bb638a092f662dfe29052483f15addf8ccb8d01ba40d3d973b4` |
| `P/code/task_CL75_h5_serial_v4/supervisor.py` | 15,003 | 0o100444 | `4c741ed77d90312e10b6d3931385c454e6e43a47d3aef5fbcd1109e042f1f97f` |
| `P/code/task_CL75_h5_serial_v4/v4_rules.py` | 12,155 | 0o100444 | `a3b31653b8baf6aecfeb82dc18ef8eba4b692b32aa49e958b5c68eba6f24b30b` |
| `P/code/task_CL75_h5_serial_v4/verify_full_h5.py` | 14,079 | 0o100444 | `a379a0df8cab35e55349d0c0a9ea12d9e2db5384afd5122731984a881d4ee3dd` |
| `P/code/task_CL75_h5_serial_v4/inputs/a_ego_exclusions.json` | 3,492,871 | 0o100444 | `069876ae391810d09f870e395c4d6a3ddc20057494f9c11a6162c590e464d979` |
| `P/code/task_CL75_h5_serial_v4/inputs/batch1_scene_manifest.json` | 586,625 | 0o100444 | `cdc893d8d862e0c0224993ea69060e9d707f1621917e90cb878f1527bc76656d` |
| `P/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json` | 1,242,201 | 0o100444 | `31a32838fb822309991d4b085fbd55dd5780b3941bf8a8ff446df2be46015e75` |
| `P/code/task_CL75_h5_serial_v4/inputs/dev_targets_ego.csv.gz` | 206,310 | 0o100444 | `b8437ddb1b3bac204eeed86d3a992d6efeeb65127414cdf5af593395439c8b28` |
| `P/runtime/task_CL75_h5_serial/serial_config_v4.json` | 93,139 | 0o100444 | `0fb017ff90be8f529b45283915c0c7e8d6a1308428351d98028096a5634d01c3` |

---

## 3. 绑定 devkit 五处（只读）

- 读取位置：服务器 `convert_nuplan` 环境，`P/env/miniforge3/envs/convert_nuplan/src/nuplan-devkit`。
- 只读文件，没有 import，也没有执行 devkit 代码。
- 原文按 AST 节点逐段登记，全文见附录 A。

**安装证据**：`convert_nuplan` 环境的 `site-packages` 中，`easy-install.pth` 与 `nuplan-devkit.egg-link` 都指向上述 `src/nuplan-devkit`。原文：

`P/env/miniforge3/envs/convert_nuplan/lib/python3.9/site-packages/easy-install.pth`：
```text
/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/src/nuplan-devkit
/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/src/MetaDrive
/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/src/ScenarioNet
```
`P/env/miniforge3/envs/convert_nuplan/lib/python3.9/site-packages/nuplan-devkit.egg-link`：
```text
/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/src/nuplan-devkit
.
```

### 3.1 文件与 SHA

| 处 | 服务器路径 | SHA-256 | 字节 | 登记的定义（行号） |
|---|---|---|---:|---|
| queries | `P/env/miniforge3/envs/convert_nuplan/src/nuplan-devkit/nuplan/database/nuplan_db/nuplan_scenario_queries.py` | `f3430350de5c4392b053106e994f79c1d50bb0c9db39b056dd8bb51fb17b8a71` | 38,251 | `<module>.get_ego_state_for_lidarpc_token_from_db` 559–599 |
| ego_state | `P/env/miniforge3/envs/convert_nuplan/src/nuplan-devkit/nuplan/common/actor_state/ego_state.py` | `98d9472a1b439649706754716249d376f160c4ccc047430bca33e5aeea053b25` | 12,066 | `EgoState.__init__` 21–40；`EgoState.build_from_rear_axle` 214–259；`EgoState.car_footprint` 130–135；`EgoState.waypoint` 43–51 |
| waypoint | `P/env/miniforge3/envs/convert_nuplan/src/nuplan-devkit/nuplan/common/actor_state/waypoint.py` | `87b20717b7b4b5ae4a83a805b759ff78168ccacaa332b63cff556078d4427624` | 6,488 | `Waypoint.__init__` 14–22；`Waypoint.center` 62–67；`Waypoint.x` 86–91；`Waypoint.y` 94–99 |
| car_footprint | `P/env/miniforge3/envs/convert_nuplan/src/nuplan-devkit/nuplan/common/actor_state/car_footprint.py` | `5e89a4ea9fdc6a34f2b0d389b28fad592cc4e26657c5e949df9343ce739b1ecc` | 3,806 | `CarFootprint.<class>` 11–97；`CarFootprint.build_from_rear_axle` 67–75 |
| vehicle_parameters | `P/env/miniforge3/envs/convert_nuplan/src/nuplan-devkit/nuplan/common/actor_state/vehicle_parameters.py` | `abef0f3869261467dec6d5641d0554efe99d9314d0338ccc77cbc6be9b3705d5` | 4,314 | `<module>.get_pacifica_parameters` 125–138；`VehicleParameters.<class>` 31–122 |
| scenario_supplementary（补充） | `P/env/miniforge3/envs/convert_nuplan/src/nuplan-devkit/nuplan/planning/scenario_builder/nuplan_db/nuplan_scenario.py` | `28cb9004ab629bc89e8b33c9cdd5ea3d8e437cc3687fdc9a181909797a64eb7a` | 22,832 | `NuPlanScenario.get_ego_state_at_iteration` 256–258 |

### 3.2 §2.5 语义核对（14 项）

| 核对项 | 结果 | 依据的原文（附录 A） |
|---|---|---|
| car_footprint: CarFootprint is an OrientedBox | 成立 | `car_footprint` CarFootprint.<class> |
| car_footprint: center = translate_longitudinally(rear_axle_pose, rear_axle_to_center) | 成立 | `car_footprint` CarFootprint.build_from_rear_axle |
| ego_state: build_from_rear_axle builds CarFootprint.build_from_rear_axle(rear_axle_pose, ...) | 成立 | `ego_state` EgoState.build_from_rear_axle |
| ego_state: car_footprint property returns self._car_footprint | 成立 | `ego_state` EgoState.car_footprint |
| ego_state: waypoint = Waypoint(oriented_box=<car footprint>) | 成立 | `ego_state` EgoState.waypoint |
| pacifica: rear_axle_to_center = (front_length + rear_length)/2 - rear_length = 1.461 m | 成立 | `vehicle_parameters` <module>.get_pacifica_parameters |
| queries: EgoState.build_from_rear_axle(StateSE2(row[x], row[y], ...)) | 成立 | `queries` <module>.get_ego_state_for_lidarpc_token_from_db |
| queries: joined on lidar_pc.ego_pose_token | 成立 | `queries` <module>.get_ego_state_for_lidarpc_token_from_db |
| queries: selects ego_pose rows | 成立 | `queries` <module>.get_ego_state_for_lidarpc_token_from_db |
| vehicle_parameters: half_length = length / 2 | **不成立** | `vehicle_parameters` VehicleParameters.<class> |
| vehicle_parameters: length = front_length + rear_length | 成立 | `vehicle_parameters` VehicleParameters.<class> |
| vehicle_parameters: rear_axle_to_center = half_length - rear_length | 成立 | `vehicle_parameters` VehicleParameters.<class> |
| waypoint: x = oriented_box.center.x | 成立 | `waypoint` Waypoint.x、`waypoint` Waypoint.center |
| waypoint: y = oriented_box.center.y | 成立 | `waypoint` Waypoint.y、`waypoint` Waypoint.center |

**pacifica 参数**（`get_pacifica_parameters` 原文中的关键字参数字面值）：

| 参数 | 原文字面值 |
|---|---|
| `cog_position_from_rear_axle` | `1.67` |
| `front_length` | `4.049` |
| `height` | `1.777` |
| `rear_length` | `1.127` |
| `vehicle_name` | `"pacifica"` |
| `vehicle_type` | `"gen1"` |
| `wheel_base` | `3.089` |
| `width` | `1.1485 * 2.0` |
| （计算）`rear_axle_to_center` | `1.461` |

- 按 §2.5 的式子 `(front_length + rear_length)/2 − rear_length` 用 Decimal 计算：(4.049 + 1.127)/2 − 1.127 = **1.461**，与 1.461 m 相同。
- 注意：这个数值核对用的是 §2.5 写出的式子。它在代码里能否成立，还取决于 `half_length = length / 2`，而这正是本次无法判断的一环。

**补充**：`nuplan_scenario.py` 中 `NuPlanScenario.get_ego_state_at_iteration` 调用了 `get_ego_state_for_lidarpc_token_from_db(`，结果为 true。

### 3.3 不成立项的原文依据

- **类声明**：`class VehicleParameters(BoxParameters):`（第 31 行，类体到第 122 行）。
- **类体内与长度有关的赋值**：只有 `self.length = front_length + rear_length`。
- **`rear_axle_to_center` 的定义**：
  ```python
  @property
  def rear_axle_to_center(self) -> float:
      """
      :return: [m] distance between rear axle and center of vehicle
      """
      return self.half_length - self.rear_length
  ```
- **`half_length`**：在 `VehicleParameters` 类体内没有出现定义，只在上述 `return` 中被引用。
- **基类**：`BoxParameters` 的定义位置与原文本次均未登记。文件整体 SHA `abef0f3869261467dec6d5641d0554efe99d9314d0338ccc77cbc6be9b3705d5`（4,314 字节）已登记，但第 1–30 行（import 与 `VehicleParameters` 之前的内容）的文字未取回，所以不知道 `BoxParameters` 是在本文件定义还是从别处 import。

| 一环 | 状态 |
|---|---|
| `length = front_length + rear_length` | 已核（类体原文） |
| `rear_axle_to_center = half_length − rear_length` | 已核（property 原文） |
| `half_length = length / 2` | **无法判断**：定义不在类体内；基类原文未取回 |
| pacifica 1.461 m | 按 §2.5 式子算出 1.461；在代码里成立以上一行为前提 |

---

## 4. 第 8 批验收

### 4.1 各项结果

| 交付项 | 结果 |
|---|---|
| §4.1 第一层（文件完整、close_held 记录、tree_state） | **未运行** |
| 第二层（账本 CLOSED_RESIDUAL、计费、退出证明、无进程引用） | **未运行** |
| 第三层（修订规则：ACCEPT_EXPECT、判定、ACCEPT_VERIFY） | **未运行** |
| S / E_recalc / A / D 计数 | **未计算** |
| VERIFY v2.2 | **未运行** |
| tree_state（验收前） | **本次未测**：脚本在 devkit 一步停止，没有打开产物目录；配置中的期望值为 `096c41814e9b7b49ee30a7cede055bfd5adf2575dccccadd13c8cfbf2765a5da` |
| tree_state（验收后） | **本次未测**（同上） |
| ACCEPTANCE 记录 | **无**：服务器 `P/runtime/task_CL75_h5_serial/acceptance/` 未创建；本地登记簿未创建 |

验收参数原样保留在载荷中，均未使用：
- token `b7e7505aaaf54087aa1aa77c625496bf`
- output_root `P/data/h5/train-s02-batch-0008-autobot-full`
- scene_manifest `9f7c9ac3b841b36eaf4a6ab271ef5c6ab008cf169e31672e0f9b0d9792203493`

### 4.2 未通过的判据原文

- **不成立的核对项**（远端 `devkit_mismatch.failing`）：`vehicle_parameters: half_length = length / 2`
- **v0.75 阶段 B**：
  > 只读读取服务器 `convert_nuplan` 环境中绑定 nuplan-devkit 的五处并登记文件 SHA 与原文：……`vehicle_parameters.py`（`rear_axle_to_center` 的定义与 pacifica 参数）。**与修订 §2.5 的语义或 1.461 m 不符 → 停**，不做验收。
- **修订 §2.5（修订版 12:00，`b1022060…`）**：
  > `CarFootprint.build_from_rear_axle` 以 `translate_longitudinally(rear_axle_pose, rear_axle_to_center)` 得中心，`rear_axle_to_center = half_length − rear_length = (4.049 + 1.127)/2 − 1.127 = 1.461 m`（`get_pacifica_parameters`）。
  >
  > ……任一处与上述语义或 1.461 m 不符 → 本条改写，验收停。

远端脚本把"任一核对项不成立"等同于"不符"，执行 exit 5，不启动验收。按"任何阶段内条件不满足即停并报告，不重试、不跳批、不修了再跑"，到此为止。

---

## 5. 服务器上本次留下的状态

**本次新建的内容，仅此两处**：

| 路径 | 内容 |
|---|---|
| `P/code/task_CL75_h5_serial_v4/` | 11 个代码文件和 `inputs/` 下 4 个输入，均 0444；目录本身 0755 |
| `P/runtime/task_CL75_h5_serial/` | 只有 `serial_config_v4.json`（0444，93,139 字节，SHA `0fb017ff…`） |

**本次没有做的事**：
- 未打开第 8 批产物目录，未连接调度器 socket，也未发出任何 RPC。账本读取 `ledger_after` 位于验收之后，没有执行到。
- 未改动生产 HELD、旧 1 GiB HELD 或共享地图根。
- 除 `nvidia-smi`、`id`、`hostname`、`date` 外，没有启动任何进程。

**对后续的影响**：这两个目录现在已存在。同一远端脚本再次运行时，会在部署前以 exit 3 拒绝（WSL 演练已证实）。本地 `run_stage_b.py` 也会因 `evidence\SSH_EXIT.json` 存在而拒绝发起 SSH。

---

## 6. 阶段 B 期间的本地工作（SSH 之前）

**前置项**（用户批准阶段 B 时要求）：`stage_b\prereq\stage_b_prereq.out.json`，status PASS。
- 前置项 1：`train_write_accept` 用真实第 8 批 WRITE 产物运行，结果 ok，9 项核对全部 true。
  - 三个输入文件与服务器字节逐一相同。
  - returncode 0、`killed_by_parent`、targets+1 三个反例都被拒绝。
- 前置项 2：
  - 训练批 16 个产物文件为 WRITE 12 + VERIFY 2 + EXPECT 2，与真实第 8 批（12 个）和第 7 批（14 个）清单一致。
  - EXPECT 内 checker 的输出只在 `expected_set.json` 的 `checker` 键下：`stdout_json`、`stderr_tail`、`returncode`、`inputs` 各附 SHA。
  - checker 的输入文件只在外壳私有 tmpfs 中，路径为 `/tmp/work/expect/{expected_targets.csv.gz, expected_sample.json, checker_plan_s.json}`。
  - checker 不写任何文件。实测运行一次，产物目录只新增了 `expected_set.json`。

**远端脚本的两处修改**（SSH 前完成，最终 SHA 见 §1）：
1. `accept_started` 增加 `first_stat`（启动器返回后立即读一次 `/proc`）。
   - 起因：第一次 WSL 演练得到 `stat: None`。原因已确认：WSL 中脱离会话的子进程被每个会话自己的 init 收养（PPID ≠ 1），等待 PPID=1 的 15 s 窗口走满时，4 s 的桩进程已经退出。
   - 修改后，短命子进程也有观测记录。
2. 把 §2.5 语义核对放宽到等价写法，即"属性赋值或 property 返回同一表达式"，以及经由 `center` property 取得的 `Waypoint.x/y`。为此，`vehicle_parameters` 的取文范围由 `__init__` 扩大为整个 `VehicleParameters` 类。
   - 正是因为这次扩大，服务器上 `rear_axle_to_center`（property）与 `length`（类体内赋值）才得以核实。
   - 但继承来的定义仍不在范围内，即本次不成立的那一项。

**SSH 前的本地验证**：

| 文件 | 结果 |
|---|---|
| `stage_b\rehearse_stage_b_wsl.py` → `rehearse_stage_b_wsl.out.json` | PASS，4 条路径：正例、第二次运行 exit 3 拒绝且目录不变、pacifica 改值后 exit 5 不启动、短命子进程仍能收集 |
| `stage_b\test_devkit_checks.py` → `test_devkit_checks.out.json` | PASS：5 种等价写法全部通过；7 种语义改变各自只让对应一项不成立 |

两套夹具都没有基类，未覆盖继承来的定义。

| 文件 | SHA-256 |
|---|---|
| `stage_b\remote_stage_b.py` | `2f36083aaabebfcd23b843b90d8fd517c20d72377bc8ad0eabf8b29f1253f8a5` |
| `stage_b\run_stage_b.py` | `33beb71dccd1c27ce4e8023d072d6db13da6588bc83ea02ee70f51a1a382378e` |
| `stage_b\SERIAL_CONFIG_v4_BOUND.json` | `0fb017ff90be8f529b45283915c0c7e8d6a1308428351d98028096a5634d01c3` |
| `stage_b\rehearse_stage_b_wsl.py` | `05c7ca9a9c3b1bb115604a421025d1b175bb6475e6b71a0f2617c6983053c515` |
| `stage_b\rehearse_stage_b_wsl.out.json` | `3d04bfba5282de314bccbf2f87c161838d98a0d8c055c974d441a64baed6322d` |
| `stage_b\test_devkit_checks.py` | `d6861e549cb25ce41e2bddafe94670e2b67c5432e7addf699f393a6f1777a834` |
| `stage_b\test_devkit_checks.out.json` | `3f314301fb852257dc8705d411404cb22891dde0be8e0733bca1471a9c55f5d4` |
| `stage_b\fill_stage_b_report.py` | `b91624e0625e1f16fc21a885fe7de6d5f3a20fcf5e3ea047317b0d143ef1e487` |
| `stage_b\prereq\stage_b_prereq.py` | `8f834eaf053e0ef44c3f2d6b183d539429b356d8d402a77976f7b213428d6b32` |
| `stage_b\prereq\stage_b_prereq.out.json` | `d189e2726448e8101513dc3a5836d4cf74d6d71377a6d676ee10d7b56d0a41ad` |

---

## 7. 待用户决定（我不做判断，也不行动）

- **阶段 B 本身**：第 8 批验收没有执行，§2.5 的"最终成立条件"也没有满足。剩下的缺口只有一环：`BoxParameters` 中 `half_length` 的定义原文。
- **要补上这一环**，需要再次只读读取服务器上的 `vehicle_parameters.py` 第 1–30 行（文件 SHA 应仍为 `abef0f38…`），以及 `BoxParameters` 所在的文件（如果是 import 来的）。核对还要能跟进基类。两者都需要你另行批准，本次没有进行。
- **如果另批重做阶段 B**：服务器上已有本次新建的两个目录（§5），远端脚本会拒绝。是换目录名，还是先处理这两个本次自建的目录，需要你决定。
- 阶段 C 未开始，也不会在没有"批准 CL v0.75 阶段 C"的情况下开始。

---

## 附录 A：绑定 devkit 原文（按 AST 节点登记）

### queries — `P/env/miniforge3/envs/convert_nuplan/src/nuplan-devkit/nuplan/database/nuplan_db/nuplan_scenario_queries.py`

文件 SHA-256 `f3430350de5c4392b053106e994f79c1d50bb0c9db39b056dd8bb51fb17b8a71`，38,251 字节。

**`<module>.get_ego_state_for_lidarpc_token_from_db`**（第 559–599 行）

```python
def get_ego_state_for_lidarpc_token_from_db(log_file: str, token: str) -> EgoState:
    """
    Get the ego state associated with an individual lidar_pc token from the db.

    :param log_file: The log file to query.
    :param token: The lidar_pc token to query.
    :return: The EgoState associated with the LidarPC.
    """
    query = """
        SELECT  ep.x,
                ep.y,
                ep.qw,
                ep.qx,
                ep.qy,
                ep.qz,
                -- ego_pose and lidar_pc timestamps are not the same, even when linked by token!
                -- use lidar_pc timestamp for backwards compatibility.
                lp.timestamp,
                ep.vx,
                ep.vy,
                ep.acceleration_x,
                ep.acceleration_y
        FROM ego_pose AS ep
        INNER JOIN lidar_pc AS lp
            ON lp.ego_pose_token = ep.token
        WHERE lp.token = ?
    """

    row = execute_one(query, (bytearray.fromhex(token),), log_file)
    if row is None:
        return None

    q = Quaternion(row["qw"], row["qx"], row["qy"], row["qz"])
    return EgoState.build_from_rear_axle(
        StateSE2(row["x"], row["y"], q.yaw_pitch_roll[0]),
        tire_steering_angle=0.0,
        vehicle_parameters=get_pacifica_parameters(),
        time_point=TimePoint(row["timestamp"]),
        rear_axle_velocity_2d=StateVector2D(row["vx"], y=row["vy"]),
        rear_axle_acceleration_2d=StateVector2D(x=row["acceleration_x"], y=row["acceleration_y"]),
    )
```

### ego_state — `P/env/miniforge3/envs/convert_nuplan/src/nuplan-devkit/nuplan/common/actor_state/ego_state.py`

文件 SHA-256 `98d9472a1b439649706754716249d376f160c4ccc047430bca33e5aeea053b25`，12,066 字节。

**`EgoState.__init__`**（第 21–40 行）

```python
def __init__(
        self,
        car_footprint: CarFootprint,
        dynamic_car_state: DynamicCarState,
        tire_steering_angle: float,
        is_in_auto_mode: bool,
        time_point: TimePoint,
    ):
        """
        :param car_footprint: The CarFootprint of Ego
        :param dynamic_car_state: The current dynamical state of ego
        :param tire_steering_angle: The current steering angle of the tires
        :param is_in_auto_mode: If the state refers to car in autonomous mode
        :param time_point: Time stamp of the state
        """
        self._car_footprint = car_footprint
        self._tire_steering_angle = tire_steering_angle
        self._is_in_auto_mode = is_in_auto_mode
        self._time_point = time_point
        self._dynamic_car_state = dynamic_car_state
```

**`EgoState.build_from_rear_axle`**（第 214–259 行）

```python
def build_from_rear_axle(
        cls,
        rear_axle_pose: StateSE2,
        rear_axle_velocity_2d: StateVector2D,
        rear_axle_acceleration_2d: StateVector2D,
        tire_steering_angle: float,
        time_point: TimePoint,
        vehicle_parameters: VehicleParameters,
        is_in_auto_mode: bool = True,
        angular_vel: float = 0.0,
        angular_accel: float = 0.0,
        tire_steering_rate: float = 0.0,
    ) -> EgoState:
        """
        Initializer using raw parameters, assumes that the reference frame is CAR_POINT.REAR_AXLE
        :param rear_axle_pose: Pose of ego's rear axle
        :param rear_axle_velocity_2d: Vectorial velocity of Ego's rear axle
        :param rear_axle_acceleration_2d: Vectorial acceleration of Ego's rear axle
        :param angular_vel: Angular velocity of Ego
        :param angular_accel: Angular acceleration of Ego,
        :param tire_steering_angle: Angle of the tires
        :param is_in_auto_mode: True if ego is in auto mode, false otherwise
        :param time_point: Timestamp of the ego state
        :param vehicle_parameters: Vehicle parameters
        :param tire_steering_rate: Steering rate of tires [rad/s]
        :return: The initialized EgoState
        """
        car_footprint = CarFootprint.build_from_rear_axle(
            rear_axle_pose=rear_axle_pose, vehicle_parameters=vehicle_parameters
        )
        dynamic_ego_state = DynamicCarState.build_from_rear_axle(
            rear_axle_to_center_dist=car_footprint.rear_axle_to_center_dist,
            rear_axle_velocity_2d=rear_axle_velocity_2d,
            rear_axle_acceleration_2d=rear_axle_acceleration_2d,
            angular_velocity=angular_vel,
            angular_acceleration=angular_accel,
            tire_steering_rate=tire_steering_rate,
        )

        return cls(
            car_footprint=car_footprint,
            dynamic_car_state=dynamic_ego_state,
            tire_steering_angle=tire_steering_angle,
            time_point=time_point,
            is_in_auto_mode=is_in_auto_mode,
        )
```

**`EgoState.car_footprint`**（第 130–135 行）

```python
def car_footprint(self) -> CarFootprint:
        """
        Getter for Ego's Car footprint
        :return: Ego's car footprint
        """
        return self._car_footprint
```

**`EgoState.waypoint`**（第 43–51 行）

```python
def waypoint(self) -> Waypoint:
        """
        :return: waypoint corresponding to this ego state
        """
        return Waypoint(
            time_point=self.time_point,
            oriented_box=self.car_footprint,
            velocity=self.dynamic_car_state.rear_axle_velocity_2d,
        )
```

### waypoint — `P/env/miniforge3/envs/convert_nuplan/src/nuplan-devkit/nuplan/common/actor_state/waypoint.py`

文件 SHA-256 `87b20717b7b4b5ae4a83a805b759ff78168ccacaa332b63cff556078d4427624`，6,488 字节。

**`Waypoint.__init__`**（第 14–22 行）

```python
def __init__(self, time_point: TimePoint, oriented_box: OrientedBox, velocity: Optional[StateVector2D] = None):
        """
        :param time_point: TimePoint corresponding to the Waypoint
        :param oriented_box: Position of the oriented box at the Waypoint
        :param velocity: Optional velocity information
        """
        self._time_point = time_point
        self._oriented_box = oriented_box
        self._velocity = velocity
```

**`Waypoint.center`**（第 62–67 行）

```python
def center(self) -> StateSE2:
        """
        Getter for center position of the waypoint
        :return: StateSE2 referring to position of the waypoint
        """
        return self._oriented_box.center
```

**`Waypoint.x`**（第 86–91 行）

```python
def x(self) -> float:
        """
        Getter for the x position of the waypoint
        :return: The x position
        """
        return self._oriented_box.center.x
```

**`Waypoint.y`**（第 94–99 行）

```python
def y(self) -> float:
        """
        Getter for the y position of the waypoint
        :return: The y position
        """
        return self._oriented_box.center.y
```

### car_footprint — `P/env/miniforge3/envs/convert_nuplan/src/nuplan-devkit/nuplan/common/actor_state/car_footprint.py`

文件 SHA-256 `5e89a4ea9fdc6a34f2b0d389b28fad592cc4e26657c5e949df9343ce739b1ecc`，3,806 字节。

**`CarFootprint.<class>`**（第 11–97 行）

```python
class CarFootprint(OrientedBox):
    """Class that represent the car semantically, with geometry and relevant point of interest."""

    def __init__(self, center: StateSE2, vehicle_parameters: VehicleParameters):
        """
        :param center: The pose of ego in the specified frame
        :param vehicle_parameters: The parameters of ego
        """
        super().__init__(
            center=center,
            width=vehicle_parameters.width,
            length=vehicle_parameters.length,
            height=vehicle_parameters.height,
        )
        self._vehicle_parameters = vehicle_parameters

    @property
    def vehicle_parameters(self) -> VehicleParameters:
        """
        :return: vehicle parameters corresponding to the footprint
        """
        return self._vehicle_parameters

    def get_point_of_interest(self, point_of_interest: OrientedBoxPointType) -> Point2D:
        """
        Getter for the point of interest of ego.
        :param point_of_interest: The query point of the car
        :return: The position of the query point.
        """
        return self.corner(point_of_interest)

    @property
    def oriented_box(self) -> OrientedBox:
        """
        Getter for Ego's OrientedBox
        :return: OrientedBox of Ego
        """
        return self

    @property
    def rear_axle_to_center_dist(self) -> float:
        """
        Getter for the distance from the rear axle to the center of mass of Ego.
        :return: Distance from rear axle to COG
        """
        return float(self._vehicle_parameters.rear_axle_to_center)

    @cached_property
    def rear_axle(self) -> StateSE2:
        """
        Getter for the pose at the middle of the rear axle
        :return: SE2 Pose of the rear axle.
        """
        return translate_longitudinally(self.oriented_box.center, -self.rear_axle_to_center_dist)

    @classmethod
    def build_from_rear_axle(cls, rear_axle_pose: StateSE2, vehicle_parameters: VehicleParameters) -> CarFootprint:
        """
        Construct Car Footprint from rear axle position
        :param rear_axle_pose: SE2 position of rear axle
        :param vehicle_parameters: parameters of vehicle
        :return: CarFootprint
        """
        center = translate_longitudinally(rear_axle_pose, vehicle_parameters.rear_axle_to_center)
        return cls(center=center, vehicle_parameters=vehicle_parameters)

    @classmethod
    def build_from_cog(cls, cog_pose: StateSE2, vehicle_parameters: VehicleParameters) -> CarFootprint:
        """
        Construct Car Footprint from COG position
        :param cog_pose: SE2 position of COG
        :param vehicle_parameters: parameters of vehicle
        :return: CarFootprint
        """
        cog_to_center = vehicle_parameters.rear_axle_to_center - vehicle_parameters.cog_position_from_rear_axle
        center = translate_longitudinally(cog_pose, cog_to_center)
        return cls(center=center, vehicle_parameters=vehicle_parameters)

    @classmethod
    def build_from_center(cls, center: StateSE2, vehicle_parameters: VehicleParameters) -> CarFootprint:
        """
        Construct Car Footprint from geometric center of vehicle
        :param center: SE2 position of geometric center of vehicle
        :param vehicle_parameters: parameters of vehicle
        :return: CarFootprint
        """
        return cls(center=center, vehicle_parameters=vehicle_parameters)
```

**`CarFootprint.build_from_rear_axle`**（第 67–75 行）

```python
def build_from_rear_axle(cls, rear_axle_pose: StateSE2, vehicle_parameters: VehicleParameters) -> CarFootprint:
        """
        Construct Car Footprint from rear axle position
        :param rear_axle_pose: SE2 position of rear axle
        :param vehicle_parameters: parameters of vehicle
        :return: CarFootprint
        """
        center = translate_longitudinally(rear_axle_pose, vehicle_parameters.rear_axle_to_center)
        return cls(center=center, vehicle_parameters=vehicle_parameters)
```

### vehicle_parameters — `P/env/miniforge3/envs/convert_nuplan/src/nuplan-devkit/nuplan/common/actor_state/vehicle_parameters.py`

文件 SHA-256 `abef0f3869261467dec6d5641d0554efe99d9314d0338ccc77cbc6be9b3705d5`，4,314 字节。

**`<module>.get_pacifica_parameters`**（第 125–138 行）

```python
def get_pacifica_parameters() -> VehicleParameters:
    """
    :return VehicleParameters containing parameters of Pacifica Vehicle.
    """
    return VehicleParameters(
        vehicle_name="pacifica",
        vehicle_type="gen1",
        width=1.1485 * 2.0,
        front_length=4.049,
        rear_length=1.127,
        wheel_base=3.089,
        cog_position_from_rear_axle=1.67,
        height=1.777,
    )
```

**`VehicleParameters.<class>`**（第 31–122 行）

```python
class VehicleParameters(BoxParameters):
    """
    Class holding parameters of a vehicle
    """

    def __init__(
        self,
        width: float,
        front_length: float,
        rear_length: float,
        cog_position_from_rear_axle: float,
        wheel_base: float,
        vehicle_name: str,
        vehicle_type: str,
        height: Optional[float] = None,
    ):
        """
        :param width: [m] width of box around vehicle
        :param front_length: [m] distance between rear axle and front bumper
        :param rear_length: [m] distance between rear axle and rear bumper
        :param cog_position_from_rear_axle: [m] distance between rear axle and center of gravity (cog)
        :param wheel_base: [m] wheel base of the vehicle
        :param vehicle_name: name of the vehicle
        :param vehicle_type: type of the vehicle
        :param height: [m] height of box around vehicle
        """
        self.width = width
        self.front_length = front_length  # [m] (dist. from rear axle to front bumper)
        self.rear_length = rear_length  # [m] (dist. from rear axle to rear bumper)
        self.wheel_base = wheel_base
        self.length = front_length + rear_length
        self.cog_position_from_rear_axle = cog_position_from_rear_axle  # [m] position of COG wrt. to rear axle
        self.height = height
        self.vehicle_name = vehicle_name
        self.vehicle_type = vehicle_type

    def __reduce__(self) -> Tuple[Type[VehicleParameters], Tuple[Any, ...]]:
        """
        :return: tuple of class and its constructor parameters, this is used to pickle the class
        """
        return self.__class__, (
            self.width,
            self.front_length,
            self.rear_length,
            self.cog_position_from_rear_axle,
            self.wheel_base,
            self.vehicle_name,
            self.vehicle_type,
            self.height,
        )

    @property
    def rear_axle_to_center(self) -> float:
        """
        :return: [m] distance between rear axle and center of vehicle
        """
        return self.half_length - self.rear_length

    @property
    def length_cog_to_front_axle(self) -> float:
        """
        :return: [m] distance between cog and front axle
        """
        return self.wheel_base - self.cog_position_from_rear_axle

    def __hash__(self) -> int:
        """
        :return: hash vehicle parameters
        """
        return hash(
            (
                self.vehicle_name,
                self.vehicle_type,
                self.width,
                self.front_length,
                self.rear_length,
                self.cog_position_from_rear_axle,
                self.wheel_base,
                self.height,
            )
        )

    def __str__(self) -> str:
        """
        :return: string for this class
        """
        return (
            f"VehicleParameters(vehicle_name={self.vehicle_name}, vehicle_type={self.vehicle_type}, "
            f"width={self.width}, front_length={self.front_length}, "
            f"rear_length={self.rear_length}, cog_position_from_rear_axle={self.cog_position_from_rear_axle}, "
            f"wheel_base={self.wheel_base}, height={self.height}, width={self.width})"
        )
```

### scenario_supplementary — `P/env/miniforge3/envs/convert_nuplan/src/nuplan-devkit/nuplan/planning/scenario_builder/nuplan_db/nuplan_scenario.py`

文件 SHA-256 `28cb9004ab629bc89e8b33c9cdd5ea3d8e437cc3687fdc9a181909797a64eb7a`，22,832 字节。

**`NuPlanScenario.get_ego_state_at_iteration`**（第 256–258 行）

```python
def get_ego_state_at_iteration(self, iteration: int) -> EgoState:
        """Inherited, see superclass."""
        return get_ego_state_for_lidarpc_token_from_db(self._log_file, self._lidarpc_tokens[iteration])
```

## 附录 B：证据文件

| 文件 | SHA-256 |
|---|---|
| `stage_b\evidence\attempt_01.json` | `9ce0a5b41af6ddee961e19329b7c0054a3e39bf0cf55d280c0476000123bd57c` |
| `stage_b\evidence\PAYLOAD_MANIFEST.json` | `2afe0f9f1a9a1cceaf9e9bf6567891aa98169cdd7a3835ecfe0089c28ba3df2f` |
| `stage_b\evidence\SSH_EXIT.json` | `1b93b827ebd000704d27cea4bfce446d92fbffddac438fa5184afeab9d10aca7` |
| `stage_b\evidence\stderr.raw` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `stage_b\evidence\stdin.sha256` | `5f633da03c38d57c26c4f967566ec9f092cf56c48848433edf7ae0619b4f4904` |
| `stage_b\evidence\stdout.jsonl` | `ded233cf8db1fbc19447b3d1519b6dbebfe9318367704c4fe5f5ddb2a72c088e` |
