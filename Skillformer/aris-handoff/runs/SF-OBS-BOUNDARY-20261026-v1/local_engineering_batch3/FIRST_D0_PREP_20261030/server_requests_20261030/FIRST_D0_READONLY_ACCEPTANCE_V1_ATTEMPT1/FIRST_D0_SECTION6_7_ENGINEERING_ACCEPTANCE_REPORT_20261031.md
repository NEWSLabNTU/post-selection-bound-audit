# 首个 D0 白名单只读工程验收报告

- 合同：`SF-OBS-BOUNDARY-20261026-v1`
- 父日志：`2021.05.14.00.01.18_veh-30`
- 报告范围：`FIRST_D0_READONLY_ACCEPTANCE_REQUEST_V1.md` 第 6、7 节，以及 `HARD_LIMIT_PLAN_V4_DRAFT.md` 第 7 节
- 状态：**确定性工程门槛通过；等待 Claude 核对；未登记首个 D0 正式完成**
- 边界：只做工程核对；没有打开任何 `.npy` 数值数组，没有读取 DB 或地图，没有运行 loader，没有做科学分析，也没有授权后续消费。

## 1. 授权、复审与执行身份

| 项目 | 值 |
|---|---|
| 用户批准的请求 | `FIRST_D0_READONLY_ACCEPTANCE_REQUEST_V1.md` |
| 请求 SHA-256 | `5a62485aa405d663f277267c70770b3563018d651c9a3bbb20a44260902c42cf` |
| 执行器 | `first_d0_readonly_acceptance_runner_v1.py` |
| 执行器 SHA-256 | `48f18a7cdbd72078665362cafb633d7a903a19f930c23ad1bb6925d7b695f30e` |
| 服务器只读脚本 | `first_d0_readonly_acceptance_v1.sh` |
| 脚本 SHA-256 | `61b7b086ee8841df8e3b05007e6b6c31e85d8d015409abe7fb95e92348e6c1f8` |
| cross-family 复审 | `085-first-d0-readonly-acceptance-v1-cross-family.response.md`，Claude Opus 5.5，同一会话、非 fresh，结论 PASS |
| 复审回复 SHA-256 | `9a35f251e4d90d4afd176b7545c98e1c28ca99f18aa5cc0c3d59887f45828a30` |
| 复审 meta SHA-256 | `b9a6188eb25ba75f77c1ae0103f583fa087a869c4431e61e847594bcb352a846` |
| 执行次数 | 1/1；没有重试、没有清理 |
| 执行器返回 | 0；只表示白名单回读和确定性检查通过，不单独构成首个 D0 正式完成 |
| 执行前 policy SHA-256 | `550261954c35a1fa521f08f94f4f0f098a92d70e24073bd41866f4a9e2094f32` |

执行返回后已先重新上锁，再解读本地证据。所有服务器、真实数据、提取、loader、mini、安装和 GPU 开关均为 false。

## 2. 白名单回读完整性和边界

回读 bundle 状态为 `READBACK_AND_DETERMINISTIC_GATES_PASS_PENDING_SECTION7_REPORT`。服务器端脚本没有写文件；没有列目录；没有读取数值数组、DB 或地图；没有运行 loader。bundle 共 14 个白名单文件，内容字节数 48,167 B，没有 pending 输出。

