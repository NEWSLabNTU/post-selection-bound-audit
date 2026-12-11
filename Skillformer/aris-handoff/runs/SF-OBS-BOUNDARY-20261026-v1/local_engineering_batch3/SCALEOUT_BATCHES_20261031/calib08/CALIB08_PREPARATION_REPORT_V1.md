# calib08 第一个真实 A 批次本地准备报告 v1

日期：2026-11-01。状态：`LOCAL_PREPARATION_COMPLETE_SERVER_ACTIONS_UNAPPROVED`。

## 1. 目标、账本与锁定

- 目标：A `2021.05.24.16.02.47_veh-35`，Las Vegas / `train_vegas_1` / 18 个 DB。
- 冻结表 `grid_points=974`；记录数约 `884` 只作运行后核对，不作接受门槛。
- 这是 A 账本第一次创建：revision 0 SHA `d95fb5d0d24e1e74fe37fe21e4f706c0312076cfc009385aea441849a317e5b5`，45 个 A 父日志均为 `NOT_STARTED`，无 active attempt。
- 本地生成 plan SHA `b1e17fd244451128e65dade09c7212fefdd541e6ce6f74e0ba13d6990d5c3010`；driver v11 的真实 `load_plan()` 在 Windows Python 3.9.13、`-I -B` 下接受，输出 A / 1 job / 正确父日志。
- gate v8 init 只加入全锁 `scaleout_batch_calib08`；policy `d4b1ae0c359bfe38ba17d04c639a5ae466799b39c64cb0104a6f91a48be6c81d` → `e3b40c1697f2467ce53cf5d66badcf17cc137fd79b244528ae89c47cded56363`，无 true authorization switch，`execution_forbidden=true`。
- `control_upload.sh` 只在本机 WSL 做 `bash -n`，exit 0；脚本正文未运行，没有服务器连接。

## 2. 固定产物

| 产物 | SHA-256 |
|---|---|
| plan | `b1e17fd244451128e65dade09c7212fefdd541e6ce6f74e0ba13d6990d5c3010` |
| control-upload script | `f48d71b51c846ad901bf30162261235336e18710c227f6d4bcec3a2ef54741fe` |
| control-upload manifest | `ae5dbf620de2aa709c177cf9bf64449b05b1bf3a027d495d641d5d2b0485c3b7` |
| extraction request | `a8a08c14ac262fc27831f30ac0f1a5f407b7e6add7c936fc86916b9d938005d9` |
| control policy | `30344d2bf24a7c4dab3ab8cc5f36161e4eef6340375b6e9f3493092d8a548ecb` |
| worker request | `2bd6ffdbc420de8d13074f232d9be4b856f88bf1a830838ec38b5d4e3bf97a48` |
| combined execution request v1 | `3e15b44e42a80ee195fbbae89b55c374d10db09c8f15e14d28700063c2d2c687` |

## 3. 资源估算、依据与局限

- DB `3,228,942,336 B`，map `523,767,808 B`。
- **物理读：**中心约 `1.26 GB`，宽规划带 `0.9–2.5 GB`，相当于硬上限 `5.90 GB` 的约 `15%–42%`。中心值用 calib07 同一 Las Vegas 地图、相近总源字节的实测 `1.2436 GB` 按 `(DB+map)` 比例缩放；没有使用“每页至少物理读取一次”的已否定假设。只有一个真正相近样本，page cache、其他用户和访问模式会造成大偏差，因此不是安全保证。
- **活跃耗时：**约 `180–300 s`，记录数比例中心值约 `248 s`。外层仍允许最多 1,800 s 等闸，父任务上限 1,080 s，总最坏 2,880 s；第一次真实 A 链路可能偏离规划。
- **内存：**最大 RSS 规划 `1.2–1.6 GiB`，依据 calib07 实测 `1,399,512 KiB` 与相近源规模；A 不生成 targets 可能更低，但未走过完整生产链。地址空间硬上限仍为 8 GiB。
- **输出：**按约 884 条与每条 `170,232 B` 估算 `150,485,088 B`，为 `220,200,960 B` cap 的 `68.34%`；按 `max_records=1023` 为 `174,147,336 B`、cap 的 `79.09%`。
- **rchar：**七点 D0/V0 三种未选定模型，以 884 条估计 `6.99–8.10 GB`，以 974 grid 代理估计 `7.73–8.48 GB`；约为当前旧公式上限 `15.55 GB` 的 `45%–55%`。模型留一误差大，且没有 A 实测点。用户已采用的新公式尚未接入生产，本批仍绑定旧公式。
- 机器可执行明细在 `CALIB08_RESOURCE_ESTIMATE_V1.json`；它只是工程风险提示，不是统计区间或科学结论。

## 4. A 覆盖边界与验收

Claude 重审 154 对本地合成覆盖判 `PASS`，但明确指出以下三段没有真实 role A 完整链测试：driver 的 A 循环、worker 调真实 extractor 的 A 路径、首次 A 账本转换。本批是三者首次验证，失败必须关闭。

验收除通用请求外必须检查：

1. `A_future_read=false`，窄义为没有读取未来坐标、朝向、物体或目标；允许且披露时间戳元数据。
2. `future_validity=UNCHECKED_A_INPUT_ONLY`。
3. 没有 targets 目录和 targets manifest。
4. `records + formal exclusions = 974`；记录约 884 只比较数量。
5. 任何未来坐标、朝向、物体或目标读取证据均按严重问题停止。

本批不运行过滤器、不做 K 占用、不读排除内容、不打开 `.npy`、不运行 loader。

## 5. 时间、合并批准与 GPU 请求边界

- 一条用户批准可覆盖按顺序执行的一次 control-upload 和一次 batch-extract；上传必须先验收并登记 PASS，否则提取 gate 不得打开。
- 批准后 4 分钟内启动上传；最晚开始 `20:30`、driver 截止 `20:25`，`21:30` 仅为 plan 占位。
- 时钟记录于今晚 `23:06:26+08:00` 过期。若本批不能在有效计划窗运行，必须先单独询问是否重测时钟。
- 只读 GPU 状态是另一项独立服务器动作，不包含在合并批准里；即便放在同一占用窗口，也必须单独批准并单独验收。
- 提取结束只按通用请求 v4 第 5 节判断释放，不做残留查询。

## 6. 未授权范围

本地准备没有连接服务器、读取真实/mini 数据或数组、使用 GPU、重测时钟或安装。真实 A、GPU 状态读取和任何后续动作仍待用户逐项批准。
