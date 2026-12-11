# CL v0.75 阶段 B-2 报告：只读补读 `BoxParameters`（一次 SSH）

## 0. 结论

**按预写判定：成立（远端 `verdict.result = "PASS"`，exit 0）。**

`half_length` 的实际来源：
- 位置：`vehicle_parameters.py` 本文件的 `class BoxParameters:`（装饰器 `@dataclass` 在第 7 行，类为第 8–28 行）。
- 形式：property `half_length`（`@property` 在第 22 行，函数为第 23–28 行），返回 `self.length / 2.0`，与预写四种形式中的 `length / 2.0` AST 等价。
- `length` 的解析：在 `get_pacifica_parameters()` 所建实例上，`self.length` 解析为 `VehicleParameters.__init__`（第 36–65 行）第 61 行的 `self.length = front_length + rear_length`。该 `__init__` 在运行时执行，不调用其他初始化函数。

由此：
- 14 项核对全部成立：阶段 B 已独立成立 12 项，本次补齐其余 2 项。
- §2.5 的 1.461 m 在代码链上成立：`rear_axle_to_center` → `half_length − rear_length` → `length / 2.0 − rear_length` → (4.049 + 1.127)/2 − 1.127 = 1.461。

**本次没有做的事**：
- 未部署，没有改动 `P/code/task_CL75_h5_serial_v4/` 与 `P/runtime/task_CL75_h5_serial/`。
- 未打开产物目录，未连接调度器，也未发出任何 RPC。
- 没有 import、也没有执行 devkit 代码。
- 除读取文件和 `nvidia-smi`、`id`、`hostname`、`date` 外，没有启动任何进程。
- 服务器上没有写入任何文件。

