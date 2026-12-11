# -*- coding: utf-8 -*-
import hashlib,json,pathlib
P=pathlib.Path(__file__).resolve().parent
def read(n):return json.loads((P/n).read_text(encoding='utf-8'))
r=read('deletion_result.json');receipt=read('delete_execution/receipt.json')
events=[json.loads(l) for l in (P/'deletion_log.jsonl').read_text(encoding='utf-8').splitlines()]
assert r['status']=='PASS' and receipt['returncode']==0
assert len(events)==60 and r['deleted_files']==40 and r['deleted_directories']==20
assert r['after']['base_exists'] and r['after']['base_members']==[]
base=pathlib.PurePosixPath('/mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder')
manifest=P.parent/'cl118_transfer_243_to_139/tool/expected_h5.sha256'
assert hashlib.sha256(manifest.read_bytes()).hexdigest()=='5c3b7347f79ea67460312e352522546d30c3f7d58bfe99a4ad9999e7236857db'
relative=[l.split('  ',1)[1] for l in manifest.read_text(encoding='utf-8').splitlines()]
expected_files=[str(base/x) for x in relative]
expected_dirs=list(dict.fromkeys(str(pathlib.PurePosixPath(x).parent) for x in expected_files))
assert [e['path'] for e in events[:40]]==expected_files
assert [e['path'] for e in events[40:]]==expected_dirs
for i,e in enumerate(events):
    assert e['kind']==('file' if i<40 else 'directory')
    assert e['command']['args']==(['rm','--',e['path']] if i<40 else ['rmdir','--',e['path']])
    assert e['command']['returncode']==0 and not e['command']['stdout'] and not e['command']['stderr']
