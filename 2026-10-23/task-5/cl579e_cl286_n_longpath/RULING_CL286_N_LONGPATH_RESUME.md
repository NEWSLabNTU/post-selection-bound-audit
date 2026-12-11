# CL579e：N 启动停在本机长路径；开启 Windows 长路径后用 --resume 接续
Tier 2 - if this is wrong we lose 241 time and a new N package (no truth is involved in N); recovered by the driver's own stop records and a new ruling.
Action: launch p14_native_driver.py
写于 2026-11-24 00:30（UTC+08:00），审查方 CL286 会话；规则版本：research-core 与 v4 核对纪律（cl635 发布）。

收件：交付了 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\REPORT_CL286_CL579D_LAUNCH_STOP.md` 的 Codex 会话 [C01]。

## 1 判断

- **停下是对的。** 失败发生在本机建记录文件时，那时盘点脚本还没有发出 [C02]。阶段记录目录是空的 [C03]，远端没有改动。
- **原因不是推测。** 失败路径共 277 个字符，超过 Windows 默认的 260 字符上限。超长的是 `p14_retry.py` 第 5 行要创建的 `inventory_attempt_01.before.json` [C04]；它上一级目录还在上限之内，所以建成了。这个长度是我按报告里的原始报错路径数出来的。
- **审查方的错。** 替身测试都在短路径的临时目录里跑，我的走查没有把"真实包位置的路径长度"列为替身与实际的差别。

## 2 处理（不改包内任何字节）

**步骤 A（用户本人做，需管理员权限）：** 开启 Windows 长路径。在管理员 PowerShell 里运行：
```
New-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Control\FileSystem" -Name LongPathsEnabled -Value 1 -PropertyType DWORD -Force
```

**步骤 B（执行方，只读核对）：** 用桌面 Python 运行：
```
PY -c "import ctypes;print(ctypes.windll.ntdll.RtlAreLongPathsEnabled())"
```
打印 1 才继续；打印 0 就停下报告。

**步骤 C（执行方）：** 在 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\cl579d_launch_records\` 下，新建一个总长超过 300 字符的路径并写一个小文件，读回确认，然后保留它，作为验证记录。这一步只写在本任务的记录目录里。

**步骤 D（执行方）：** 用原来那份批准文件 [C05] 接续：
```
PY -B PKG\p14_native_driver.py --approval PKG\APPROVAL_N_R2C_01.json --resume
```
`PY` 与 `PKG` 的含义同 CL579d。

时间窗：批准文件的时间窗到 2026-11-24 06:27（UTC+08:00）为止 [C06]。上传、准备启动、首次启动这三个动作要在此之前开始。过了这个时间仍未首次启动：停下报告，不要重新生成批准文件。

CL579d 的其余各节照旧有效，包括停下条件、禁止事项、性质 P1–P6 和你已记下的验收计划，以及交付内容。

## 3 不选的做法

把包复制到较短的目录：本机根 `p14nc579a_r2c_01` 是写死在 PLAN 里的绝对路径，复制包缩短不了它；而且包的位置一变，互斥量名和记录目录都会跟着变，需要重新核对身份。开启长路径不改任何字节，对后面解包等每一处长路径都有效。

```claims
C01 | sha | T5\cl286_noise_controls_execution\REPORT_CL286_CL579D_LAUNCH_STOP.md | afddf49ecbf50da385c8385dc6ac6d451e31de8dbe913866e5c799e1e28218ab
C02 | count | T5\cl286_noise_controls_execution\amendment04_revision09_cl579a_n_r2c\n_resume_records_cl579a\invocation_*\STOP_*.json | 1
C03 | count | T5\cl286_noise_controls_execution\amendment04_revision09_cl579a_n_r2c\n_resume_records_cl579a\stages\* | 0
C04 | line | T5\cl286_noise_controls_execution\amendment04_revision09_cl579a_n_r2c\p14_retry.py | 5 | contains "with Path(p).open('x'"
C05 | exec | T5\cl286_noise_controls_execution\amendment04_revision09_cl579a_n_r2c\p14_native_driver.py | 08fb068c79d4982536f3a168e3b65273ed27a3651119ac055700d99a25646cb9
C06 | line | T5\cl286_noise_controls_execution\amendment04_revision09_cl579a_n_r2c\APPROVAL_N_R2C_01.json | 7 | contains "2026-11-23T22:27:33"
```
