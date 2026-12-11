# CL v0.97 G1 配置部署报告

结论：**配置已部署，工具退出 0。** 这只是配置部署，不验收任何产物。G3a、G3b、G4、验收和 CL94 D0 都不在本次范围，工具已停。

## 1. 依据与执行

- 批准附言 `APPROVAL_NOTE_CL_v0_97_G1_execution.md` 07dfea1ce5fd0185064cda3aab4384cdc6ac66c0e1f23512b2eff1ac326ef55a。执行前核对：附言绑定的申请、清单（32/32）、runner、公共部分、stdin、配置，全部相符。
- 用户现场确认原文（逐字，已记入 `PAYLOAD.json`）：「确认，VPN已经连接，闲置会话、后台任务已经处理。」
- 本地列示：确认前一次（退出 5）；带确认时再列示一次，问题列表为空。
- **SSH 恰好一次：** 本机 2026-10-31 16:12:13–16:12:14，rc 0，stderr 0 B，stdout 55 行，全部可解析，末行是 `done`，`remote_completion_unknown` = false。等待上限 1,800 s，实际约 1.6 s。
- stdin 00ed65db45a1992256659b0deb85ebeb4d3cfb4736e2cc11e455d9985c2e850d。
- 服务器时钟 16:08:14 +0800，比本机慢约 4 分钟，与此前记录一致。账号 `thsxw`，主机 `newslab-server243`，boot_id `7658771b-7493-4a22-b3c4-0ed353b1a808`，Python 3.10.22。

## 2. 写前判定（三栏）

| 栏 | 内容 |
|---|---|
| 工具原判定 | `UNKNOWN_PRESENT`；false 为空；unknown 只有 `process_scan_driver_rule` |
| 按点名风险例外的评估 | 这一项由本会话 sshd 缺口覆盖（附言 76a7d1be 第 3 点）；未覆盖的未知为空 |
| 是否允许继续 | 允许 |

其余 15 项判据都是 True：`nvidia-smi` 在先、账号与主机、载荷身份、目标不存在、基底配置 SHA、代码 SHA / 0444 / 清单、控制目录与 `acceptance` 存在、TOKEN 目录和记录不存在、扫描规则、无 `h5-*` scope、`OUT` 树可读。

### 本会话 sshd 缺口（风险接受登记）

本次独立判定，15 项结构条件全部成立。判据保持 unknown，不改写为 True，也不宣布该进程确实没有引用产物。

| 项 | 实测 |
|---|---|
| PID / start_ticks | 1568290 / 691139120（不是 G2 的 1510837） |
| 四项 UID | 全部 1000090 |
| PPID / sid | 1568250 / 1568250 |
| cgroup | `/user.slice/user-1000090.slice/session-21069.scope`（祖先链同一 cgroup） |
| 祖先链 | 1568292（python）→ 1568291（sh）→ 1568290（sshd），链上确认；链止于 1568250（sshd，有效 UID 0） |
| 不可读项 | cwd、exe、fd、root，均为 denied |
| 其他覆盖缺口 | 全部为 0 |
| 可读引用 | 空；项目进程 0；`h5-*` scope 0 |
| 范围外 | 其他账号 1,034 个进程未读。驱动的扫描比这更宽，届时它自己判断 |

## 3. 写入

- **唯一写入：** `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/serial_config_c2r_v4_1_accept_0001.json`
- **方式：** 写前目标确认不存在；排他创建，写入 109,657 B，fsync，`fchmod` 0444，关闭。没有覆盖、删除或补救。

## 4. 写后核对

| 项 | 结果 |
|---|---|
| 类型 | 普通文件，非链接 |
| mode | `0o100444` |
| 大小 | 109,657 B，相符 |
| 全 SHA | 629c34730bef8e2bc186ffc88a54b88fee7f13ccd1be55d2b19dfd01e8daeea2，相符 |
| `CODE` 清单、SHA、mode | 前后不变 |
| `OUT` 树 | 前后不变，两次都是 25a1e50d071e7ad4f3c81e647ca3f5eca0f082b21ccb257f83a98dd5708ae6a0（9 条目、8 文件、allocated 10,810,093,568 B） |

## 5. `load_config`（按部署路径）

绑定解释器 `-B -I`，子进程，cwd = 控制目录，参数不含产物路径。返回码 0，stderr 空。输出：`schema` 为 `cl75-serial-config-v4.1`，`acceptance_batch_ids` 为 `train-s02-batch-0008`、`train-s02-batch-0001`。

## 6. 这份报告不能说明的

- `OUT` 树值相等只是 stat 层面的当次读数。G1 没有读 `0.h5`，也不代替 EXPECT / VERIFY。
- `load_config` 通过不代表驱动一定接受 G3a：`check_code`、参数比对、引用扫描都由驱动届时执行。
- 这是 16:08（服务器时钟）的快照。G3a 启动前要全部重读，不沿用这里的读数。
- G3a 的 external 四项未知、断连存活的服务器策略，本次都没有触及，也没有验证。

## 7. 证据

`evidence\g1\attempt_01\`；再跑会退出 4。

| 文件 | SHA-256 |
|---|---|
| `stdout.jsonl` | f5a9bb748d8a886a1b4cc31fca5200484ca0cd140b6a07b25c58b4bf747dab0c |
| `G1_JUDGEMENT.json` | 7bc59835bfbb515017884f6c79b923457d12af81e7df83f7cf9eda166a0a3bcf |
| `SSH_EXIT.json` | 53d509e882a6142a78adfc5335e27f791c3fc7db84cc8209dbcb181d1e6477d5 |
| `attempt.json` | b34e4c2b742a60377959a6c2c6d559d58c1a1329842f9485655667e0b2011c52 |
| `PAYLOAD.json` | ce3f9e26c9becddc51d5555c6a9717b492c840ab8409ad9020f6cef4b74c6bea |
| `stdin.sha256` | 539657443216335fb8ff0582b9527ad05ad4c3a6029c3d8ac004bdbdf56ab73d |
| `stderr.txt` | 空 |

确认前的列示：`evidence\local_scan\g1_scan_20261031T081005.614291.json` b121edcacb4d53e7f004d080a760a8675d2fffe2d04cd2ac787596f03318a60e。
