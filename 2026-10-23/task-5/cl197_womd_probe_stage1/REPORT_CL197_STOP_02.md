# CL197 停止报告 02：原生地图预处理空掩码异常

报告时间：2026-11-15，Asia/Taipei（UTC+08:00）。执行依据：主派发、补充 01、补充 02。状态：输入生成停止；未进入模型核对、账本前向或评分。

## 停止点

服务器在 **2026-11-14 23:59:25 +08:00** 写入 `/mnt/evo/thsxw/womd_probe/stage1/STOP_inputs_shared`，随后输入进程退出。主派发要求原生输入核对先于前向，核对未全部完成，不进入后续步骤；原生计算未作修改，失败窗口未排除、未跳过、未重跑。

| 项 | 实测 |
|---|---:|
| 固定窗口总数 | 5,954 |
| 已完整落盘窗口 | 484 |
| 原生输入逐位一致 | 484/484 已完成窗口 |
| 原生 collate 张量逐位一致、Track.id 槽位核对 | 484/484 已完成窗口 |
| 删除后原槽位写回核对 | 6,408/6,408 |
| 失败窗口序号 | 484（从 0 开始），即第 485 个窗口 |
| 已完成缓存 meta SHA 不符 | 0/484 |
| 已完成缓存 npz SHA 不符 | 0/484 |
| 输入 DONE 标记 | 无 |
| 本任务输入进程仍存活 | 否；00:19:51 核对 |
| 模型加载 / 前向 / 评分 | 0 / 0 / 0 |
| GPU 分配 | 无，输入步骤仅 CPU |
| 续跑次数 | 0 |

原始错误栈的调用链：

```text
prepare_inputs.py:83
  dataset.process(dataset.preprocess(scene))
unitraj/datasets/base_dataset.py:415 -> get_map_data
unitraj/datasets/base_dataset.py:756
  segment_index_list.append(find_true_segments(in_range_mask[i]))
unitraj/datasets/common_utils.py:197
  ... if mask[indices[i]]
IndexError: index 0 is out of bounds for axis 0 with size 0
```

该次调用位于原生 AutoBotDataset / BaseDataset 路径；不是模型前向，也不是评分。异常发生时尚未进入该窗口的候选重建和逐位比较。未进一步读取失败场景的轨迹、坐标或逐对象明细作诊断。完整源代码错误栈原样保存在 `stop02_evidence/inputs_traceback.txt`。

## 绑定

本机主派发、补充 01、规则、CL196 最终报告、cl152_desc.py、cl172_analysis.py 的六项绑定均通过；补充 02 新增绑定通过。停止报告 01 保留原 SHA，不作改写。

| 对象 | 实测 SHA-256 | 结果 |
|---|---|---|
| 补充 02 | `b2e699708952f8a3f935922589876229a2e0e26d09934dac22d4e5b1e723fa4b` | 与用户消息一致 |
| 241 stage0/windows.jsonl | `2dc8724f422dad61a50ac636c1284bd5af87d0a072b9047ac8ec8384eaa8f544` | 一致 |
| 20261007 权重 | `e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645` | 一致 |
| 20261008 权重 | `2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381` | 一致 |
| 241 CL165 工具包 | `914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26` | 一致 |
| 已部署 prepare_inputs.py | `13982b80ef8bab1bc2379facf269523962401c271446a0ab0332e722bea390e5` | 与本机部署字节一致 |
| 部分缓存 WINDOWS.jsonl | `e5c61d3d8828c08921c3894f23eb198e3e68dc5e8a25ac244d094e122be10c23` | 仅含已完成的 484 窗口，非完整输入缓存 |

20261007 权重的实际路径为 `/home/thsxw/cl131/formal_s20261007/ckpt/epoch=100-b32f9d9371c094e85.ckpt`。首次只读预检误用 20261008 的文件名后缀，记录为文件不存在；随后由 CL135 的 s1_copy.sh 定位正确文件。没有使用替代权重；输入进程启动核对及停止后独立重算均为登记 SHA。

输入脚本在第一个窗口前还核对了 `bound_seed2.json` 所列全部 UniTraj 源文件、配置和 provenance 文件绑定。原生 base_dataset.py 为 `c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3`，common_utils.py 为 `f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a`。

## 运行方式与资源