assert sum(e['before_bytes'] for e in events[:40])==481355378818
assert all(x['bytes']==4096 for x in r['before']['directories'])
assert r['before']['fuser']['returncode']==1 and not r['before']['fuser']['stdout'] and not r['before']['fuser']['stderr']
before_df=r['before']['df']['stdout'];after_df=r['after']['df']['stdout']
before=int(before_df.splitlines()[1].split()[3]);after=int(after_df.splitlines()[1].split()[3])
assert before==131177500672 and after==612533153792
summary=dict(status='PASS',deleted_files=40,deleted_directories=20,deleted_file_bytes=481355378818,available_before_bytes=before,available_after_bytes=after,available_increase_bytes=after-before,base_directory_retained=True,base_directory_empty=True,delete_log_rows=60,all_paths_match_manifest=True,all_commands_exact=True,all_exit_codes_zero=True)
(P/'delivery_verification.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
bindings=read('local_bindings.json')['bindings']
bindrows='\n'.join('| '+x['path'].split('/')[-1]+' | `'+x['actual']+'` | 一致 |' for x in bindings)
logrows='\n'.join('| %d | %s | %s | `%s` | %s | 0 |'%(i,e['time'],e['kind'],str(pathlib.PurePosixPath(e['path']).relative_to(base)),format(e['before_bytes'],',')) for i,e in enumerate(events,1))
report=f'''# CL207 删除完成报告（含补充 01）

**已成功删除 241 清单限定的 40 个 nuPlan AutoBot 训练副本文件，以及删除文件后为空的 20 个根目录。** 共 60 条逐项记录，命令退出码全部为 0。基目录 `/mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/` 保留且为空。没有连接 139、243，没有动其他数据或进程。

执行窗口：{receipt['started_at']} 至 {receipt['ended_at']}（+08:00）。

| 项目 | 结果 |
|---|---:|
| 删除文件 | 40 |
| 文件逻辑字节合计 | 481,355,378,818 B |
| 删除空目录 | 20 |
| 删除前可用空间 | {before:,} B（{before/1e9:.9f} GB） |
| 删除后可用空间 | {after:,} B（{after/1e9:.9f} GB） |
| 可用空间增加 | {after-before:,} B（{(after-before)/1e9:.9f} GB） |

GB 为十进制。最终实测为约 **612.53 GB**，不把原先“约 640 GB”的估计当成已达到的事实；可用空间以本次删除前后现场 `df` 为准。文件系统块回收与逻辑文件大小口径不同，空间增量不要求与文件 `st_size` 合计逐字节相等。

## 1. 授权与绑定

| 文件 | SHA-256 | 结果 |
|---|---|---|
{bindrows}
| PROMPT_CL207_SUPPLEMENT_01.md | `938d89be6188520607aa3decd84cf7a877eaabd6da27134443b4b5d3503cef7c` | 一致 |
| 补充引用的原 STOP 报告 | `f776eafbbc32a8d054d567270b02c88125e8b76e6e386d1b1b3ac2762bb191db` | 一致；保存在 REPORT_CL207_STOP_before_supp01.md |

CL204“139 完整性核查”表 40 个文件均 OK（0 FAILED），作为已有主副本完整性证据；本次没有重新连接 139。补充 01 将文件总量明确改为 481,355,378,818 B，并要求 20 个目录项各为 4,096 B，取代旧 brief 第 4 项把目录汇总当作文件总量的口径。

此前停止时未删除任何东西，原报告与原校验清单分别留存为 `REPORT_CL207_STOP_before_supp01.md`、`SHA256SUMS_CL207_before_supp01.txt`。当前报告及最终清单反映本次完成状态；原清单仅是历史快照，不用于验证已更新的报告与日志。

## 2. 删除前核对 1–6

| 核对项 | 结果 |
|---|---|
| 1. 绑定及主副本 | 原 4 个绑定一致，补充 01 及其引用 STOP 报告 SHA 一致；CL204 40/40 OK |
| 2. GPU 记录 | 补充后的每次远端请求第一条命令均为 `nvidia-smi`，原文归档 |
| 3. 目录成员 | 沿用已通过结果：基目录恰含 20 个清单根目录，每根仅两个指定普通文件，无额外子目录或符号链接。正式删除请求在首次删除前再次做了路径与目录成员防变更断言，全部通过 |
| 4. 更正后的大小 | 40 文件实测合计 **481,355,378,818 B**；逐目录执行 `stat -c %s -- <绝对路径>`，**20/20 均为 4096**。正式删除请求再次核对通过，并确认各文件 device / inode / size / mtime_ns 与补充预检快照一致 |
| 5. 进程占用 | 对全部 40 个明确绝对路径执行 `/usr/bin/fuser -v <40 路径>`；返回 1，stdout/stderr 均为空，未发现使用进程。正式删除请求在首次删除前再次检查，结果相同 |
| 6. 删除前空间 | `df -B1 /mnt/evo` 成功，可用 **{before:,} B** |

补充后的第一次只读占用检查使用 `fuser -v -- ...`；现场 fuser 将该形式判为语法错误，输出 usage，此次未执行删除，也未将返回 1 误判为无占用。改用现场支持的 `fuser -v` 后接绝对路径形式重做只读检查，stdout/stderr 为空，检查通过。该工具参数修正没有放宽任何数据或进程核对条件。

删除前 20 个目录大小分别为：

```text
train-s02-batch-0001-autobot-full     4096
train-s02-batch-0002-autobot-full     4096
train-s02-batch-0003-autobot-full-r2  4096
train-s02-batch-0004-autobot-full     4096
train-s02-batch-0005-autobot-full     4096
train-s02-batch-0006-autobot-full-r2  4096
train-s02-batch-0007-autobot-full     4096
train-s02-batch-0008-autobot-full     4096
train-s02-batch-0009-autobot-full     4096
train-s02-batch-0010-autobot-full     4096
train-s02-batch-0011-autobot-full     4096
train-s02-batch-0012-autobot-full     4096
train-s02-batch-0013-autobot-full     4096
train-s02-batch-0014-autobot-full     4096
train-s02-batch-0015-autobot-full     4096
train-s02-batch-0016-autobot-full     4096
train-s02-batch-0017-autobot-full     4096
train-s02-batch-0018-autobot-full     4096
train-s02-batch-0019-autobot-full     4096
train-s02-batch-0020-autobot-full     4096
```

原停止预检剩余 50,913,779,712 B，比 CL204 的 166,334,480,384 B 少 115,420,700,672 B；这不是本任务写入造成。本次删除前快照已回升至 {before:,} B。按补充要求，仅记录快照，没有调查其他人的写入或清理活动。

## 3. 实际删除过程及 60 条记录

所有目标从 SHA 绑定的 `expected_h5.sha256` 逐行确定，40 个文件顺序与清单完全一致。正式脚本先打印全部 40 个文件和 20 个目录的明确绝对路径，通过全部 gate 后才删除。每个文件独立调用 `rm -- <绝对路径>`；没有通配符、`-r` 或 `-f`。文件全部删完后，逐个断言目录为空，再独立调用 `rmdir -- <绝对路径>`；未使用其他删除方式。

以下路径相对基目录 `/mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/`。时间为每次删除前记录的 +08:00 时间；完整绝对路径、命令参数、完成时间和 stdout/stderr 见 `deletion_log.jsonl`。

| 序号 | 时间 | 类型 | 相对路径 | 删除前 B | 返回码 |
|---:|---|---|---|---:|---:|
{logrows}

日志核对：40 文件路径逐项等于清单；20 目录路径逐项等于清单父目录去重顺序；60 个命令均恰为规定的 `rm --` 或 `rmdir --` 单一路径调用，全部返回 0，stdout/stderr 均为空。

## 4. 删除前后 df 与基目录

删除前（{r['before']['time']}）：

```text
{before_df.rstrip()}
```

删除后（{r['after']['time']}）：

```text
{after_df.rstrip()}
```

删除后的 `ls -la`：

```text
{r['after']['ls']['stdout'].rstrip()}
```

路径存在且目录成员为空，40 个文件和 20 个子目录均已不存在；基目录和上级保留。

## 5. 执行边界与交付

仅连接 `thsxw@10.4.42.241`，使用密钥、`BatchMode=yes`、`StrictHostKeyChecking=yes`。新建的专用一次性 SSH 执行器只接受 SHA 固定的删除脚本和固定主机；执行日志目录用 exclusive-create，重复启动会拒绝，未放宽旧的通用 SSH 包装器。远端脚本通过 stdin 执行，日志保存在本机 CL207 目录；远端没有额外写脚本或日志文件。

未用 sudo、未终止任何进程、未连接 139/243。远端修改只涉及获准的 40 个文件和 20 个空目录，没有动基目录及上级、dev H5、WOMD、checkpoint 或环境。没有开始其他数据处理或训练。

交付：本报告、`deletion_log.jsonl`（60 行）、`deletion_result.json`、`delivery_verification.json`、补充预检证据、删除脚本、`delete_execution/` 原始日志与回执，以及 `SHA256SUMS_CL207.txt`。

执行脚本 SHA：`{receipt['script_sha256']}`；远端 stdout SHA：`{receipt['stdout_sha256']}`；stderr 为空，SHA：`{receipt['stderr_sha256']}`。
'''
(P/'REPORT_CL207.md').write_text(report,encoding='utf-8')
print(json.dumps(summary,indent=2))
print('REPORT_SHA256',hashlib.sha256((P/'REPORT_CL207.md').read_bytes()).hexdigest())