| 白名单文件 | 字节 | 本地重算 SHA-256 |
|---|---:|---|
| `supervisor_receipt.json` | 5,893 | `a1da6895b0edf710cad333aa07fb4d4e0b27cab9646b943cf4e77b9b08b92148` |
| `stderr.bin` | 21,964 | `d9467a5e5ae86f2f983cb11f176c3d91264da551ac72edd0b49d3897e5436567` |
| `stdout.bin` | 2,447 | `40041f202d47ce25e1eb46637c3785962da6c8857324073b099236d64632b7a3` |
| `gnu_time.txt` | 2,043 | `6df8e4b639824935804464eff1069fbff19529a273a23cefb5e4b290cdefd7f0` |
| `preflight.txt` | 86 | `2686f759fe5e1e83b316f8d287666bace21efec5ef9f923b17cbf0c35266b399` |
| `postflight.txt` | 87 | `a68688740d9589dde4cd84b75a561294c93714dceb0172185eb2c9b5753ecf4a` |
| `supervisor_exit_code.txt` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` |
| `hard_limits.txt` | 86 | `188be76ce39812326bb38427767c9518aa5f3624f053fb75ec6ddfce42d22310` |
| `output_sha256.txt` | 4,378 | `74b0bf077b02450c7da285283ffda87f19dbd4be520331ff7af9ccfe1846ac5f` |
| `control_sha256.txt` | 1,207 | `afa92b38af87f35a8ce27d3071486090528500adad502f9a8ae34fa54c6d396a` |
| `summary.json` | 2,447 | `40041f202d47ce25e1eb46637c3785962da6c8857324073b099236d64632b7a3` |
| `inputs_manifest.json` | 3,573 | `20e0d35e2ae1379909e34ec635b390fd4da3768c39bd7afce5a358243ef917a7` |
| `targets_manifest.json` | 2,737 | `f5b07aaf8e23594141ecb6b8f312645b66d6b05ca372f4a414988006d60ad027` |
| 父日志 `exclusions.json` | 1,217 | `099a6ae90ed2afec14b1b56ad42826dfa09a330f9c1b05336b3099a287e03092` |

请求规定的六项强制 SHA 均逐字匹配原提取 stdout 中的完整值。完整 `output_sha256.txt` 解析出 20 项，完整 `control_sha256.txt` 解析出 7 项；其内容和解析结果保存在 `ENGINEERING_METRICS.json`，本次没有据此打开任何数组。

本地传输证据：

- `001_readonly_acceptance.command.json` SHA-256：`cfbe9ce0a407d202778ef132b916bf9912064dee6e86f37ffae698d88c81b6e0`
- `001_readonly_acceptance.receipt.json` SHA-256：`f30448f8aec58b47e542f7c56f8096bfb04fd2006f7c2cc4696491dba5f24e92`
- 原始 bundle stdout SHA-256：`02db14c4066e9f3791e7b4edfc1d20856a744973ebd1f36e78fc7a1eca0aa126`
- 本地传输 stderr 为空，SHA-256：`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- `SUMMARY.json` SHA-256：`2ed67c5f9e3fa4d8882ef1cac2ae5423770f59bd9ed8a89194836048db08299c`
- `ENGINEERING_METRICS.json` SHA-256：`feb36455c16cee4969aca82b00909127045895dadebaea792106387f87708c4d`

## 3. 记录数和正式排除

| 项目 | 结果 |
|---|---:|
| 实际记录数 | 239 |
| 正式排除数 | 10 |
| 请求中的 `max_records` | 248 |
| `248 - 239` | 9 |
| 正式排除数是否等于 `248 - 239` | **否** |

正式排除原因分布：

- `missing_anchor_grid`：6
- `missing_future_grid`：3
- `missing_history_grid`：1

工程判断：事实是 `records + exclusions = 249`，而 `248 - records = 9`，两者不相等。本报告不把请求里的 `max_records=248` 擅自解释为精确的候选窗口总数，也不作科学分析；这一差异如实保留，交由 Claude 核对。

## 4. 硬上限、占用比例和时间

| 指标 | 实际值 | 上限 | 实际/上限 |
|---|---:|---:|---:|
| 最终物理读盘 `read_bytes` | 808,968,192 B | 3,436,396,544 B | 23.5412% |
| 最终 `rchar` | 2,351,050,314 B | 5,692,522,496 B | 41.3007% |
| 最终可见输出字节 | 40,930,734 B | 67,108,864 B | 60.9915% |

- GNU time 最大 RSS：995,028 KiB。
- wait4 记录中的最大 `ru_maxrss_kib`：995,028 KiB。
- GNU 墙钟：`0:36.62`，即 36.62 s。
- 监督器自身墙钟：36.674714 s。
- 三项均未触发上限；`early_stop_trigger=null`、`final_limit_trigger=null`。

## 5. 每个进程的最终计量

两条最终进程记录都使用 `waitid(WNOWAIT) + 预打开 /proc/<pid>/io + 回收前 wait4`，不是依赖轮询作最终判定。轮询只承担中途提前停止。

| PID / identity | exit / wait | proc rchar | proc read_bytes | proc wchar | proc write_bytes | wait4 ru_inblock | wait4 ru_oublock | wait4 ru_maxrss_kib | 物理 I/O 交叉核对 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `1026088` / `1026088:688925125` | 0 / 0 | 2,350,213,471 | 808,964,096 | 40,969,532 | 41,025,536 | 1,580,008 | 80,128 | 995,028 | `both_nonzero` |
| `1026091` / `1026091:688925132` | 0 / 0 | 836,843 | 4,096 | 0 | 0 | 8 | 0 | 17,788 | `both_nonzero` |

