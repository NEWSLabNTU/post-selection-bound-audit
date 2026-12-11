# CL v1.01 F3 本地开发报告

状态：本地实现完成；16/16 指定测试通过。日期：2026-11-03（Asia/Taipei）。

## 绑定与范围

- 首个操作核对提示文件 SHA-256：`2e5507f9d443526899ab86ce59db57f4614860fb37553107c9c8a28db3c4102d`，完全一致后才读取要求。
- 第 1 节五个带 SHA 前缀的依据文件均匹配；资格依赖完整 SHA 与提示一致。对应 cl80 测试也已读取并登记 SHA。
- 本轮只创建第 3 节的六个文件；上一轮 `REPORT_CL_v1_00.md`、`FINAL_SHA_CL_v1_00.txt` 保留不改。
- 不使用 `stat_inference.py`。采用 23:37 裁定及 v1.01 第 2.3 节的评分器内专用 bootstrap。
- 两个模块合计 345 行（参照 105，评分器 240，含注释和空行）；只依赖标准库、numpy 和指定只读资格模块。

## 相对 cl80 草稿的改动

1. 参照模块明确输入为目标对象的中心坐标历史；保留 CV 最近连续有效帧回退、速度、帧对、帧数与秒数滞后。
2. 保留六模态的顺序、圆弧闭式公式和均匀概率；减速位移用截断到停止时刻的时间计算，停止后保持不动。
3. 历史锚点无效由草稿的普通「参照不可用」改为抛错；只有无连续有效帧产生参照不可用。保留零速度及回退计数。
4. 评分器按指定绝对路径只读导入真实 `eligibility_v1_0_1.py`，导入前核对完整 SHA；不复制、不修改依赖。
5. 以完整三字段锚点身份查找权威窗口并核对其锚点时间；调用真实 `ego_evaluation_eligibility` 取得权威掩码。
6. 输入名单改为显式要求 `vehicle_id`、`date`；不在评分器中解析 recording_id 或补造字段。字段来源见下节。
7. 权威掩码与 H5 掩码前 30 帧逐帧一致后，仍须 30 帧全部有效；名单上应有效而无效、掩码不一致均抛错停止。
8. ADE、minADE@6、Top-1 末有效帧 FDE 及配对差值统一从 m 转为 mm；保留最高概率模式、同概率取最低索引的草稿约定。
9. 固定模型六模态，仅使用未来前 30 帧坐标；增加形状、有限值及缺字段检查，主要错误带记录身份和字段。
10. 保留逐条覆盖报告及完整名单；缺记录计覆盖缺口；参照不可用仍计算模型指标，仅不进入配对比较。
11. 按 recording 内窗口均值、同 vehicle-day 的 recording 均值、vehicle-day 等权聚合；日键使用 `(vehicle_id, date)`。
12. 分别报告共同子集聚合及全部可评分窗口的三个模型指标；报告参照不可用数量、记录、日和回退滞后。
13. 新增固定专用 `paired_bootstrap` 与双比较门判据；替代草稿仅预留日级行、尚未执行 bootstrap 的状态。
14. 将原合并测试拆为两个指定测试文件，严格对应清单 1–16；不保留清单外测试，每个测试注明小数字手算过程。

## 坐标系结论及上游证据

结论：`obj_trajs` 的目标历史、`center_gt_trajs[..., :2]` 和模型 `predicted_trajectory[..., :2]` 均为以中心对象 t0 位置为原点、按负 t0 航向旋转的局部坐标。数学形式为 `R(-heading_t0) * (p - p_t0)`（列向量写法），朝向轴与中心对象 t0 航向对齐。

