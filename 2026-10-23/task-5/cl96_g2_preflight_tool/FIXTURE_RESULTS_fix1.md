# CL v0.96 fix1 夹具结果

全部数据都是合成的，没有连接服务器。原始结果在 `test_results\*_fix1.json`。

| 套件 | 平台 | 结果 |
|---|---|---|
| 远端脚本 + 判定 | WSL，Python 3.10.12，SQLite 3.37.2，私有 tmpfs + 私有 PID 命名空间 | 273 / 273 |
| runner | Windows，Python 3.9.13，ssh / 扫描 / which 注入 | 131 / 131 |
| 变异（远端 + 判定） | 同远端 | 95 / 95 抓到；2 个未改动对照副本都通过 |
| 变异（runner） | 同 runner | 29 / 29 抓到；1 个未改动对照副本通过 |

原有夹具全部保留并重跑（`FIXTURE_RESULTS.md` 的覆盖表继续有效），下面只列新增。

| fix1 要点 | 夹具 |
|---|---|
| 计划漏项 | identities、5 个输入、0008 记录：其他字节 / 缺失判 False，链接记未知；`provenance.jsonl` 大小不符判 False 且文件未被打开 |
| 第 6 批 | 同大小其他字节、其他大小判 False；缺失、链接记未知；读取途中增长不出 SHA；每个文件恰好打开一次；通用 guard 拒绝；长读函数拒绝未列文件和错误上限；配置 SHA 与 CL88.1 证据不符时 runner 拒绝 |
| 背景登记 | 两端都有；没有判据引用；只有白名单命令；词表拒绝 journalctl、dmesg |
| WAL | 见 `WAL_LOCAL_VALIDATION_fix1.md`：只在 WAL 的预占、SHM 缺失、WAL 缺失、已 checkpoint、空 WAL、非空日志、权限为 0、目录不可搜索、主文件 / WAL / SHM 读取中变化；每例核对源文件字节、大小、mtime、inode、mode 不变 |
| WAL 整次运行 | 配置值设到 10^11 时磁盘闸仍未知；结果是 UNKNOWN_PRESENT 不是 STOP；阶段闸照算；空 WAL 全部通过 |
| SSH 超时 | 固定 7,200 秒；命令行传超时被拒；超时和 255（有无 done 行）都记 `remote_completion_unknown`；干净运行不记；证据保存；第二次调用退出 4 |
| sd-pam | 跟随 stat 排在 uids 和 exe 链接之后且只一次；白名单外不 stat；父进程其他账号时只读 stat + status；stat 失败、属主非 root、身份变化都不豁免 |

## 过程中发现的情况

首轮 runner 变异漏了 3 项（超时和 255 被「无 done 行」一并挡住；identities 被别的比对挡住），已补专门夹具，表中是补后结果。

## 这些夹具不能说明的

- 不说明服务器状态，也不说明服务器 SQLite 版本的行为。
- 真实 10.8 GB 和 588 MB 的长读没有演练；7,200 秒够不够未知。
- `(sd-pam)` 只用替身测过；`local_scan()` 没有实跑；`oomctl`、`systemctl` 在夹具里是替身程序。
