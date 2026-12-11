# CL776 派发：118 服务器（newslab-118-server）与 lab drive 只读普查

级别 1 - 写错的代价是按错的容量、网速或他人占用给负责人提 118 的用途建议，排错卡、多走一轮；恢复途径是重测，本派发不占卡、不训练、不建数据、不碰任何现有运行。
Action: read-only
写于 2026-11-29 22:16，CL776 审查会话（由交接 [C01] 开出），skills 发布 `T5\cl635_skills_release_active`。收件：负责人新开的执行会话。负责人发出本派发即为批准。输入：118 的系统状态、118 上能看到的 lab drive、142 / 243 / 241 的挂载配置与网络。写入目标：本机 `T5\cl776_server118_survey\exec\`；118 上本账号 home 下新建的 `cl776_survey\`（只放 KB 级的小文件，见第 2 节）；lab drive 上本账号新建的测试目录（第 3 项，有条件）。可能的花费：无 GPU；第 3、4 项的读写与传输各有上限。

## 0 这份工作支持什么

负责人 11-29 问：118 的两张 4090 能否一起工作，盘满时数据能否放 lab drive [C02]。118 能不能缩短 MTR 三颗种子 × 两个数据集的日程 [C03]，取决于三样东西：数据能以多快的速度到达 118 或从 lab drive 读出、118 有多少能用的空间、这台机器别人用得多不多。本派发只把这三样量出来；用途建议由审查方在普查回来后另写，本派发不批准任何占卡安排。

## 1 基础（第 0 步用脚本核对路径与 SHA-256，不符就停）

- 交接：`D:\Codex\2026-10-23\task-5\cl774_server118_handoff\HANDOFF_CL774_SERVER_118_AND_LAB_DRIVE.md` [C01]
- 负责人的截图（118 面板，21:59 前后）：`D:\Codex\2026-10-23\task-5\cl774_server118_handoff\SCREENSHOT_118_20261129_2159.png` [C04]
- CL722 补充 04 r2（已有的 lzf、到 142 的路、241 的普查；本派发不重复这些）：`D:\Codex\2026-10-23\task-5\cl722_mtr_trial_dispatch\DISPATCH_CL722_SUPPLEMENT_04_COMPRESSION_ROUTES_241_r2.md` [C05]
- 转发代理的条件（第 4 项沿用）：`D:\Codex\2026-10-23\task-5\cl722_mtr_trial_dispatch\RULING_CL722_DIRECT_ROUTE_TRY_r2.md` [C06]
- 142 的钉住主机公钥：`D:\Codex\2026-10-23\task-5\cl471_wayformer_training\remote\known_hosts_142` [C07]
- 以前的只读普查样板（可以照它的写法，不必照搬）：`D:\Codex\2026-10-23\task-5\cl114_new_servers_survey\tool\remote_survey.sh` [C08]；它在 133 上看到 `/mnt/nas`、`/mnt/newslab_nas` 两个目录，当时没有挂载 [C09]。
- 核对纪律：`D:\Codex\2026-10-23\task-5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` [C10]，从 `---` 一行到文末全文适用。

## 2 第 1 步：连上 118（前提，先做，失败就停）

1. 本机 VPN 已连（问负责人确认）。在本机已有的 SSH 配置与记录里找 118 的地址、账号与主机公钥（只看本机 SSH 配置文件和 `known_hosts`，以及上面点名的 T5 目录）。118 的地址目前没有任何文件记载 [C11]。
2. 用 `ssh -o BatchMode=yes -o StrictHostKeyChecking=yes` 执行 `hostname`，应返回 `newslab-118-server` [C04]。
3. 以下任一情况就停下，用审批提示问负责人，不自己处理：找不到地址；没有主机公钥（不得首次连接时自动接受）；需要密码；公钥未被接受。负责人当初为 133、139、241 做过同样的准备（加公钥、接受指纹）[C12]。
4. 连上后第一条命令是 `nvidia-smi`。之后在 118 的 home 下建 `cl776_survey\`，只放 known_hosts 副本、诊断脚本这类小文件，合计不超过 10 MiB；118 的两块本地盘都只剩约 28 GiB [C04]，本派发不往 118 本地盘写任何数据文件。

## 3 要查清的四项

### 第 1 项：118 本身

- 账号：`id`、home 在哪块盘、配额（有 `quota` 就读）、本账号在 `/`、`/mnt/reneg`、home 和 `/mnt/*` 下各目录的写权限（`[ -w ]` 判断，不写测试文件）。
- 盘：`lsblk`（含 ROTA 与型号）、`df -hT`、`/proc/mounts` 全文、`/etc/fstab`、`/etc/auto.master` 与它引用的 `/etc/auto.*`（存在就读）。
- 谁占了盘：对 `/` 与 `/mnt/reneg` 各跑一次 `nice -n 19 ionice -c3 timeout 1800 du -x --max-depth=2`，只记目录名与大小，不打开任何文件。这两条 du 的目录遍历由本派发点名授权（纪律 D）。别人目录的 “Permission denied” 是预先写明的结果，不算第 6 类停下；记下被拒的目录数与 du 合计与 `df` 已用量之差。
- CPU、内存、负载、`/proc/pressure/io`、网卡（`/sys/class/net/*/speed`、状态、IPv4）。
- 别人的使用：`nvidia-smi` 的计算进程（PID、显存、所属用户）；`ps -eo user,pid,etime,pcpu,pmem,comm --sort=-pcpu` 前 30 行（只要命令名，不要参数）；`last -F` 读 wtmp，按用户 × 一天中的小时汇总登录次数，只交汇总表；`uptime`。
- 环境，不安装：驱动版本与它支持的最高 CUDA、`nvcc`（有就读版本）、`gcc --version`、python3 / conda 的有无与版本、能否从 118 用 HTTPS 头请求访问 `pypi.org`、`download.pytorch.org`、`conda.anaconda.org`（只发 HEAD，不下载）。另外从 CL722 已有记录（`T5\cl722_mtr_trial_dispatch\records\` 与该目录的交付文件，点名可读）找出 142 上 MTR 训练用的环境：python、torch 及其 CUDA 构建、自建算子；再到放这个环境的主机上对该环境目录跑一次 `du -sh`（点名授权这一处），报体积。由此写出“在 118 上装起它需要多少空间、缺什么”，不实际安装。

### 第 2 项：lab drive 是什么

- 先从 118 的 `/proc/mounts`、`/etc/fstab`、autofs 映射里认出它：挂载点、类型（NFS / SMB / FUSE / 其他）、服务器地址、挂载选项（含 `rsize`、`wsize`、版本、缓存相关项）、`df` 总量与剩余、本账号的读写权限、根目录第一层的目录名。autofs 的挂载点用 `ls -d <挂载点>/.` 触发即可。
- 认不出、或有几个候选拿不准哪个是负责人说的 lab drive：列出候选与证据，用审批提示问负责人，不往别处找。若它是云端同步盘（Google Drive、OneDrive 之类）而非网络文件系统，记下即可，不做第 3 项的测速。
- 从 142、243、241 各读一次 `/proc/mounts`、`/etc/fstab`、autofs 映射，回答它在那台机器上是否已挂载；没挂载就用 `timeout 3 bash -c '</dev/tcp/<NAS 地址>/<端口>'` 试一次对应端口（NFS 2049，SMB 445），只报通不通。不在这三台上挂载任何东西。

### 第 3 项：从 118 读写 lab drive 的速度（有条件）

条件：lab drive 已挂在 118 上、本账号可写、剩余不少于 1 TiB（测试文件 32 GiB，不到剩余的 3.2%）。不满足就跳过，写明哪一条不满足。

1. 在 lab drive 上本账号新建 `cl776_readtest/`，写 8 个各 4 GiB 的测试文件（内容随机，不取任何已有数据），记下写速。
2. 8 个都写完后，先单进程读其中一个，再 8 进程并发各读一个，各至多 60 秒；读时绕开 118 本机的页缓存（直接 I/O；文件系统不支持时说明你用的办法与它的局限）。报 MB/s、各进程的 CPU 时间、读时 118 的网卡流量。
3. 测试文件留在原处，列出路径与大小；本派发不授权删除，删不删由负责人另说。
4. 别人的文件一个都不读。

### 第 4 项：118 与 142、243、241 之间的网速（有条件）

条件：`T5\cl722_mtr_trial_dispatch\` 下出现以 `DELIVERY_CL722_SUPPLEMENT_04` 开头的交付文件之后才做，避免与补充 04 的路径测试 [C05] 互相挤占。其他三项做完时它还没出现，就不做本项，交付里写“第 4 项待做”，不必等。

1. 路由：本机开到 118 的会话打开代理转发，118 再连 142、243、241；条件照转发裁定 [C06]：不加任何 authorized_keys、不生成密钥、私钥不离开本机、转发只在这次会话里开、不写进配置文件；需要在本机启动代理或往代理里加钥匙时，先用审批提示问负责人，他不同意就跳过本项。主机公钥核对用钉住的文件（142 用 [C07]；243、241 用 CL722 执行方用过的钉住记录），放在 118 的 `cl776_survey\` 里传给 ssh，不改账号自己的 `known_hosts`。
2. 传输内容用 `/dev/zero` 生成的流，两端都不落盘：方向 X→118 在 118 上跑 `ssh X 'head -c <N> /dev/zero' | sha256sum`；方向 118→X 用 `head -c <N> /dev/zero | ssh X 'sha256sum'`。所以 142 的 `/tmp3` 与 241 的 WOMD 数据都不被读，WOMD 评估分片不离开 241 [C13]。
3. 每个方向先单流、再 4 条并行流；每次合计至多 4 GiB、至多 10 分钟。报 MB/s、两端 CPU 占用、`sha256sum` 与同样字节数的本地摘要是否相等。连不上的路记下错误，只重试一次。

## 4 科学约束（不可变）

- 不读任何真值、标签、开发集或留出集的分数；不打开 WOMD 或 nuPlan 的任何数据文件。
- 不占卡：不在 118 或任何机器上启动 GPU 进程。
- 不删、不改、不移动 118、lab drive 与三台服务器上任何别人的文件；不碰任何进程（不发信号、不改优先级）；不 sudo；不挂载、不卸载。
- 本派发不处理 Wayformer 评估、MTR 日程与地图方案，这些归 CL722 的审查会话 [C14]；不给 CL722 的执行会话发任何东西。

## 5 验收（审查方列性质，执行方写验收计划，随交付一起回来）

按纪律 C 节写验收计划，每条性质一行：检查脚本（路径、SHA-256）、预期值及来源、一个必须通过的用例、一个只改一个字段且必须失败的用例；第一次运行前记下计划的摘要 [C10]。

- P1 每个报出的数字都能追到一份原始输出与它的观察时间。保护：建议不建立在转述上。必须失败的情形：报告里一个数字在原始输出里找不到。
- P2 第 3 项的读速不是从 118 页缓存读出来的。保护：不把缓存速度当成训练能拿到的速度。必须失败的情形：同一文件不绕缓存连读两次，第二次的数被当作结果。
- P3 本会话在服务器与 lab drive 上的全部写入都落在第 2 节点名的写入目标之内。保护：共用盘与别人的数据。必须失败的情形：命令记录里出现一处写到点名目录之外的命令。
- P4 第 4 项每次传输两端的字节数与摘要相等。保护：报出的 MB/s 对应真实到达的字节。必须失败的情形：接收端摘要与发送字节数的本地摘要不同。
- P5 磁盘占用表只含目录名与大小。保护：不读别人的文件内容。必须失败的情形：命令记录里出现对别人文件的打开或读取。

可以另加至多三行“未列的性质”，写明各防什么损失。

## 6 授权与停下

- 工程问题（脚本写法、解析、超时、包装器）在上述约束内自己解决，事后记录；纪律 E 节适用。
- 停下照纪律 A 节；拿不准是否触及就停下问。另外在第 2 节第 3 条、第 2 项第二条、第 4 项第 1 条所写的情况下用审批提示问负责人。
- 子代理与工作流可以用：代理的结论不直接用，进交付的每一点由保存的脚本重新得出并打印观察值与预期值；交付附代理工具调用的范围记录（次数、工具、点名路径之外的调用）；代理同样受纪律 D 节与本派发的服务器约束 [C10]。

## 7 交付

`T5\cl776_server118_survey\exec\DELIVERY_CL776_SERVER118_SURVEY_<日期>.md` 一份，含：四项结果（每项附原始输出路径）；一张汇总表（118 的卡、两块本地盘与 lab drive 的总量 / 剩余 / 类型 / 本账号可写否、118 网卡速度、第 3 项单路与 8 路读速及写速、第 4 项每条路每个方向的单流与 4 流 MB/s）；验收计划与结果；纪律 C 节的前提文件节与破坏性命令扫描；所有脚本的路径与 SHA-256。不需要你给建议或结论。交付后停下。

```claims
C01 | sha | T5\cl774_server118_handoff\HANDOFF_CL774_SERVER_118_AND_LAB_DRIVE.md | ca61a800640f49a44b277e1dfb693de6814d6b6316f25761e1766e208b890aef
C02 | line | T5\cl774_server118_handoff\HANDOFF_CL774_SERVER_118_AND_LAB_DRIVE.md | 9 | contains "我们把数据放到lab drive里面行不行"
C03 | sha | T5\cl722_mtr_trial_dispatch\SCHEDULE_MTR_WAYFORMER_AND_DECISIONS_20261129_r2.md | abb4ee0f0f66f1fcf38e3954bc7e40446d97aee7aeea43b365e8d838550d524e
C04 | sha | T5\cl774_server118_handoff\SCREENSHOT_118_20261129_2159.png | 0bd39b2f44a10ae6d1233699e60407527d7037dd05a8ebc1668137fdb8c7a354
C05 | sha | T5\cl722_mtr_trial_dispatch\DISPATCH_CL722_SUPPLEMENT_04_COMPRESSION_ROUTES_241_r2.md | 0cc7213771fafc5581ee8b64e5506959d1f505dfbf79efc7e791deec0d534b1b
C06 | sha | T5\cl722_mtr_trial_dispatch\RULING_CL722_DIRECT_ROUTE_TRY_r2.md | 38c81ce4a570d6f906e16c8c64b739f86b11feb69d7f479849c7f2d68553f917
C07 | sha | T5\cl471_wayformer_training\remote\known_hosts_142 | c2899cd6df9496d780e8c91f740d4ee85efb7cb357d60ac305a2e39df9d7ad6e
C08 | sha | T5\cl114_new_servers_survey\tool\remote_survey.sh | 44643b91492f2d5c67f202f698590881e8931948a66b100f2cfd7a2457a38077
C09 | line | T5\cl114_new_servers_survey\evidence\10.4.42.133.stdout.txt | 130 | contains "/mnt/newslab_nas owner=root perm=755 writable_by_me=no"
C10 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C11 | server | 118 的地址、账号与主机公钥 | executor verifies in step 1
C12 | line | T5\cl114_new_servers_survey\PROMPT_CL114_new_servers_readonly_survey.md | 7 | contains "用户本人已把本机公钥加入三台服务器"
C13 | line | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2152_wayformer_cert_supp04_r2.md | 6 | contains "评估分片不离开 241"
C14 | line | T5\cl774_server118_handoff\HANDOFF_CL774_SERVER_118_AND_LAB_DRIVE.md | 24 | contains "不改它的决定，不向它的执行会话发东西"
```