交付后停。B-3 只做本地准备与 WSL 演练，见 `stage_b3\`，不连服务器。

---

## 1. 执行记录

| 项 | 值 |
|---|---|
| SSH 次数 | 1（`evidence\attempt_01.json`；`evidence\SSH_EXIT.json` 已写，`run_stage_b2.py` 不会再连） |
| 服务器时间（CST，UTC+08:00） | 2026-10-28 13:37:09.362（`nvidia_smi`）→ 13:37:09.383（`done`）；`date` 输出 `2026-10-28T13:37:09 CST +0800` |
| 本机时钟（仅作对照） | 05:41:05.05Z → 05:41:05.80Z；两机相差约 236 s，与 v0.73 登记一致。本报告的时间一律取服务器时间 |
| 远端退出码 | **0**（`verdict = PASS`） |
| stdin（载荷 + 脚本）SHA-256 | `c6660b1d4d803cd6f7b466abdc9c0307df902f3430ddebbb86a588ce823f6a61` |
| 远端脚本 `stage_b2\remote_stage_b2.py` | `91e58f62dee593391b6478a6d225ed89adf1c5145d5b00b253113a49b7c7214c` |
| 本地启动器 `stage_b2\run_stage_b2.py` | `359c26425c235b7adc406bf0f94b713163fb413725ee42a31f94eb6de2a5d39b` |
| 事件序列 | `nvidia_smi → identity → server_clock → vehicle_parameters_full → mro → half_length_source → length_source → files_registered → verdict → server_clock_end → done` |
| 输出 | stdout 23,077 字节；stderr 0 字节 |
| 身份 | `thsxw@newslab-server243`；远端解释器 `P/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -S -`（Python 3.10.22，conda-forge）。只用于静态解析，不是 `convert_nuplan` 的解释器 |

**`nvidia-smi`（第一步执行，rc 0）**：驱动 580.105.08，RTX 5090，显存 155 MiB / 32607 MiB，利用率 0%。进程只有 Xorg（4 MiB）与 gnome-shell（123 MiB），与阶段 B 相同。

SSH 参数为 `-i` 加 `BatchMode=yes`、`StrictHostKeyChecking=yes`、ed25519 主机密钥、`ConnectTimeout=15`；没有查看或传输私钥。`stage_b\` 下的文件均未改动，也未使用。

---

## 2. 读取 1：`vehicle_parameters.py` 全文

- 路径：`P/env/miniforge3/envs/convert_nuplan/src/nuplan-devkit/nuplan/common/actor_state/vehicle_parameters.py`
- SHA-256：`abef0f3869261467dec6d5641d0554efe99d9314d0338ccc77cbc6be9b3705d5`，与阶段 B 登记相同，所以 exit 3 的停止条件没有触发。
- 大小：4,314 字节，138 行。
- 全文：服务器以 base64 与文本两种形式送回。本地核对 SHA 相同、两种形式一致后，存为 `evidence\vehicle_parameters.py.server`，并原样收入附录 A。

**文件结构**（AST）：

| 定义 | 行 | 装饰器 |
|---|---|---|
| `class BoxParameters` | 8–28 | `@dataclass`（第 7 行） |
| └ `half_width` | 15–20 | `@property` |
| └ `half_length` | 23–28 | `@property` |
| `class VehicleParameters(BoxParameters)` | 31–122 | — |
| └ `__init__` | 36–65 | — |
| └ `__reduce__` | 67–80 | — |
| └ `rear_axle_to_center` | 83–87 | `@property` |
| └ `length_cog_to_front_axle` | 90–94 | `@property` |
| └ `__hash__` | 96–111 | — |
| └ `__str__` | 113–122 | — |
| `get_pacifica_parameters` | 125–138 | — |

第 1–4 行是 import：`from __future__ import annotations`、`from dataclasses import dataclass`、`from typing import Any, Optional, Tuple, Type`。第 5–6 行为空行，第 7 行为 `@dataclass`。装饰器各在 `def` / `class` 的前一行；表中行号按 AST 的 `lineno` 记录，不含装饰器行。

---

## 3. 读取 2：`BoxParameters` 的定义与 MRO

- **静态解析路径**：
  1. `get_pacifica_parameters` 返回 `VehicleParameters(...)`，解析到本文件第 31 行的类。
  2. 其基类 `BoxParameters` 在本文件只有一处模块级绑定，即第 8 行的 `class BoxParameters:`，不是由 import 引入的。所以没有读取其他文件，也不涉及 20 KB 的截取规则。
- **`BoxParameters` 的基类**：无，即隐式 `object`。
- **C3 MRO**：`VehicleParameters`（第 31 行）→ `BoxParameters`（第 8 行）→ `builtins.object`。
- **类装饰器 `@dataclass`**：
  - 脚本对类装饰器的规则在 SSH 前已写定：只接受 `dataclass` / `dataclasses.dataclass`，其他装饰器一律判为无法解析，从而判为不符。对应用例是 `test_remote_b2.py` 的 `dataclass_decorated_base` 与 `unknown_class_decorator`。
  - `dataclass` 处理带注解的字段，并生成 `__init__`、`__repr__`、`__eq__`，不会改动类体内的 property。
  - `BoxParameters` 的 `width: float`、`length: float` 都没有默认值，所以不产生类属性。
  - `dataclass` 为 `BoxParameters` 生成的 `__init__` 在运行时不会执行：`VehicleParameters` 自带 `__init__`，且没有调用 `super().__init__()`（见 §4）。

---

## 4. 读取 3：实例上 `half_length` 与 `length` 的实际来源

查找顺序（实例属性）：类型 MRO 上的数据描述符 → 运行时执行的 `__init__` 中的实例赋值 → 其他类属性。远端还核对了：MRO 中没有任何类定义 `__getattr__`、`__getattribute__` 或 `__slots__`，类体内也没有条件绑定或重复绑定。

| 属性 | MRO 逐类 | 结论 |
|---|---|---|
| `half_length` | `VehicleParameters`：类体无定义；`BoxParameters`：类体有 `@property def half_length`（第 23–28 行） | **property（数据描述符）**，来自 `BoxParameters`，优先于实例字典 |
| `length` | `VehicleParameters`：无；`BoxParameters`：只有注解 `length: float`，无值，不是类属性；`object`：无 | **实例赋值**：运行时执行的 `__init__` 是 `VehicleParameters.__init__`（第 36–65 行，形参 `self`），第 61 行 `self.length = front_length + rear_length`，全函数只此一次；`front_length`、`rear_length` 是 `__init__` 形参，函数内未被重新绑定 |

**运行时执行的 `__init__`**：`VehicleParameters.__init__`。其中没有 `super().__init__()`、`X.__init__(...)` 或 `self.<方法>(...)` 调用（`calls = []`），也没有对 `half_length` 的实例赋值。MRO 中其他类的 `__init__` 内，也没有对 `half_length` 的赋值（`unexecuted_init_assignments = []`）。因此 "运行时不可达" 不成立。

**`half_length` 原文**（第 22–28 行，含装饰器行）：

```python
    @property
    def half_length(self) -> float:
        """
        Getter for half length of the box
        :return: half the length
        """
        return self.length / 2.0
