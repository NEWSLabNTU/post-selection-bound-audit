import datetime as dt
import hashlib
import json
import pathlib
import re

BASE = pathlib.Path(__file__).resolve().parent
evidence = BASE / 'evidence'
disk = next(evidence.glob('*_241_disk'))
raw = (disk / 'stdout.txt').read_text(encoding='utf-8')
record = json.loads((disk / 'record.json').read_text())
assert record['returncode'] == 0 and '=== END ===' in raw

def section(name, following):
    return raw.split('=== ' + name + ' ===\n', 1)[1].split('=== ' + following + ' ===', 1)[0].strip()

def rows(text):
    return [(int(n), p) for n, p in re.findall(r'^(\d+)\s+(/.*)$', text, re.M)]

top = rows(section('TOP DU', 'H5 LS'))
h5 = rows(section('H5 DU', 'END'))
assert len(top) == 10 and len(h5) == 20
manifest = BASE.parent / 'cl118_transfer_243_to_139/tool/expected_h5.sha256'
paths = [line.split('  ', 1)[1] for line in manifest.read_text().splitlines()]
assert [p.rsplit('/', 1)[1] for n, p in h5] == [p.split('/')[0] for p in paths[::2]]
statuses = sorted(evidence.glob('*_139_status'))
status_text = (statuses[-1] / 'stdout.txt').read_text() if statuses else ''
result_match = re.search(r'=== result.json ===\n(\{.*?\})\s*=== worker.out ===', status_text, re.S)
result = json.loads(result_match.group(1)) if result_match else None
checks = re.findall(r'^(train-.*?): (OK|FAILED.*)$', status_text, re.M)
checked = dict(checks)
if result and result.get('state') == 'PASS':
    assert len(checks) == 40 and len(checked) == 40 and set(checked) == set(paths)
    assert all(value == 'OK' for value in checked.values())
    summary = '139 主副本的 40 个文件全部通过 SHA-256 逐字节重算校验（40 OK / 0 FAILED / 0 缺失）。'
else:
    summary = f'139 校验尚未完成：已取得 {sum(v == "OK" for v in checked.values())}/40 个 OK；未完成项目不作完整性结论。'
report = f'''# CL204 只读核查报告

{summary}

## 输入与范围

- brief SHA-256：`2d4f011e7c5df52305c9b20e77e9bca442892e3bb8b166ec9a0929cbcba49fd0`，本机核对一致。
- `expected_h5.sha256` SHA-256：`5c3b7347f79ea67460312e352522546d30c3f7d58bfe99a4ad9999e7236857db`，40 行，本机与 139 核对一致。
- 引用裁定 SHA-256：`22eaf3f11f7143794c6aed67665a7afa41fb716a35ade6db5401794bc9824789`，本机核对一致。
- `T5` 对应本机 `D:\\Codex\\2026-10-23\\task-5`。
- 139 校验工作目录：`/mnt/wd/thsxw/unitraj_av2_v1/data/h5_trainorder/`；原始清单以 base64 无损传入新建 `/mnt/wd/thsxw/cl204_check/expected_h5.sha256`，内容及相对路径未改写。
- 139 仅在新建 `/mnt/wd/thsxw/cl204_check/` 写入清单、后台包装程序、日志与状态；未删除、移动、修改数据文件。241 仅执行 `df`、`ls`、一级目录 `du -sb` 及 shell 控制语句，未读取文件内容。
- 每次 SSH 前均执行本机 `nvidia-smi` 并保存；139 首次成功 SSH 也记录一次。SSH 使用 `BatchMode=yes`，禁用密码及键盘交互认证；未连接 243，未用 sudo，未操作他人进程或已有终端；未调用 VPN。
- 首次 SSH 被本机网络沙箱拒绝（`Permission denied`，未到达远端），随后经工具权限放行成功连接。
- 139 远端时钟与本机记录有约 3 分钟差异；用时以远端 monotonic 计时，SSH 间隔以本机 epoch 计时。

## 139 完整性核查

后台包装程序通过 `setsid nohup` 脱离 SSH；实际校验命令为：

```sh
setsid nohup ionice -c2 -n7 nice -n 19 sha256sum -c /mnt/wd/thsxw/cl204_check/expected_h5.sha256 > /mnt/wd/thsxw/cl204_check/sha256sum.out 2>&1 < /dev/null
```

包装程序先检查 40 个文件存在，再启动该命令；每秒只检查自身输出，若出现 FAILED/缺失则终止本次校验子进程，不重试、不修复。远端进度仅经间隔至少 20 分钟的短只读 SSH 取得。

'''
if result:
    elapsed = result['elapsed_seconds']
    report += f"- 开始（UTC）：`{result['started_utc']}`。\n- 结束（UTC）：`{result['ended_utc']}`。\n- 用时：**{elapsed:.3f} 秒**（{elapsed / 60:.3f} 分钟），含存在性预检与最多约 1 秒状态轮询延迟。\n- 退出码：`{result.get('returncode')}`；最终状态：`{result['state']}`。\n\n"
