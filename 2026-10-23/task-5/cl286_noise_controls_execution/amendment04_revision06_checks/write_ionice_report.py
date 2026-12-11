"""Create the CL470 status report from actual observations; never polls a server."""
from pathlib import Path
from datetime import datetime, timezone, timedelta
import hashlib
import json

C = Path(__file__).resolve().parent
BASE = C.parent
ZONE = timezone(timedelta(hours=8))


def load(name):
    return json.loads((C / name).read_text(encoding='utf-8-sig'))


def when(epoch):
    return datetime.fromtimestamp(epoch, ZONE).strftime('%Y-%m-%d %H:%M:%S')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


adjust_name = 'ionice_adjust_20261121T194403.json'
size_name = 'ionice_size_inventory_20261121T195319.json'
adjust = load(adjust_name)
inventory = load(size_name)
baseline = load('IONICE_BASELINE_CONTEXT.json')
samples = [(path, json.loads(path.read_bytes())) for path in C.glob('ionice_sample_*.json')]
samples.sort(key=lambda item: item[1]['after']['epoch'])
final_path, final = samples[-1]
first, last = adjust['after'], final['after']
elapsed = last['monotonic'] - first['monotonic']
assert elapsed >= 900, 'Wait for a genuine measurement of at least 15 minutes'
assert elapsed < 1800, 'Measurement exceeds the intended bounded observation'
assert first['phase'] == last['phase'] == 'preflight c'
assert last['generation'] == 1 and last['process']['pid'] == 347998
assert len(last['targets']) == 2 and {row['pid'] for row in last['targets']} == {347998}
assert all(row['nice'] == 19 for row in last['targets'])
assert all('best-effort: prio 7' in item['stdout'] for item in final['ionice_after'].values())
assert not inventory['errors'] and inventory['input_content_bytes_read'] == 0
local_after = load('IONICE_CONTROLLER_AFTER_20261121.json')
assert local_after['identity_matches']

physical_delta = last['read_bytes'] - first['read_bytes']
logical_delta = last['rchar'] - first['rchar']
physical_rate = physical_delta / elapsed
logical_rate = logical_delta / elapsed
assert physical_rate > 0 and logical_rate > 0
nominal_old_rate = (353.47 - 267.59) * 1e9 / (13.5 * 3600)
real_old_rate = baseline['physical_MBps_before'] * 1e6
history = [first] + [value['after'] for _, value in samples]
intervals = []
for a, b in zip(history, history[1:]):
    dt = b['monotonic'] - a['monotonic']
    intervals.append(dict(start=when(a['epoch']), end=when(b['epoch']), seconds=dt,
                          physical_MBps=(b['read_bytes']-a['read_bytes']) / dt / 1e6,
                          logical_MBps=(b['rchar']-a['rchar']) / dt / 1e6))

# The old lightweight counters were rounded to 0.01 GB. They bracket c's start.
start_low = (baseline['last_before_c']['rchar_GB'] - 0.005) * 1e9
start_high = (baseline['first_c']['rchar_GB'] + 0.005) * 1e9
logical_total = inventory['approx_logical_read_bytes_two_pass_payloads']
remaining_low = logical_total - last['rchar'] + start_low
remaining_high = logical_total - last['rchar'] + start_high
assert remaining_low > 0
remaining_mid = (remaining_low + remaining_high) / 2
physical_per_logical = physical_delta / logical_delta
physical_remaining_model = remaining_mid * physical_per_logical
eta_seconds = physical_remaining_model / physical_rate
eta_epoch = last['epoch'] + eta_seconds
rates = [item['logical_MBps'] * 1e6 for item in intervals]
eta_min = remaining_low / max(rates)
eta_max = remaining_high / min(rates)
raw_remaining = inventory['unique_input_bytes'] - last['read_bytes']