`ru_inblock` 是块输入操作次数而不是字节数；门禁只核对其与 `read_bytes` 的零/非零一致性。

## 6. 压力读数

首个 D0 提取动作本身：

| 时点 | load1 | MemAvailable | I/O PSI some avg60 | I/O PSI full avg60 |
|---|---:|---:|---:|---:|
| preflight | 2.01 | 47,113,280 KiB | 0.05 | 0.05 |
| postflight | 2.59 | 46,847,600 KiB | 4.33 | 4.33 |

本次白名单只读验收动作的 preflight：

| load1 | MemAvailable | I/O PSI some avg60 | I/O PSI full avg60 |
|---:|---:|---:|---:|
| 2.30 | 47,845,568 KiB | 0.35 | 0.32 |

四项预检通过后才执行白名单读取。

## 7. `stderr.bin` 完整内容和工程判断

- 文件大小：21,964 B。
- SHA-256：`d9467a5e5ae86f2f983cb11f176c3d91264da551ac72edd0b49d3897e5436567`。
- 文件非空；共有 152 个非空文本行，即同一组两行警告重复 76 次。
- 完整文本中没有 `Traceback`，没有 `ERROR`，没有异常退出记录。
- 工程判断：这是 nuPlan 地图工具在把包含无效值的列转换为整数时发出的重复 `RuntimeWarning`。结合 leader exit 0、监督器 `errors=[]`、没有触发限额以及全部确定性门禁通过，本报告不把它判为本次执行失败；但它是必须保留的工程告警/局限，等待 Claude 对本判断作独立核对。

以下代码块逐字呈现完整 UTF-8 内容，没有省略：

```text
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast
  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]
```

## 8. `HARD_LIMIT_PLAN_V4` 第 7 节逐项结论

1. **PASS — supervisor 身份与完成状态。** supervisor v4 SHA-256 为 `cb9c70905eebe0176c966a24aa8082629b906b53b275eeac4029a45c32bc279f`；receipt schema 为 `skillformer_proc_io_supervisor_receipt_v4`；`status=completed`；leader exit 0。
2. **PASS — 清组与最终计量。** `group_clear=true`、`final_measurement_complete=true`、`final_measurement_error=false`。
3. **PASS — 没有触发器或监督错误。** `early_stop_trigger=null`、`final_limit_trigger=null`、`monitor_error=null`、`errors=[]`。
4. **PASS — 每个最终进程都有确定性记录。** 两个进程均有 waitid/proc-io/wait4 记录，且物理 I/O 交叉核对均为 `both_nonzero`；最终判定不依赖轮询。
5. **PASS — 三项资源量未超限。** `read_bytes`、`rchar` 和输出字节分别为上限的 23.5412%、41.3007%、60.9915%。
6. **PASS — 无删除或重试，风险已披露。** `partial_output_deleted=false`、`retry_performed=false`；服务器 `pid_max=4,194,304` 且读取错误为 null。receipt 已披露残余风险：采样失败后按数字 PGID 强制 `killpg`，可能与进程组清空及后续 PGID 复用竞态；记录 `pid_max` 不能消除该风险。
7. **PASS — 工程产物与 SHA 记录完整。** GNU time、stdout、非空 stderr、v5 summary、inputs/targets manifests、exclusions、监督器 receipt、`output_sha256.txt` 和 `control_sha256.txt` 均在固定白名单内完整回读并重算 SHA；没有 pending 输出。
8. **PASS — 压力读数完整。** 提取动作的 preflight 与 postflight 均含 load1、MemAvailable、I/O PSI some/full 四项读数。

附加边界核对也为 PASS：服务器端回读脚本没有写文件、没有列目录；没有打开数组、DB 或地图；没有运行 loader。

## 9. 结论与后续门禁

本次白名单回读及 `HARD_LIMIT_PLAN_V4` 第 7 节的**确定性工程门槛均通过**。但按用户指令：

- 不登记首个 D0 正式完成；
- 不授权 loader；
- 不扩展到其他父日志或角色；
- 报告及“10 不等于 9”和非空 stderr 的工程判断须由 Claude 核对；
- 在该核对和用户后续决定前，所有执行开关保持 false。

