# CL v0.96 夹具结果

全部数据都是合成的，没有连接服务器。原始结果在 `test_results\`。

| 套件 | 平台 | 结果 | 文件 |
|---|---|---|---|
| 远端脚本 + 判定 | WSL，Python 3.10.12，私有 tmpfs + 私有 PID 命名空间 | 211 / 211 | `remote_fixture_tests.json` |
| runner | Windows，Python 3.9.13，ssh / 扫描 / which 注入 | 107 / 107 | `runner_tests.json` |
| 变异（远端 + 判定） | 同远端 | 69 / 69 抓到；2 个未改动对照副本都通过 | `mutation_remote.json` |
| 变异（runner） | 同 runner | 22 / 22 抓到；1 个未改动对照副本通过 | `mutation_runner.json` |

运行方式：

```bash
tests/wsl_private_tmpfs.sh python3 -B -I tests/test_remote_g2.py test_results/remote_fixture_tests.json
```

```bash
tests/wsl_private_tmpfs.sh python3 -B -I tests/mutation_check.py remote test_results/mutation_remote.json
```

```bash
python -B tests/test_run_g2.py test_results/runner_tests.json
```

```bash
python -B tests/mutation_check.py runner test_results/mutation_runner.json
```

## 提示 §4 与附言要求的覆盖

| 要求 | 夹具 |
|---|---|
| 链接拒绝：根 | 产物根、控制目录中间一级、隔离根都是链接 → 拒绝，不出 SHA，判定非通过 |
| 链接拒绝：产物文件 | `0.h5` 是链接：树拒绝，目标文件未被打开，`h5_full_sha` 自身也拒绝；读取途中换成链接 → 不出 SHA |
| 链接拒绝：配置 | 配置是链接且背后字节正确 → 拒绝，不连账本，四闸未知 |
| `0.h5` 途中增长 / 截断 / 失败 | 另有 touch、换文件、**同大小同 mtime 换 inode**、换链接：都不出 SHA，字节数等于实际读取量且不超上限，判 STOP |
| `0.h5` 预读大小不符 | 不打开，读 0 字节，不扩容，判 STOP |
| 树口径与样例一致 | 合成目录（嵌套、空目录、稀疏文件、非 ASCII、固定 mtime）与绑定 `_tree_state` 五键相同；确认遍历顺序不是排序序；改 mtime、改分配字节后两者同步变化 |
| 条目上限不出 SHA | 到上限无 SHA、无树值；恰好等于条目数时仍算出同值；运行中判未知且不读 `0.h5` |
| 进程引用命中 / 不命中 | 真实 `/proc` + 合成子进程（cwd、fd、cmdline、无引用）与绑定 `_processes_referencing` 逐 pid、逐理由一致；替身另测 ` (deleted)`、兄弟路径、子串口径 |
| 同账号不可读 / PID 消失 / 范围外 | 分别记录；其他账号只读 stat + status（读取记录逐项核对）；有缺口时「无引用」判据为 None |
| readlink 范围 | `proc_link` 拒绝 `../../etc/x`、`environ`、绝对路径 |
| `(sd-pam)` | 通过各项时豁免并列出不可读项；父进程是别的二进制时不豁免并停止（替身） |
| 验收目录四项分开 | 根在而 token 不在、token 目录在、记录在、根不在、根不可搜索（`read_failed`，不写成不存在）、token 是链接（`not_checked`） |
| RPC 失败 | 套接字不在、`ok: false`、无法解析、`ok: true` 但无 reservations 列表、endpoint 不符（不连接）：账本行与四闸未知，不通过 |
| 四闸 | 通过；差 1 字节；恰好在下限；fresh 高于配置决定结果；某阶段超限 1 字节；非 autobot 阶段超限也失败；结果等于直接调用绑定 `evaluate`；各项输入缺失为未知；确定的 False 不被未知掩盖 |
| 隔离账本 | 枚举与绑定先例代码逐项相同（`scenarios`、深度、后缀）；总量取完整预占 700，不取未写入 550；WAL 模式库读后无 `-wal` / `-shm`；链接、损坏、不可列、FIFO、旁文件是链接、根是链接、进程持有：都不给总量，磁盘闸未知，阶段闸照算 |
| 候选结构差异不止 `$.acceptance[1]` | 改外层字段、sequence、`acceptance[0]`、加第三项 → 退出 3，不 SSH |
| 候选变化改变绑定 | 改 token / 树值 / 回执 SHA / 根 / 重复 batch_id / 多键 → 拒绝；值相同但字节变化也改变 stdin SHA |
| stdin SHA 不符 | 退出 3，不 SSH，不建 attempt |
| 候选字段自动绑定 | 从 stdin 解码逐项等于候选文件；载荷批次字段随候选变化；脚本里写入 token / SHA / 批次名 / 服务器路径 → 拒绝 |
| 只读 | 每个主要情景核对：夹具树不变、审计无写打开、无 `file_list.pkl` / `provenance.jsonl` 打开、输出无合成内容哨兵、只有白名单命令 |
| 端到端 | 真实 `python -B -I -S -` 喂 stdin 字节：退出 0，无 stderr，真实小 tmpfs 只让磁盘闸为 False（statvfs 未替换） |

## 过程中发现的情况

1. **第一轮变异有 9 项没抓到，都已补上。** 3 项在 runner，6 项在远端。这些防线代码本来就在，只是被其他防线一并挡住或夹具没触到，补的是专门夹具，没有改工具的判定行为。
2. **另外 3 项是环境噪声造成的假抓到。** 同一 WSL 里当时有 CL92 的测试在跑，真实 `/proc` 扫描看到那些进程，夹具偶发失败，变异被算成抓到。夹具改到私有 PID 命名空间后，这 3 项露出来并补上（账本 `complete` 标记、`immutable=1`、覆盖缺口）。CL92 的进程没有被触碰。表中结果来自隔离后的全量重跑。

## 这些夹具不能说明的

- 不说明服务器当前状态，也不说明真实 `0.h5`、树值、账本或隔离库的任何读数。
- 真实 10.8 GB 读取没有演练；夹具文件约 3 MiB，上限按载荷替换。常量 10,791,865,942 由 runner 测试和 CL90 证据比对。
- `(sd-pam)` 例外只用替身测过。
- `local_scan()`（PowerShell 连接清单）没有实跑，只注入替身；脚本除匹配模式增加 `run_g2|remote_g2` 外与 CL90 fix2 相同。
- 服务器 Python 为 3.10.22，夹具为 3.10.12。