categories = {}
for group in inventory['groups']:
    key = group['method'] if group['kind'] == 'noise' else group['kind']
    item = categories.setdefault(key, dict(files=0, bytes=0))
    item['files'] += group['payload_file_count']
    item['bytes'] += group['payload_bytes']
names = dict(cache='共享缓存 NPZ 与 JSON', formal='三颗种子的正式账本 NPZ', N1='N1：3 种子 × 4 幅度', N1b='N1b：3 种子 × 4 幅度', n2='N2：3 种子 × 2 幅度账本')
size_rows = '\n'.join(f"| {names[key]} | {value['files']:,} | {value['bytes']:,} |" for key, value in categories.items())
speed_rows = '\n'.join(f"| {row['start'][11:]}–{row['end'][11:]} | {row['seconds']:.2f} | {row['physical_MBps']:.3f} | {row['logical_MBps']:.3f} |" for row in intervals)
thread_rows = '\n'.join(f"| {tid} | {adjust['ionice_before'][str(tid)]['stdout'].strip()} | {final['ionice_after'][str(tid)]['stdout'].strip()} | 19 → 19 |" for tid in (347998,348073))
over24 = '是' if eta_seconds > 86400 else '否'
now = datetime.now(ZONE)
report = BASE / ('STATUS_CL286_REV06_IONICE_' + now.strftime('%Y%m%d_%H%M%S') + '.md')
assert not report.exists()