以下路径前缀 U 为 `D:\Codex\2026-10-23\task-5\readonly_consumer_binding_20261026\originals\project\unitraj\`：

- `U\datasets\base_dataset.py` 第 315 行：`current_time_index = past_len - 1`；本任务 past_len=21，故 t0 索引为 20。
- 同文件第 363–365 行：历史截至当前帧，未来从下一帧开始；第 667 行：中心状态取该对象当前帧。
- 同文件第 544–549 行：历史轨迹使用中心位置与中心航向变换；第 572–579 行：变换后位置进入 `obj_trajs` 的前部；第 608 行亦明确前三维为位置。
- 同文件第 585–598 行：未来使用同一中心位置、航向变换，再选择目标对象形成 `center_gt_trajs` 与掩码。
- 同文件第 692–696 行：先减中心位置，再以 `angle=-center_heading` 旋转；`U\datasets\common_utils.py` 第 147–158 行给出实际二维旋转矩阵和乘法。
- `U\models\wayformer\wayformer.py` 第 145–154 行输出轨迹，第 163–182 行使用上述 `obj_trajs` 并直接与 `center_gt_trajs` 计算损失，没有先转回世界坐标。
- `U\models\autobot\autobot.py` 第 334–348 行输出轨迹，第 355–383 行同样使用局部历史并直接与 `center_gt_trajs` 计算损失。
- `U\models\base_model\base_model.py` 第 141–146 行：官方评估另行按正中心航向旋转并恢复平移，印证原输出仍为局部坐标；第 236–245 行直接计算预测与局部真值距离。
- 单位沿用任务规定的 m 输入：`base_dataset.py` 第 180–195 行直接接收位置，第 692–696 行只有平移、旋转，无尺度变换；本评分器距离结果乘 1000 输出 mm，不改原生 60 帧指标。

参照输入 `history_xy` / `history_valid` 对应上述 `obj_trajs` / `obj_trajs_mask` 中由 `track_index_to_predict` 选出的目标对象历史。模型选择目标历史的出处为 Wayformer 第 164–170 行、AutoBot 第 356–362 行。真实 H5 字段适配和模型前向不在本轮实现范围。

## vehicle_id、date 来源

只读代码证据可追溯到已登记的 canonical vehicle-day，未读取真实名单或猜测真实字段值：

- `D:\Codex\NewsLab RTX5090\数据集\split_registration_v1\code\register_split_v1.py` 第 107–116 行的 `canonical_day` 明确定义日期、车辆及 `date_veh-ID` 日键；第 212–221 行将该来源写入登记记录。
- `D:\Codex\NewsLab RTX5090\数据集\split_registration_v2\code\register_split_v2.py` 第 115、123–129、347–354 行从 v1 登记读取并原样沿用 `vehicle_day`。
- `D:\Codex\2026-10-23\task-3\task_B_stage\repro\enumerate_dev_anchors.py` 第 250、277–280、419–436 行从 development split 复制 `vehicle_day` 到正式 dev 锚点名单。
- `D:\Codex\2026-10-23\task-5\cl63_serial_driver\dev_inputs\build_dev_inputs.py` 第 33–35、102–107 行继续复制名单日键和完整锚点身份。
- `D:\Codex\2026-10-23\task-5\plan_2026-10-31_first_training\f1_facts\f1_city_facts.py` 第 6–7、18–19 行明确绑定 development split SHA，并将 canonical 日键分成字面日期与车辆标识。这是已有来源规则。

评分器只接收调用方从该登记来源显式提供的 `vehicle_id`、`date`；缺字段即停止，不从身份字符串自动推断。测试中的 v/d 等字段均为显式合成值。

## bootstrap 与接口

- 每组先分别按三级规则聚合模型、参照，再逐日相减（mm）；两组使用同一参照可用共同子集。
- 不分层，有放回抽 N 个日；R=10,000；每组各自新建 `Generator(PCG64(20261021))`。
- 统计量为重抽 d 算术均值；排序后上界下标为 `ceil(0.975*10000)-1 = 9749`。
- 每组须原均值 < 0 且上界 < 0；两组均满足才通过。N<2 或非有限值记不可计算、不通过，不删日、不补抽、不填值。
- 调用：`score(eval_list, h5_records, authority_windows, model_outputs)`；后三个映射均以完整三字段身份为键；权威窗口值含 `scenario`（51 帧）及 `timestamps_us`。
- 上游函数内部变量名为 `future_mask`（依赖第 234 行），实际返回键为 `future_scoring_mask`（第 249 行），实现使用该真实返回键。其原始 eligible 仅要求至少一帧未来有效，本评分器另行执行本轮指定的 30/30 完整资格规则。

## 测试结果、停止及未确认点

- 命令：`python -B -m unittest discover -s cl100_f3_scorer/tests -p 'test_*.py' -v`。
- 最终结果：`Ran 16 tests ... OK`；参照 8 条、评分器 8 条，恰为清单 1–16。所有夹具均为合成小数字，资格掩码来自真实只读函数。
- 测试 9 同时验证第 31–60 帧非有限值不参与 F3；未改动上游原生 60 帧指标。
- 本轮无触发停止的问题；坐标系与字段来源已完成上述本地代码核对。
- 真实名单逐条值、实际 H5 覆盖与真实坐标张量数值未运行确认，属于本轮明确排除的真实数据工作；未读取真实数据、连接服务器、运行模型或做 bootstrap 生产计算。
- 未开展评估入口、重复模型前向、D2、F1、confirmation 或性能工作。交付后停止。

## v1.02 修正

- 首先核对 v1.02 提示 SHA-256：`f3491f58634489b1f168a99a38a65463ab91387d3d7cfb6d5a1a3bd0cd7016c4`，完全一致。
- `ego_scorer.py` 原第 22–29 行改为现第 22–37 行：删除写死路径及自动导入，调用方先执行 `load_eligibility(path)`；导入前仍核对原完整 SHA，不设默认路径、不读环境变量、不搜索路径。
- `tests/test_ego_scorer.py` 第 14 行显式传入相对仓库位置的资格模块路径；测试函数及夹具不变，总数仍为 16。
- Windows 验证：`python -B -m unittest discover -s cl100_f3_scorer/tests -p 'test_*.py' -v`，16/16 通过。
- 其余代码和评分规则未改；v1.01 清单保留，新增 `FINAL_SHA_CL_v1_02.txt`。未连接服务器、未读取真实数据，交付后停止。
