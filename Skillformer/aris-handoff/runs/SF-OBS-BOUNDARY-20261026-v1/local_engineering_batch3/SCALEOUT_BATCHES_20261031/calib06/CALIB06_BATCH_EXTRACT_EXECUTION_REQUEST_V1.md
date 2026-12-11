# calib06 动作二：batch-extract 确切执行请求 v1

状态：`UNAPPROVED_DO_NOT_EXECUTE`。只有动作一验收并登记 PASS 后，本请求才有资格交用户批准；本文件本身不授权服务器连接或真实数据读取。

## 1. 固定绑定

- batch / role / parent：`calib06` / D0 / `2021.09.28.08.05.03_veh-53`。
- plan：`66a8cb3f23930955af42e04b0ad7b941bf73d73ca2559d238dbed693040a8a51`。
- extraction request：`4bddebe933bc8b8f3d587eedadb53134e4f4b462ae0998a1bd88cf0f982ef323`。
- control policy：`51a5dfadebffdb99ce5026e7f98a061a88ea6074661d769ab7cb9584a5856a96`。
- worker request：`5a5b072d9b3b9e144a7e63e80654274437cbfa6f1a2b2bdf733425c548a98bbb`。
- runner / driver / gate：`8ef4cc3ac1dc127a236ea346d0335b6d29fd6e153fab027584bfc9f404d87226` / `49ea0bb4c962fb7adddb65622d07b545a3faa2fd8bcd91891900bbd6faf3d32d` / `febc3bd389309b985c5ae2b2811de5186733d2dcf0fa3c8755963a9cf94bd9a6`。
- 通用执行请求 v4 / 复审 131：`6afd0ce54bedf2817dc53f34df371c0b1ade6b84bd4224cd800024dbb075e56d` / `3474a7030d6a40af4c0f84085091cddadc09f9b23bca6b23ec8b7008c832b9d3`。

## 2. 唯一允许的真实数据读取

只读以下 10 个 DB 和已固定的新加坡 map；DB 都属于冻结 D0 父日志：

1. `/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache/train_singapore/2021.09.28.08.05.03_veh-53_00016_00639.db`（72,425,472 B）
2. `/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache/train_singapore/2021.09.28.08.05.03_veh-53_00689_00777.db`（8,704,000 B）
3. `/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache/train_singapore/2021.09.28.08.05.03_veh-53_00837_00980.db`（9,875,456 B）
4. `/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache/train_singapore/2021.09.28.08.05.03_veh-53_01005_01169.db`（16,461,824 B）
5. `/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache/train_singapore/2021.09.28.08.05.03_veh-53_01193_01331.db`（19,288,064 B）
6. `/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache/train_singapore/2021.09.28.08.05.03_veh-53_01342_01573.db`（33,882,112 B）
7. `/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache/train_singapore/2021.09.28.08.05.03_veh-53_01671_01911.db`（29,224,960 B）
8. `/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache/train_singapore/2021.09.28.08.05.03_veh-53_01952_02298.db`（36,855,808 B）
9. `/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache/train_singapore/2021.09.28.08.05.03_veh-53_02361_02484.db`（13,545,472 B）
10. `/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache/train_singapore/2021.09.28.08.05.03_veh-53_02512_02636.db`（9,117,696 B）
11. `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/maps/sg-one-north/9.17.1964/map.gpkg`（317,575,168 B）

10 个 DB 合计 `249,380,864 B`。只写 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/runs/calib06/2021.09.28.08.05.03_veh-53/`。不得访问 `data/h5`、`runtime`、B、A、其他父日志、GPU 或外部网络服务。

## 3. 硬上限和 rchar 风险提示

- `max_records=550`，提取请求 `max_seconds=840`。
- 单文件 `fsize=85,983,232 B`；总输出 cap `120,586,240 B`。
- rchar `2,804,695,040 B`；物理读 `2,714,439,680 B`。
- 地址空间 8 GiB；parent timeout 1,080 s；闸门等待最多 1,800 s。
- 四项压力字段固定为 load1、MemAvailable、IO PSI some avg60、IO PSI full avg60；硬门槛为 load1 ≤ 24、MemAvailable ≥ 8 GiB、some ≤ 10.0、full ≤ 5.0；启动还要求连续两次 some ≤ 2.0、full ≤ 1.0。
- 已采纳的方向 2 决定给出本父日志约 `0.72` 的粗略 rchar 上限比例。它只来自两个 Pittsburgh 校准点的记录数斜率外推，**没有覆盖新加坡地图条件，也不是安全保证**；真实超限即失败关闭，不重试、不放宽，现行公式不改。

## 4. 用户批准前必须逐项确认

1. 动作一已工程 PASS 并登记；当前没有未记录的已消耗尝试，且占用没有在动作一后释放。
2. 另一主线当前没有服务器动作。占用担保来源必须按**本次批准时的事实**逐字记录，不沿用旧批次。
3. 占用保持到本次提取结束并按通用请求 v4 第 5 节作出释放判断；时间到了不自动释放。
4. 距离另一主线下一次 preflight/launch 至少 60 分钟。
5. 批准记录完成后必须在 4 分钟内启动下面的 runner；超过 4 分钟不得启动，须重新取得用户确认和批准。
6. 接受本地保守计划：最晚开始 `2026-11-01 20:30:00`，驱动截止线 `20:25:00`。plan 中 `21:30:00` 只是占位，不代表另一主线的真实安排。
7. 时钟记录 SHA `5f711ef40d3d561151bcfcd441e4659d005130f23fc69560ed729d05fdaa9bb9` 于今晚 `23:06:26` 过期；最坏 48 分钟执行窗到 `21:18:00`，control policy 于 `22:00:00` 到期，均早于时钟失效点。
8. VPN 已连接，本机在动作和验收期间保持唤醒。

批准只覆盖动作二的一次尝试，不覆盖重试、扩展父日志、loader、数组科学分析、时钟重测或其他服务器动作。

## 5. 确切服务器命令

本地 gate open/close 不提权；只对以下一条 runner 命令请求 `sandbox_permissions=require_escalated`，理由为“仅用于用户已批准的 calib06 batch-extract”：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v1.py' 'calib06' 'batch-extract'
```

runner 返回后，无论成功与否，先用 gate v8 close 重新上锁，再读证据。宿主网络/提权被拒、预检超限、SSH 断线、超时、身份/SHA 不符或其他失败均保留证据并停止，不绕过、不重试、不清理、不放宽。

## 6. 验收、校准证据和释放

按通用请求 v4 第 4 节做工程验收。记录数加正式排除数只与提取器本次实际网格比较，不与冻结表的 `grid_points=523` 机械比较；数量不符只报告，不据此推断具体排除点。本批不读取排除文件内容，不打开 `.npy`，不作科学分析。

若取得通过验收的工程回执，只把本父日志的实际记录数、rchar、物理读、耗时和资源比例加入方向 2 的后续判断证据，并与约 `0.72` 的粗略提示并列报告；本批不修改公式。后续较重的 V0 父日志另做本地准备，单独列预计读盘量和耗时，再向用户逐动作申请。

提取结束后，释放**只按通用请求 v4 第 5 节**的连接和退出证据判断。满足则通知用户可以释放；不满足或状态不明则占用继续并立即报告用户，不自动连接服务器。