body = f'''# CL286 revision06 / CL470：I/O 类调整与 step c 估算

已将原预演进程及全部现存线程从 idle 调到普通类最低档 BE7，nice 保持 19。测量 {elapsed / 60:.2f} 分钟后，实际存储读取增速为 **{physical_rate / 1e6:.3f} MB/s**，约为调整前最近 95 分钟同口径均速的 **{physical_rate / real_old_rate:.2f} 倍**。按下述修正模型，step c 尚需约 **{eta_seconds / 3600:.2f} 小时**，参考完成时间为 **{when(eta_epoch)}（Asia/Taipei）**。这不是整个 CL286 任务的完成时间，也不是保证。

**step c 模型预计剩余是否超过 24 小时：{over24}。**

补充派发：`cl470_cl286_ionice/PROMPT_CL286_REV06_IONICE.md`，SHA-256 `54dc553e7477f8182c98ace0b2acbe3984c825f320b2b58bad8bca64f21879aa`，已逐字节核对。本派发替代原建议的 20:10 查询；报告后恢复用户通知才查询的方式，没有持续观察器或自动化。

## 身份、GPU 与实际改动

严格先执行 nvidia-smi（成功，输出保存在调整证据中），再核对原进程身份，最后执行 ionice。GPU 0/1 当时利用率分别为 100%/99%；本操作没有启动 GPU 工作或改变其他任务。

run ID：`20261120T181959-1795169999241916000`；PID 347998；start_ticks `553451564`；session 347998；boot ID `f109deb2-a488-4e80-afaa-480cf6c65d59`；UID 1000090；generation 1。调整前和测量结束均匹配。原控制端 run1_attach05 / PID 21372 的命令及创建时间在前后均匹配。未停止、重启或 attach 原任务，未更换 run ID。

逐个枚举 `/proc/PID/task/TID/children` 并递归检查后，没有子进程，只有以下两个线程；设置前再次核对线程 start_ticks、UID、session、boot ID 和 nice。实际设置命令均为 `ionice -c2 -n7 -p TID`。

| TID | 调整前 | 结束复核 | nice |
| --- | --- | --- | --- |
{thread_rows}

BE 的数值越小优先级越高，因此第 7 档低于派发所述 CL308 的第 4 档；没有调整 CL308。实际吞吐也受共享负载与 I/O 调度器影响，前后比较不能独立证明因果。[ionice 文档](https://man7.org/linux/man-pages/man1/ionice.1.html)

## 15 分钟实测与基线

均为十进制单位：1 MB = 1,000,000 字节。窗口：{when(first['epoch'])} 至 {when(last['epoch'])}，共 {elapsed:.3f} 秒。起止都在 c，a/b 已有通过记录，无 terminal。结束时原进程状态为 {last['process']['state']}。

- `read_bytes`：{first['read_bytes']:,} → {last['read_bytes']:,}，增加 {physical_delta:,} 字节，均速 **{physical_rate / 1e6:.3f} MB/s**。
- `rchar`：{first['rchar']:,} → {last['rchar']:,}，增加 {logical_delta:,} 字节，均速 **{logical_rate / 1e6:.3f} MB/s**。
- 仅对进程聚合计数一次，没有把共享进程的两个线程重复相加。

| 实测区间 | 秒 | read_bytes MB/s | rchar MB/s |
| --- | ---: | ---: | ---: |
{speed_rows}

派发给出的 267.59 → 353.47 GB / 13.5 小时，算得约 {nominal_old_rate / 1e6:.3f} MB/s，但这两个旧数实际是 `rchar`，不能标作 read_bytes。新 rchar 均速是该名义基准的 {logical_rate / nominal_old_rate:.2f} 倍。历史 04:40 SSH 查询没有成功；267.59 GB 是 02:25:55 的最后成功观察，不能当作 04:40 新测值。因此这条 13.5 小时对比仅按派发算式复现。

另外提供确有原始 read_bytes 的同口径比较：18:09:25 至调整前 {when(adjust['before']['epoch'])}，{baseline['manual_1809']['io_counters']['read_bytes']:,} → {adjust['before']['read_bytes']:,} 字节，平均 {real_old_rate / 1e6:.3f} MB/s；新均速为其 {physical_rate / real_old_rate:.2f} 倍。该窗口不同于 13.5 小时，未混称。

## 仅以文件系统元数据统计总量

按冻结配置、绑定路径及源码中的 3 个 seed、N1/N1b 各 4 个幅度、N2 两个幅度枚举 34 组目录，逐个 stat 文件；计数与 2,915 个窗口、2,455 个可替换窗口相符，无多余扩展名、重复文件或非普通文件。没有打开预测、缓存、标签或 H5 内容；新增探针的数据载荷读取量为 0。

| 类别 | 文件数 | 文件大小合计（字节） |
| --- | ---: | ---: |
{size_rows}

正式账本及所有噪声分片合计 **{inventory['shard_bytes']:,} 字节**。加上共享缓存、实际读取的索引/HEADER 及三份 roster 文件大小，step c 输入唯一文件总量为 **{inventory['unique_input_bytes']:,} 字节（{inventory['unique_input_bytes'] / 1e9:.3f} GB）**。其中索引/HEADER {inventory['ancillary_bytes']:,} 字节，roster {inventory['roster_unique_bytes']:,} 字节；分组计数、大小及元数据摘要见库存 JSON。没有为算大小重新运行任何计算步骤。

## 预计完成时间的算法与局限

先忠实计算派发指定算式：`唯一输入总字节数 − 当前累计 read_bytes` = `{inventory['unique_input_bytes']} − {last['read_bytes']}` = **{raw_remaining:,} 字节**。这个负数不能裁成 0 后宣称完成：累计计数包含 a/b 的 SHA 扫描，c 自己也先 SHA 校验再解码，页缓存命中又不增加 read_bytes。[内核 /proc I/O 计数说明](https://www.kernel.org/doc/html/v6.5/filesystems/proc.html#proc-pid-io-display-the-io-accounting-fields)

修正估算保持源码与计算不变：

1. 根据已核对 SHA 的 `load_shard`、`read_noise_shard`、`load_window` 源码，将分片与缓存按“SHA 全读一次 + 解码约一次”计入；索引/HEADER 计一次，首颗 seed 的 roster 按 c 中两次读取计入。得到 c 逻辑读取量约 **{logical_total:,} 字节**。NPZ ZIP 头的重复读取、重读和小文件开销不可能由 stat 精确计算，因此是近似值。
2. 用原日志中 c 前一条 b 观察（rchar 137.66 GB）和第一条 c 观察（139.83 GB），并包含原记录 0.01 GB 的舍入误差，估计 c 起点；扣除已进行的 c 逻辑读取后，剩余约 **{remaining_low / 1e9:.3f}–{remaining_high / 1e9:.3f} GB**。这只是起点近似形成的范围。
3. 本次窗口的物理/逻辑增量比为 `{physical_delta} / {logical_delta}` = **{physical_per_logical:.6f}**。假设之后缓存命中与访问方式近似相同，把剩余逻辑字节乘该比率，得到预计还需物理读取约 **{physical_remaining_model / 1e9:.3f} GB**。
4. `预计剩余秒数 = 预计剩余物理字节 / 本次 read_bytes 每秒增量`，得到 **{eta_seconds:.0f} 秒（{eta_seconds / 60:.1f} 分钟）**，即 **{when(eta_epoch)}**。等价地，可用剩余逻辑量除以本次 rchar 均速。

用两个实测分段的快慢速度及起点范围做敏感性计算，约为 {eta_min / 3600:.2f}–{eta_max / 3600:.2f} 小时（{when(last['epoch'] + eta_min)}–{when(last['epoch'] + eta_max)}）。这不是置信区间；共享磁盘负载、缓存、不同分片解码成本及校验 CPU 开销变化均可能使真实时间落在范围之外。当前实测仍为 c，没有据模型提前标记通过。

## 元数据查询异常与范围记录

首次文件大小辅助查询达到 180 秒 SSH 截止时间。随后只读核对证明它仍是本次自有元数据辅助进程 PID 3456929 / start_ticks 562613412，仍卡在 cache_v2/w 的 metadata stat；这不是原预演的退出，也没有据此认定 VPN 故障。因其已成为长时间 idle 任务，核对完整命令、UID、start_ticks 和单线程后，仅把这个辅助进程也调为 BE7，保留 nice 19，让它自然结束，未发终止信号。

结果未通过已关闭的 SSH 返回，因此新辅助版本先等待旧查询自然结束，再仅重做文件 metadata stat；它自身使用 BE7/nice19，逐组在原预演根的独立 `engineering_priority` 目录落盘。此次完整统计耗时 {inventory['finished_epoch']-inventory['started_epoch']:.3f} 秒。两次查询都没有重跑 a/c 或读取数据载荷。统计操作与测速窗口有重叠，应计入上述估算的不确定性。探针/报告代码是新辅助文件；原生产、预演、控制端代码与配置均未编辑。

原任务仍未完成：当前是额外恢复预演，最终候选的三组必需验证仍为 0/3。当前补充任务的优先级调整、约 15 分钟观测、大小统计和估算已经完成。接下来保留原控制端与计算，恢复用户通知才做一次状态查询；不持续盯进度。

## 主要证据

以下文件均在 `amendment04_revision06_checks/`，原始 SSH stdout/元信息另存其 `remote_checks/`：

- 调整、先行 nvidia-smi 和逐线程前后记录：`{adjust_name}`，SHA-256 `{sha(C / adjust_name)}`。
- 测量终点：`{final_path.name}`，SHA-256 `{sha(final_path)}`。
- 34 组 stat 库存：`{size_name}`，SHA-256 `{sha(C / size_name)}`；服务器副本 `{inventory['durable_output_directory']}/FINAL.json`。
- 旧窗口、c 起点的真实证据索引：`IONICE_BASELINE_CONTEXT.json`。
- 控制端前后身份：`IONICE_CONTROLLER_BEFORE_20261121.json`、`IONICE_CONTROLLER_AFTER_20261121.json`。
- 算式与原始数值：`IONICE_ESTIMATE_20261121.json`；本次新增辅助代码摘要：`IONICE_HELPERS_SHA256_20261121.json`。
'''
estimate = dict(observation_seconds=elapsed, physical_rate_Bps=physical_rate, logical_rate_Bps=logical_rate,
                intervals=intervals, baseline_physical_Bps=real_old_rate, nominal_13_5h_rchar_Bps=nominal_old_rate,
                unique_input_bytes=inventory['unique_input_bytes'], raw_remaining_bytes=raw_remaining,
                logical_total_model=logical_total, logical_remaining_range=[remaining_low,remaining_high],
                physical_to_logical_ratio=physical_per_logical, physical_remaining_model=physical_remaining_model,
                eta_seconds=eta_seconds, eta_epoch=eta_epoch, eta_local=when(eta_epoch),
                sensitivity_hours=[eta_min/3600,eta_max/3600], exceeds_24h=eta_seconds>86400,
                is_step_c_only=True, required_runs_completed=0)