else:
    report += '状态：后台校验进行中，最终用时待完成后填入。\n\n'
report += '| 序号 | 相对路径 | 结果 |\n|---:|---|---|\n'
for i, path in enumerate(paths, 1):
    value = checked.get(path, '缺失' if result and path in result.get('missing', []) else '尚未取得结果')
    report += f'| {i} | `{path}` | {value} |\n'
report += f'''
## 241 磁盘空间账

本机采集时间：`{record['start_utc']}` 至 `{record['end_utc']}`（UTC；台北时间为 UTC+08:00）。以下均为 bytes。

### `df -B1 /mnt/evo` 原文

```text
{section('DF', 'TOP LS')}
```

### `/mnt/evo/thsxw/` 每个一级子目录 `du -sb`

| 一级子目录 | 字节数 |
|---|---:|
'''
for n, path in top:
    report += f'| `{path}` | {n} |\n'
report += f'| **合计（上述 10 个子目录）** | **{sum(n for n, p in top)}** |\n'
report += '\n### `unitraj_av2_v1/data/h5_trainorder/` 下 20 个根目录\n\n| 根目录 | 字节数 |\n|---|---:|\n'
for n, path in h5:
    report += f'| `{path.rsplit("/", 1)[1]}` | {n} |\n'
report += f'| **合计（20 个根目录）** | **{sum(n for n, p in h5)}** |\n'
report += '\n`du -sb` 为目录递归汇总的 apparent size，输出只列指定一级目录；合计不额外计入父目录自身及父目录下独立文件，也不等同于 `df` 的实际文件系统块占用。\n\n## 证据\n\n'
last_139_end = None
for folder in sorted(evidence.iterdir()):
    if not folder.is_dir():
        continue
    rec = json.loads((folder / 'record.json').read_text())
    if '_139_status' in folder.name:
        gap = dt.datetime.fromisoformat(rec['start_utc']).timestamp() - last_139_end
        assert gap >= 1200, gap
        report += f'- 本次 139 进度 SSH 距上次 139 SSH 结束：`{gap:.3f}` 秒（≥1200 秒）。\n'
    if '_139_' in folder.name:
        last_139_end = rec['end_epoch']
    report += f'- `{folder.relative_to(BASE).as_posix()}/`：SSH `{rec["start_utc"]}` 至 `{rec["end_utc"]}`，退出码 `{rec["returncode"]}`；含原始 stdout/stderr、脚本、本机 GPU 记录及调用记录。\n'
if statuses:
    report += f'\n最终 139 stdout SHA-256：`{hashlib.sha256((statuses[-1] / "stdout.txt").read_bytes()).hexdigest()}`。\n'
report += f'\n241 stdout SHA-256：`{hashlib.sha256((disk / "stdout.txt").read_bytes()).hexdigest()}`。\n'
target = BASE / 'REPORT_CL204.md'
target.write_bytes(report.encode('utf-8'))
print(summary)
print('241 H5 total bytes:', sum(n for n, p in h5))
print('241 top directory total bytes:', sum(n for n, p in top))
print('REPORT SHA-256:', hashlib.sha256(target.read_bytes()).hexdigest())