```

---

## 5. 预写判定的应用（远端自动判，未放宽）

| 判定条件（PROMPT B-2 原文要点） | 结果 |
|---|---|
| 定义与 `length / 2`、`length / 2.0`、`length * 0.5`、`0.5 * length` 之一 AST 等价（property 的 return 表达式或赋值右侧） | **成立**：property 体除去 docstring 后只有一条 `return`，表达式为 `BinOp(Attribute(Name('self'), 'length'), Div, Constant(2.0))`，即 `length / 2.0` |
| 其中的 `length` 解析为 `VehicleParameters` 类体内的 `self.length = front_length + rear_length` | **成立**（§4） |
| 其他写法、无法解析或运行时不可达 | 均未出现 |

远端实现在预写规则之外只有更严格的要求，没有放宽。这些要求在 SSH 前写定，由 `test_remote_b2.py` 覆盖：
- property 体除 docstring 外必须只有一条 `return`；
- 类装饰器只接受 dataclass；
- 外部基类只允许标准库，并且只读取其类字典；
- 模块级不得有重复或条件绑定；
- 不得有 `__getattr__`、`__getattribute__`、`__slots__`。

**链上复核**（同一份原文，仅作登记，不参与判定）：
- `rear_axle_to_center`：`VehicleParameters` 的 property（第 83–87 行），返回 `self.half_length - self.rear_length`。
- `rear_length`：第 36–65 行 `__init__` 中的实例赋值 `self.rear_length = rear_length`，右侧是形参。
- pacifica 字面值：`front_length=4.049`，`rear_length=1.127`。用 Decimal 计算 (4.049 + 1.127)/2 − 1.127 = **1.461**。

---

## 6. 更新后的 14 项核对表

原文与 SHA 见阶段 B 报告附录 A 与本报告附录 A。

| # | 核对项 | 阶段 B | B-2 后 | 依据 |
|---|---|---|---|---|
| 1 | queries: selects ego_pose rows | 成立 | 成立 | `nuplan_scenario_queries.py` `f3430350…` 第 559–599 行 |
| 2 | queries: joined on lidar_pc.ego_pose_token | 成立 | 成立 | 同上 |
| 3 | queries: EgoState.build_from_rear_axle(StateSE2(row[x], row[y], ...)) | 成立 | 成立 | 同上 |
| 4 | ego_state: waypoint = Waypoint(oriented_box=<car footprint>) | 成立 | 成立 | `ego_state.py` `98d9472a…` 第 43–51 行 |
| 5 | ego_state: car_footprint property returns self._car_footprint | 成立 | 成立 | 同文件第 130–135 行 |
| 6 | ego_state: build_from_rear_axle builds CarFootprint.build_from_rear_axle(rear_axle_pose, ...) | 成立 | 成立 | 同文件第 214–259 行 |
| 7 | waypoint: x = oriented_box.center.x | 成立 | 成立 | `waypoint.py` `87b20717…` 第 86–91 行 |
| 8 | waypoint: y = oriented_box.center.y | 成立 | 成立 | 同文件第 94–99 行 |
| 9 | car_footprint: CarFootprint is an OrientedBox | 成立 | 成立 | `car_footprint.py` `5e89a4ea…` 第 11–97 行 |
| 10 | car_footprint: center = translate_longitudinally(rear_axle_pose, rear_axle_to_center) | 成立 | 成立 | 同文件第 67–75 行 |
| 11 | vehicle_parameters: length = front_length + rear_length | 成立 | 成立 | `vehicle_parameters.py` `abef0f38…` 第 61 行 |
| 12 | vehicle_parameters: rear_axle_to_center = half_length - rear_length | 成立 | 成立 | 同文件第 83–87 行 |
| 13 | vehicle_parameters: half_length = length / 2 | **不成立（无法判断）** | **成立** | 同文件第 23–28 行，`BoxParameters` property `return self.length / 2.0`（§4、§5） |
| 14 | pacifica: rear_axle_to_center = (front_length + rear_length)/2 - rear_length = 1.461 m | 成立（以第 13 项为前提，待定） | **成立（代码链上）** | 同文件第 125–138 行字面值与第 13、12、11 项 |

---

## 7. 远端脚本登记（§6 式）

`stage_b2\remote_stage_b2.py` 是新写的脚本，不是对 `stage_b\remote_stage_b.py` 的修改，阶段 B 的脚本原样保留，未再使用。

| 文件 | SHA-256 | 内容 |
|---|---|---|
| `stage_b2\remote_stage_b2.py` | `91e58f62dee593391b6478a6d225ed89adf1c5145d5b00b253113a49b7c7214c` | 服务器端：核对 SHA、送回全文、AST 静态解析（import 链、C3 MRO、属性查找顺序）、预写判定 |
| `stage_b2\run_stage_b2.py` | `359c26425c235b7adc406bf0f94b713163fb413725ee42a31f94eb6de2a5d39b` | 本地启动器：一次 SSH，已有 `SSH_EXIT.json` 时拒绝运行 |
| `stage_b2\test_remote_b2.py` | `573a1b1dd403bcac534756db4d78ed11bbc49ce7e14a7b0882c235fb5ac0df40` | SSH 前测试，夹具中的 `VehicleParameters` 与 `get_pacifica_parameters` 为阶段 B 登记的服务器原文 |
| `stage_b2\test_remote_b2.out.json` | `e3454292eb0a8d503c463df62c85189e1e772a80c216600347836cdcb6897e24` | **PASS** |

**测试覆盖**：

本机进程内 25 例：
- 成立 11 例：同文件、四种形式、绝对 import、相对 import、包内再导出链、`模块.类` 基类、导入文件超过 20 KB（只登记类与 import 段）、两级 MRO 的 mixin、dataclass 基类。
- 运行时不可达 1 例：只在未执行的基类 `__init__` 中赋值。
- 不符 12 例：`/ 3.0`；多一条语句；`width / 2`；普通方法；抽象 property；类属性；基类把 `length` 定义为 property；`__getattr__`；未知类装饰器；非标准库外部基类；完全未定义；模块级重复绑定。
- SHA 变化即停 1 例。

WSL 端到端 4 例：`python3 -B -I -S -`，Python 3.10.12。成立、不可达、不符、SHA 变化分别得到 exit 0、6、5、3，夹具目录前后不变。

---

## 8. 证据文件

| 文件 | 字节 | SHA-256 |
|---|---:|---|
| `stage_b2\evidence\attempt_01.json` | 426 | `1eac4292c4df6b4bbff5a7df354347dce548f008827c6ce6d6944ac8de407b59` |
| `stage_b2\evidence\PAYLOAD.json` | 411 | `6dd85f00483aab2af7b7a2ae88168304daeec6a5003f20f5a568022c759dce9c` |
| `stage_b2\evidence\SSH_EXIT.json` | 781 | `5ca88ee204dec4bc72aaabf5cbdb1051f678afefd629098f2d04d8ac6b092b5a` |
| `stage_b2\evidence\stderr.raw` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `stage_b2\evidence\stdin.sha256` | 66 | `c3d45a11b2b66d63a5639a06fa143af1a7089c4353d320c85b3ac53a1a744c1e` |
| `stage_b2\evidence\stdout.jsonl` | 23,077 | `e7147418a47c630cd073703462faf58b2c2974bef6f66d6d36f867d3f6375f5c` |
| `stage_b2\evidence\vehicle_parameters.py.server` | 4,314 | `abef0f3869261467dec6d5641d0554efe99d9314d0338ccc77cbc6be9b3705d5` |
| `stage_b2ill_stage_b2_report.py` | 1,671 | `7d892f2fa45cae1b0f54e02ffb9c30483789c8b512aab5b2f23129b3a4f38cbf` |

---

## 附录 A：`vehicle_parameters.py` 全文（服务器原文，`abef0f38…`，4,314 字节）

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional, Tuple, Type


@dataclass
class BoxParameters:
    """Class describing a planar box dimensions"""

    width: float  # [m] Box width
    length: float  # [m] Box length

    @property
    def half_width(self) -> float:
        """
        Getter for half width of the box
        :return: half the width
        """
        return self.width / 2.0

    @property
    def half_length(self) -> float:
        """
        Getter for half length of the box
        :return: half the length
        """
        return self.length / 2.0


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