(C / 'IONICE_ESTIMATE_20261121.json').write_text(json.dumps(estimate,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
helpers = {path.name:sha(path) for path in C.glob('*ionice*.py')}
(C / 'IONICE_HELPERS_SHA256_20261121.json').write_text(json.dumps(helpers,indent=2)+'\n',encoding='utf-8')
report.write_text(body,encoding='utf-8')
report_sha = sha(report)
for name in ('WORKING_STATE.json','NEXT_ACTIONS.json'):
    path=C/name
    value=load(name)
    value.update(updated_local=now.isoformat(),status='CL470 completed; original run still in c; manual status checks only; overall revision06 incomplete',
                 first_action='On the next user request, make one bounded read-only status check of the same run/controller; keep BE7/nice19. Do not restart a or resume continuous monitoring.',
                 monitoring_mode='manual_user_triggered',monitor_running=False,local_background_monitor_active=False,
                 automatic_check_scheduled=False,last_observation=str(final_path),last_observed_at=when(last['epoch']),
                 last_phase=last['phase'],last_read_GB=round(last['rchar']/1e9,2),last_read_bytes=last['read_bytes'],
                 current_io_priority='best-effort: prio 7',current_nice=19,controller_running=True,
                 local_controller_identity_verified_at=local_after['checked_at'],
                 status_checkpoint=str(report),status_checkpoint_sha256=report_sha,status_checkpoint_is_historical=False,
                 ionice_supplement_complete=True,step_c_estimate=estimate,
                 suggested_next_check_local=(now+timedelta(hours=2)).isoformat(),
                 latest_user_request='CL470 fulfilled; return to user-triggered manual checks. Original run/control preserved.')
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
with (C/'CHANGELOG_REV06.md').open('a',encoding='utf-8') as stream:
    stream.write(f'\n\nCL470 supplement SHA 54dc553e7477f8182c98ace0b2acbe3984c825f320b2b58bad8bca64f21879aa supersedes idle I/O for the live long-running rehearsal. At {when(first["epoch"])} +08:00, after nvidia-smi and exact original identity checks, TIDs 347998 and 348073 changed from idle to BE7 with nice 19 unchanged; there were no descendants. No original worker/controller stop/restart/attach or candidate source/config change occurred. {elapsed:.3f} seconds of real observations measured {physical_rate/1e6:.3f} MB/s read_bytes. A 34-group stat-only census totaled {inventory["unique_input_bytes"]} input bytes. Lifetime read_bytes subtraction is negative and cannot denote completion; the report documents a two-pass/c-start/cache-ratio approximation, historical rchar/timestamp corrections, and all metadata-query timeout recovery. The first own metadata helper was changed to BE7 and exited naturally; a second waited for it before repeating only stat with durable evidence, not any workload computation. User-triggered manual status checks resume after this bounded supplement. Report {report.name}, SHA {report_sha}. Overall required final-candidate runs remain 0/3.\n')
print(json.dumps(dict(report=str(report),sha256=report_sha,elapsed_seconds=elapsed,read_MBps=physical_rate/1e6,
                     step_c_eta_local=when(eta_epoch),remaining_hours=eta_seconds/3600),ensure_ascii=False))