输入生成使用 `setsid nohup nice -n 19 ... python -B prepare_inputs.py > inputs.log 2>&1 < /dev/null &`，PID **1581847**。部署时间 **2026-11-14 23:58:35.843471 +08:00**；输入进程 CPU 运行，CUDA_VISIBLE_DEVICES 为空。

首次进度查询为 **2026-11-15 00:19:02 +08:00**，距启动超过 20 分钟；确认 STOP 后于 **00:19:51** 只读收集最终证据，不是继续轮询。每次远端操作先执行 nvidia-smi。输入停止后没有部署总控/种子工作进程，没有终止任何进程。

| 资源检查 | 数值 |
|---|---:|
| 23:56:18，/mnt/evo 剩余字节 | 266,543,509,504 |
| 00:19:51，/mnt/evo 剩余字节 | 206,524,567,552 |
| 50 GB 磁盘停止线 | 两次均在其上 |
| 本任务 GPU 进程 / OOM | 0 / 0 |

两张 GPU 上已有其他进程，未操作；原始 nvidia-smi 记录保存在 SSH #2–#5。没有连接 243，没有 sudo、删除文件、重连 VPN 或向已有终端发送输入。

首次 SSH #1 在本机受限环境中返回 `Permission denied`，未连接服务器；获准执行同一只读命令后，#2–#5 均为 rc=0。所有连接均经本任务 `phase_b/ssh_log.py`，BatchMode=yes；该文件从 CL196 原样复制，仅日志写入位置随目录改变。

## 真值访问边界

未来真值用于评分的访问次数为 **0**；服务器没有生成 `WOMD_TRUTH_ACCESS_*` 评分日志。

输入阶段沿用 CL131/CL196 的“完整场景 pickle 反序列化后立即将未来字段置零”的路径。该操作进行了 **485 次**，其中 484 个窗口完成、1 个在地图处理失败。完整反序列化会使未来字段短暂进入内存，之后全部轨迹帧 21 以后赋零，动态信号只留历史，才进入原生预处理；没有使用未来帧值计算输入、误差或判读。

这 485 次反序列化没有逐次写访问时间/文件记录，不能将“评分访问为 0”表述成“含未来字段文件从未被读取”，也不能以事后记录充当服务器原始逐次访问日志。此边界事实同步记入 `WOMD_TRUTH_ACCESS_LOG.md`；后续执行前需一并明确其是否满足主派发的读取约束。nuPlan dev 真值未打开。

## 未执行的部分与保留产物

- 两颗种子的重复前向核对：未执行。因此四项无标签核对没有全部完成。
- 动作总数与按 CL165/CL167 速度折算用时：未计算；未到补充 01 所定“生成输入之后、前向之前”的报告节点。
- 域外诊断、E、H/Hcomb 及比值、Hdel、最坏损失、可加性、候选对齐和标注对照：全部未计算。不是“不通过域外诊断”，也不作数值判读。
- 本机已准备的后续总控、账本、评分和统计包装器未部署、未运行。七项合成测试通过不代表服务器执行通过，相关文件与 SHA 清单保留。
- `/mnt/evo/thsxw/womd_probe/stage1/` 的脚本、日志、STOP 标记、484 个已完成输入块及索引全部保留。原数据、权重和工具未改动。未下载缓存、轨迹、坐标或逐对象/逐窗数据。
- 未生成冒充完整结果的 REPORT_CL197.md；停止报告 01 及其历史清单保留。

## 停止证据 SHA-256

| 文件 | SHA-256 |
|---|---|
| stop02_evidence/inputs_traceback.txt | `58eecea12ab75c0169499d5105a6ed4056d8f6ea54f05683800a757a14226a41` |
| stop02_evidence/STOP_inputs_shared | `5743f30b6319e239d0382b2853d1550f67073c2d5cfff4a65b244b011cbec82e` |
| stop02_evidence/RUN_STATE.md | `0b14a87bab73a7bbf4e5b713f83194ec06bbf23a28a440b9bd7e8dccbe2cde91` |
| stop02_evidence/INPUT_STOP_SUMMARY.json | `dd6f5ab2ee9d25639b30a85e44c1886876cf0365852eed910a0374dafd173a18` |

恢复执行需要处理原生地图空掩码的裁定，以及上述输入反序列化/访问日志边界的确认；本次不自行补空地图、不删场景、不改原计算、不重新运行。
