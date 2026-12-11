# calib04 动作二：batch-extract 确切执行请求 v1

状态：`UNAPPROVED_DO_NOT_EXECUTE`。只有动作一验收并登记 PASS 后，本请求才有资格交用户批准；本文件本身不授权服务器连接或真实数据读取。

## 1. 固定绑定

- batch / role / parent：`calib04` / D0 / `2021.09.13.13.20.43_veh-45`。
- plan：`4e8feed1d6ee91655536781f6599deb41e9bdaee7c44e2ea34f2428e6bf8541c`。
- extraction request：`a14fd04578fe10631077eace6df17169b0f975d50009a9371049f8a02d6891ff`。
- control policy：`85576f9f06c811b607b59501468f5a73d9ededcd8772d329a5cec2b0c9efab29`。
- worker request：`e378386ffd2f6d7efec494d0549cf1080be93b1330c44084708ca12702ae8551`。
- runner / driver / gate：`8ef4cc3ac1dc127a236ea346d0335b6d29fd6e153fab027584bfc9f404d87226` / `49ea0bb4c962fb7adddb65622d07b545a3faa2fd8bcd91891900bbd6faf3d32d` / `febc3bd389309b985c5ae2b2811de5186733d2dcf0fa3c8755963a9cf94bd9a6`。
- 通用执行请求 v4 / 复审 131：`6afd0ce54bedf2817dc53f34df371c0b1ade6b84bd4224cd800024dbb075e56d` / `3474a7030d6a40af4c0f84085091cddadc09f9b23bca6b23ec8b7008c832b9d3`。

## 2. 唯一允许的真实数据读取

只读以下 12 个 DB 和已固定的 Pittsburgh map；DB 都属于冻结 D0 父日志：

1. `/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache/train_pittsburgh/2021.09.13.13.20.43_veh-45_00102_00230.db`（9,789,440 B）
2. `/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache/train_pittsburgh/2021.09.13.13.20.43_veh-45_00291_00504.db`（16,936,960 B）
3. `/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache/train_pittsburgh/2021.09.13.13.20.43_veh-45_00537_00674.db`（17,211,392 B）
4. `/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache/train_pittsburgh/2021.09.13.13.20.43_veh-45_00721_00828.db`（10,940,416 B）
5. `/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache/train_pittsburgh/2021.09.13.13.20.43_veh-45_00898_01049.db`（30,056,448 B）
6. `/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache/train_pittsburgh/2021.09.13.13.20.43_veh-45_01110_01801.db`（112,623,616 B）
7. `/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache/train_pittsburgh/2021.09.13.13.20.43_veh-45_02039_02166.db`（8,314,880 B）
8. `/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache/train_pittsburgh/2021.09.13.13.20.43_veh-45_02247_02392.db`（11,427,840 B）
9. `/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache/train_pittsburgh/2021.09.13.13.20.43_veh-45_02418_02734.db`（26,697,728 B）
10. `/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache/train_pittsburgh/2021.09.13.13.20.43_veh-45_02765_02834.db`（11,845,632 B）
11. `/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache/train_pittsburgh/2021.09.13.13.20.43_veh-45_02877_03335.db`（64,671,744 B）
12. `/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache/train_pittsburgh/2021.09.13.13.20.43_veh-45_03358_03519.db`（23,781,376 B）
13. `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/maps/us-pa-pittsburgh-hazelwood/9.17.1937/map.gpkg`（186,761,216 B）

12 个 DB 合计 `344,297,472 B`。只写 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/runs/calib04/2021.09.13.13.20.43_veh-45/`。不得访问 `data/h5`、`runtime`、B、A、其他父日志、GPU 或外部网络服务。

## 3. 硬上限

- `max_records=718`，提取请求 `max_seconds=840`。
- 单文件 `fsize=112,197,632 B`；总输出 cap `156,237,824 B`。
- rchar `2,661,105,664 B`；物理读 `2,678,542,336 B`。
- 地址空间 8 GiB；parent timeout 1,080 s；闸门等待最多 1,800 s。
- 四项压力字段固定为 load1、MemAvailable、IO PSI some avg60、IO PSI full avg60；没有单独的 swap 门槛。硬门槛为 load1 ≤ 24、MemAvailable ≥ 8 GiB、some ≤ 10.0、full ≤ 5.0；启动还要求连续两次 some ≤ 2.0、full ≤ 1.0。任一不满足即等待或停止，不放宽。

## 4. 用户批准前必须逐项确认

1. 动作一已工程 PASS 并登记；当前没有未记录的已消耗尝试。
2. 另一主线当前没有服务器动作；从 gate 打开到执行者明确通知释放，用户不给另一主线新的服务器批准行。本次占用担保来源须按批准时事实记录。
3. 距离另一主线下一次 preflight/launch 至少 60 分钟。
4. 接受本地保守计划：最晚开始 `2026-11-01 20:30:00`，驱动截止线 `20:25:00`。`21:30:00` 只是构建 plan 所需的占位边界，不代表另一主线的真实安排；批准时仍须给出当时确认。
5. 时钟记录 SHA `5f711ef40d3d561151bcfcd441e4659d005130f23fc69560ed729d05fdaa9bb9` 于今晚 `23:06:26` 过期；最坏 48 分钟执行窗到 `21:18:00`，control policy 于 `22:00:00` 到期，均早于时钟失效点。
6. VPN 已连接，本机在动作和验收期间保持唤醒。

批准只覆盖动作二的一次尝试，不覆盖重试、扩展父日志、loader、数组科学分析、时钟重测或其他服务器动作。

## 5. 确切服务器命令

本地 gate open/close 不提权；只对以下一条 runner 命令请求 `sandbox_permissions=require_escalated`，理由为“仅用于用户已批准的 calib04 batch-extract”：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v1.py' 'calib04' 'batch-extract'
```

runner 返回后，无论成功与否，先用 gate v8 close 重新上锁，再读证据。宿主网络/提权被拒、预检超限、SSH 断线、超时、身份/SHA 不符或其他失败均保留证据并停止，不绕过、不重试、不清理、不放宽。

## 6. 验收和释放

按通用请求 v4 做工程验收：逐项核对 driver/worker/supervisor/parent receipt、账本转换、SHA、资源计量、压力读数、stderr 白名单和实际完成状态。记录数加正式排除数只与提取器本次实际网格比较，不与冻结表的 `grid_points=683` 机械比较；数量不符只报告证据，不据此推断具体被排除的点。本批不读取排除文件内容，不打开 `.npy`，不作科学分析。runner exit 0 不自动等于 PASS。正常完成且残留查询满足 v4 时按用户批准时的占用安排判断能否释放；状态不明、断线或异常时继续占用并先报告用户。

