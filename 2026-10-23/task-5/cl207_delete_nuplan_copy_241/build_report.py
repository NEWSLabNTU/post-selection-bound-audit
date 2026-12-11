# -*- coding: utf-8 -*-
import hashlib,json,pathlib
P=pathlib.Path(__file__).resolve().parent
r=json.loads((P/'preflight_result.json').read_text(encoding='utf-8'))
b=json.loads((P/'local_bindings.json').read_text(encoding='utf-8'))
assert r['status']=='STOP' and r['deleted_files']==r['deleted_directories']==0
assert len(r['files'])==40 and len(r['directories'])==20
assert r['base_names_match'] and all(x['only_two_regular_files'] for x in r['directories'])
assert r['total_file_bytes']+r['total_directory_stat_bytes']==r['expected_total_file_bytes']
assert r['df_snapshot']['returncode']==0
df=r['df_snapshot']['stdout']; free=int(df.splitlines()[1].split()[3])
bindrows='\n'.join('| '+x['path'].split('/')[-1]+' | `'+x['actual']+'` | 一致 |' for x in b['bindings'])
filerows='\n'.join('| %d | `%s` | %s | 未删除 |'%(i,x['relative_path'],format(x['bytes'],',')) for i,x in enumerate(r['files'],1))
dirrows='\n'.join('| %d | `%s` | %s | 未删除 |'%(i,pathlib.PurePosixPath(x['path']).name,format(x['directory_stat_bytes'],',')) for i,x in enumerate(r['directories'],1))
report=f'''# CL207 删除前核对报告：STOP，零删除

2026-11-15 12:25:19 +08:00，241 只读预检触发 brief 第 4 项停止条件：**40 个文件的字节数之和不等于指定值**。未发出任何 `rm` 或 `rmdir`；删除文件 0 个，删除目录 0 个。没有重新解释或放宽用户“任一不符就什么都不删”的条件。

| 量 | 字节数 |
|---|---:|
| brief 规定的 40 文件总量 | {r['expected_total_file_bytes']:,} |
| 实测 40 个普通文件 `st_size` 总和 | {r['total_file_bytes']:,} |
| 差额 | {r['expected_total_file_bytes']-r['total_file_bytes']:,} |
| 实测 20 个目录自身 `st_size` 总和 | {r['total_directory_stat_bytes']:,} |
| 文件 + 目录自身合计 | {r['total_file_bytes']+r['total_directory_stat_bytes']:,} |

CL204 明确说明其 481,355,460,738 B 是 20 个根目录 `du -sb` 的 apparent size 汇总。现场每个目录自身为 4,096 B，20 × 4,096 = 81,920 B；加回后与 CL204 的数完全一致。这支持**统计口径差异**的解释，不表示缺了 81,920 B 的文件数据。仍按 CL207 对“文件字节之和”的原文严格停下，未自行采用扣除目录大小后的数作为获准绑定。

## 删除前核对 1–6

| 项 | 结果 |
|---|---|
| 1. brief、裁定、清单、CL204 报告 SHA；主副本核查 | 4 个 SHA 全部一致；CL204“139 完整性核查”表共 40 行 OK，0 FAILED。此次不连接 139 或 243 |
| 2. `nvidia-smi` | 已执行，是本次远端请求的第一条命令；原文保存在 SSH stdout |
| 3. `ls -la` 基目录及每个根目录 | 通过：基目录成员恰为清单中的 20 个根；每根只有 `0.h5` 与 `file_list.pkl` 两个普通文件，无额外文件、子目录或符号链接；目标均为规范绝对路径 |
| 4. 40 文件字节数 | **不符，STOP**：481,355,378,818 B ≠ 481,355,460,738 B |
| 5. `fuser` / `lsof` 占用检查 | **未执行**：在第 4 项触发停止条件。未据此声称没有进程使用文件；后续若重新获准执行，必须重新完成全部删前检查 |
| 6. `df -B1 /mnt/evo` | 只读采集停止现场空间：{free:,} B 可用 |

| 绑定文件 | 实测 SHA-256 | 核对 |
|---|---|---|
{bindrows}

## 空间快照

预检时（尚未删除任何东西）：

```text
{df.rstrip()}
```

剩余 **{free:,} B（{free/1e9:.9f} GB）**。没有执行删除，因此没有“删除后”测量值，未达到约 640 GB 的预期；本次没有释放任何空间。共享文件系统剩余量随其他工作变化，本报告只陈述本次实测快照。

## 删除日志与目标明细

实际删除日志 `deletion_log.jsonl` 为 **0 行**。以下 40 + 20 行是只读预检清单，均标记“未删除”，不是伪造的删除成功日志。完整绝对路径、文件 device / inode / mtime_ns 见 `preflight_result.json`。所有相对路径均基于 `/mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/`。

| 序号 | 文件相对路径 | 删除前实测 B | 状态 |
|---:|---|---:|---|
{filerows}

| 序号 | 根目录 | 目录自身 B | 状态 |
|---:|---|---:|---|
{dirrows}

## 执行边界与恢复所需条件

本次只连接 241，一次 SSH，使用密钥、BatchMode、StrictHostKeyChecking。远端只执行 `nvidia-smi`、目录列举、文件元数据读取和 `df`；没有写入远端文件、删除、移动、修改文件，没有 sudo、终止进程或连接 139/243。基目录、其上级、dev H5、WOMD、checkpoint 与环境均未改动。

继续前需要更正或裁定 brief 第 4 项的绑定口径：若要约束 **40 个文件之和**，现场对应 **481,355,378,818 B**；若仍绑定 **481,355,460,738 B**，则应明确是 **40 文件 + 20 目录自身大小**。这项确认源于用户及 brief 的强制停止条件，并非删除授权缺失。裁定后仍须重新检查目录成员、文件总量及全部 40 个文件的打开进程状态，通过后才可逐个 `rm --`，再逐个 `rmdir`。

证据：`local_bindings.json`、`preflight_readonly.py`、`preflight_readonly_241.sh`、`preflight_result.json`、`phase_b/ssh_log/0001_10.4.42.241/`。本报告与交付文件见 `SHA256SUMS_CL207.txt`。
'''
(P/'REPORT_CL207.md').write_text(report,encoding='utf-8')
with (P/'deletion_log.jsonl').open('xb'): pass
print('REPORT_SHA256',hashlib.sha256((P/'REPORT_CL207.md').read_bytes()).hexdigest())
print('AVAILABLE_BYTES',free)
