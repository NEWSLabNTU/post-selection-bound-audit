# CL106r1 报告：重排作业（试点＋其余 19 根），本地开发

PROMPT：`cl104_repack/PROMPT_CL106r1_repack_job_local.md`，SHA-256 `381eb623…e9e1d3`（本机复算一致）。
- 第一版报告（`90365913…`）在第 1 节停下；审查方对它作出 5 条裁定，第二版（`9bf7448f…`）按裁定开发。
- 本版（第三版）按用户 2026-11-06「CL104r2 已交付」的指示，把绑定改到 CL104r2，适配接口变化，并用真实数字核算上限余量。裁定逻辑没有改。
- `FINAL_SHA_CL104r2.txt` 复算＝`e63d150e…96fc`，其中 `repack_h5.py` `a099173c…`、`verify_repack.py` `84c8883a…` 两项本机复算一致。
未连接服务器，未读真实数据。路径相对 `D:\Codex\2026-10-23\`，P＝`/mnt/disk1/thsxw/unitraj_av2_v1`。

## 0. 结论
- 第 6 节的 8 个文件都已交付。在 WSL 中，本作业的 8 条测试与 CL104r2 的 25 条测试都通过（§5）。
- 已改绑到 CL104r2，四个 stdin SHA 重新算过（§4）：两个启动 SHA 变了；两个状态读取 SHA 重算后不变，原因是它们的 payload 不含代码文件。
- 上限核算（§3）：上限（预占 − 256 MiB）≥ 原占用＋单 group 上界（含 64 KiB）＋C，20 根都成立。最小余量在 0001：140,299,532 B（1.299%，该根 0.h5 为估值）；有实测大小的 16 根余量在 1.595%–1.695%。
- 两份申请均**未批准**；没有用过 SSH。

## 1. 账本协议事实（第 1 节，与第二版相同，从略）
- 客户端：`ledger_client.py` `b048aabe`，只用标准库，不改即可导入。它没有 `settimeout`／`setblocking`（`:26-38`），所以 `socket.setdefaulttimeout(120)` 对它生效。作业加载前核 SHA，并再查一次这两个词（`job_repack.py:171-185`）。
- 服务端：账本 `0ac22a28`（＝81af7620＋第 218 行），配置 `123d9714`。
  - `task_id` 是 UNIQUE（:271）；`output_root` 须在 P 之下（:63-68、:399）。
  - commit 的字节由客户端计量（:455-464）；`artifacts.path` 是 UNIQUE（:277）。
  - 超出预占的量在每一步都会被拒（:440-442、:461-462、:481-482、:540-541）。
  - 预占不绑定进程（:270-275）。
- 旧驱动没有按 task_id 对账的约定（`serial_driver.py:1333-1335`、`:797-822`）。各条的逐行证据见第二版 §1。

## 2. 裁定与 CL104r2 接口的落实（`job_repack.py`）
1. **对账**（`:418-449`，未改）：
   - `reserve` 出错：读一次 status，按 task_id 查。ACTIVE 且五个字段都相符 → 接管 token；查不到 → `stopped_reserve_unconfirmed`；不符 → `stopped_reserve_mismatch`。
   - `commit` 出错：按 token 查。COMMITTED → 继续；ACTIVE → `stopped_commit_unconfirmed`，不 hold；其他 → `stopped_commit_state_unexpected`。
   - 我补的两处：status 本身也失败时，记为对应的「unconfirmed」；同一 task_id 或 token 出现多行，就停。
2. **超时**：`main()` 里调用 `socket.setdefaulttimeout(120)`（`:620`）。
3. **超额**：上限＝R − 256 MiB（`:342-347`）。出错后（`:451-468`）：关闭所有 HDF5 文件，量 `tree_state`；≤ R 就 hold，否则 `stopped_overrun_unbillable`。
   - **CL104r2 起，`OverrunStop` 在越过上限之前抛出**：每次写之前检查 U＋界＋C ≤ 上限，不满足就不再写（`repack_h5.py:113-130`、`:190-206`）。作业这边的处理不变；测试 3 另断言错误文字是事前停的那一句。
4. **component 与 `authorize_write(0, R)`**（`:376`，照 `serial_driver.py:856-857`）未改。
5. **CL104r2 的另两处接口变化**：
   - `repack_root()` 现在会核 root_id 属于根表，并且是单一安全路径分量（`repack_h5.py:143-155`）。作业只调用 `main()`，传入的就是根表的 root_id，所以不用改。
   - `--root` 有了自身的清单行校验，并要求与同一输入的 `--order-only` 同时通过（CL104r2 第 13 条）。作业本来就在预检里用同一根表、同一清单跑 `--order-only`，不通过就停；单根核对只在之后进行。本版新增：把 `--order-only` 的结果连同根表 SHA、清单 SHA 记进每根的进度行与 done 记录（`:300`、`:410`），使两项通过有据可查。进度行还收录了 CL104r2 的 gate 字段（`limit_bytes`、`gate_checks`、`max_used_bytes`、`max_check_bytes`、`final_used_bytes`）。

## 3. 上限核算（真实数字；算术在 scratchpad 的 `margin.py`，不属于交付件）
- 公式：R＝原占用＋⌈原占用×2%⌉（取整到 MiB）＋256 MiB；上限＝R − 256 MiB。须满足：上限 ≥ 原占用＋G＋C，余量＝两者之差。
  - G＝单 group 存储上界＋64 KiB（同 `repack_h5.group_bound`）。
  - C＝64 MiB＋P＋8 KiB。
- 原占用＝0.h5 与 file_list.pkl 各按 4 KiB 取整后相加，用来代替 `st_blocks`（`st_blocks` 本地没有读数）。
  - 大小来源：CSHA 读数 `tpack_cshar1/…/1ae8dbcca428bc1b_results.jsonl`（`459ad071`）的 `stat_after.size`。16 个 0.h5 与 20 个 file_list.pkl 是实测。
  - 0001、0006-r2、0007、0008 四根的 0.h5 是估值：取 16 根平均每样本 684,252 B，乘以 `h_count`（同 REPORT_CL104 §5）。
- G 上界：按 CL103 `KEY_USAGE_REPORT.md` §1 的固定形状逐键相乘（dtype 是 CL103 推断的，未实读）。
  - 19 个数值键按 float32／int64／bool 计，共 675,371 B。
  - `center_objects_world`、`map_center`、`center_gt_trajs_src` 按 float64 再加 3,292 B；3 个字符串键各按 256 B 计。
  - 合计 679,431 B，G＝744,967 B。作为旁证，磁盘上平均每样本 684,252 B，含元数据。
- P 估计（偏大）：原 file_list.pkl 字节数＋16 B×样本数。路径 `/data/h5/` 换成 `/data/h5_trainorder/` 多 11 B；即使每项各存一份路径字符串，再给 5 B 的 opcode 或 memo 余量。
- 按根列出（单位 B；带 * 的是 0.h5 估值）：

| 根 | 原占用 | P 估计 | C | 上限 | 需要 | 余量 | 余量/原占用 |
|---|---|---|---|---|---|---|---|
| 0001* | 10,800,668,672 | 8,893,677 | 76,010,733 | 11,017,723,904 | 10,877,424,372 | 140,299,532 | 1.299% |
| 0002 | 25,536,708,608 | 19,318,057 | 86,435,113 | 26,048,413,696 | 25,623,888,688 | 424,525,008 | 1.662% |
| 0003-r2 | 25,468,956,672 | 18,632,509 | 85,749,565 | 25,978,564,608 | 25,555,451,204 | 423,113,404 | 1.661% |
| 0004 | 23,212,064,768 | 16,852,083 | 83,969,139 | 23,676,583,936 | 23,296,778,874 | 379,805,062 | 1.636% |
| 0005 | 23,478,464,512 | 18,475,813 | 85,592,869 | 23,948,226,560 | 23,564,802,348 | 383,424,212 | 1.633% |
| 0006-r2* | 28,487,254,016 | 23,031,581 | 90,148,637 | 29,057,679,360 | 28,578,147,620 | 479,531,740 | 1.683% |
| 0007* | 26,063,589,376 | 19,510,296 | 86,627,352 | 26,585,780,224 | 26,150,961,695 | 434,818,529 | 1.668% |
| 0008* | 22,999,429,120 | 15,937,080 | 83,054,136 | 23,459,753,984 | 23,083,228,223 | 376,525,761 | 1.637% |
| 0009 | 24,297,623,552 | 18,003,219 | 85,120,275 | 24,784,162,816 | 24,383,488,794 | 400,674,022 | 1.649% |
| 0010 | 24,089,038,848 | 18,745,141 | 85,862,197 | 24,571,383,808 | 24,175,646,012 | 395,737,796 | 1.643% |
| 0011 | 23,897,653,248 | 16,908,568 | 84,025,624 | 24,375,803,904 | 23,982,423,839 | 393,380,065 | 1.646% |
| 0012 | 23,968,890,880 | 17,681,112 | 84,798,168 | 24,449,138,688 | 24,054,434,015 | 394,704,673 | 1.647% |
| 0013 | 23,244,083,200 | 16,716,831 | 83,833,887 | 23,709,650,944 | 23,328,662,054 | 380,988,890 | 1.639% |
| 0014 | 24,256,999,424 | 17,760,842 | 84,877,898 | 24,742,490,112 | 24,342,622,289 | 399,867,823 | 1.648% |
| 0015 | 29,969,219,584 | 23,819,012 | 90,936,068 | 30,569,005,056 | 30,060,900,619 | 508,104,437 | 1.695% |
| 0016 | 21,542,940,672 | 14,378,772 | 81,495,828 | 21,973,905,408 | 21,625,181,467 | 348,723,941 | 1.619% |
| 0017 | 29,150,609,408 | 24,151,239 | 91,268,295 | 29,734,666,240 | 29,242,622,670 | 492,043,570 | 1.688% |
| 0018 | 25,853,943,808 | 20,468,072 | 87,585,128 | 26,371,940,352 | 25,942,273,903 | 429,666,449 | 1.662% |
| 0019 | 25,463,812,096 | 19,633,562 | 86,750,618 | 25,973,420,032 | 25,551,307,681 | 422,112,351 | 1.658% |
| 0020 | 21,542,621,184 | 19,553,287 | 86,670,343 | 21,973,585,920 | 21,630,036,494 | 343,549,426 | 1.595% |

- 余量的含义（推断）：新 0.h5 最多可以比原 0.h5 大出余量这么多，gate 才会提前停（停时尚未越过上限，随后转 HELD）。
  - 核算里拿「原占用」代替检查时的 U，偏保守：U 不含 file_list，而原占用含。写 file_list 那一步只核 U＋P＋8 KiB，C 不再计入，更宽松。
  - CL104r2 §3 指出，给了上限时每个 group 之前都会 flush，新文件布局因此改变。若每次 flush 让 small-data 块与元数据块各浪费最多 2 KiB（推断，未实测），新文件最多多出 4 KiB×样本数：0001 约 64.6 MB（余量 140.3 MB），0015 约 179.3 MB（余量 508.1 MB），都在余量之内。
  - 0001 的 0.h5 是估值；如果它的实际每样本字节数比平均高 1.3% 以上，余量就会不够。

## 4. 绑定与 stdin（重做）
- `run_repack_start.py` 的 BINDINGS 改为：`FINAL_SHA_CL104r2.txt` `e63d150e…`、`repack_h5.py` `a099173c…`、`verify_repack.py` `84c8883a…`；PROMPT 与根表不变。payload 带的文件：`job_repack.py`（见 FINAL_SHA）、`repack_h5.py` `a099173c`、`verify_repack.py` `84c8883a`、根表 `8b6c1a8a`。
- 四个 stdin SHA-256（`runner_common_cl98.prepare` 计算；各 gate 的扫描、编译、绑定都没有问题）：

| gate | stdin SHA-256 | 与第二版相比 |
|---|---|---|
| 试点启动 | `414adead2954c853a157b9d6a0f032391e160dfa384c261f077375e930f80752`（173,329 B） | 变（原 47a4e9f6） |
| 其余启动 | `b3facb3fc756dca9fd67c87470a13117ef3517d076fbc73cb8cc151cc690a5ff`（173,317 B） | 变（原 4a0eeecf） |
| 试点状态 | `9149e1c2a900e0cc8097f65fb8d147047eafedcdeb5ad86392b6bb598a535f5f` | 重算后不变：payload 没有代码文件，远端仍是 4d016635 |
| 其余状态 | `a054957eba4714dfae1dac6f4a7a6c21cdc3251dac641ee4d0a79602f21f135c` | 同上 |

## 5. 测试（WSL Ubuntu 22.04.5，Python 3.10.12，numpy 1.21.5，h5py 3.6.0，HDF5 1.10.7）
- `cd /mnt/d/Codex/2026-10-23/task-5/cl104_repack && python3 -B -W error::ResourceWarning -m unittest -v tests/test_job_repack.py`：`Ran 8 tests in 5.133s`，`OK`。
- `python3 -B -m unittest -v tests/test_repack.py`（CL104r2，`725cb825`，没有改）：`Ran 25 tests in 4.818s`，`OK`。
- **本作业测试的改动**（总数仍为 8）：
  - 夹具配置里 `fixed_bytes` 由 256 MiB 改为 384 MiB；R − 上限仍是 256 MiB。原因：在 CL104r2 下，第一次跑有 6 条失败，都是在第一次写之前就 `OverrunStop`。夹具的根只有约 100 KB，2% 取整后只有 1 MiB，装不下 C 里固定的 64 MiB。真实根上 2% 至少约 216 MB（§3），所以这是测试规模的问题，不是作业逻辑的问题。改的是测试配置；裁定逻辑与生产配置都没有动。
  - 测试 2 新增断言：gate 的 `max_check_bytes` 与 `final_used_bytes` 都 ≤ 上限；done 记录中 `--order-only` 为通过，且所用根表 SHA、清单 SHA 与本根相同。
  - 测试 3 新增断言：`OverrunStop` 的错误文字是事前停的那一句（`nothing more written`）。
- 其余设计同第二版：真实的 `LedgerScheduler` 81af7620、可丢回复的替身客户端、真实的 repack 与 verify 子进程；rev10 读取一轮用桩函数代替。
- 变异检查重跑（scratchpad）：7 处变异仍全部被目标测试抓到。真客户端经 socket 连真账本的演练重跑：预检全部通过，因 WSL free 低于 4 TB 停为 `stopped_budget_gate`，没有调用 reserve。

## 6. 没有验证的
- 服务器上 h5py 3.16 与 HDF5 的行为、flush 后的真实布局与大小、约 3.5 万次 flush 的耗时（CL104r2 §3 也没有测过）、mincore 与 rev10 读取一轮的真实结果，都没有覆盖。
- §3 中 4 根的 0.h5 是估值；G 的 dtype 是推断的；P 是偏大的估计；`st_blocks` 本地没有读数。
- 账本守护进程 2830719 是否还在：未读。

## 7. 状态
交付完成，已停。两份申请未批准；没有连接服务器。

## 8. r2 修订（`PROMPT_CL104r3_CL106r2_fix_local.md` `460586f5…` 的 B 部分，及用户「CL104r3 已交付」的指示）
- 改动：`job_repack.py`（`e0115e31`）、`run_repack_start.py`、`tests/test_job_repack.py`、两份申请、本报告与 FINAL_SHA。r2.1 按用户指示另改了 `run_repack_status.py`：只改两条批准行，改为 `批准 CL106r2：重排试点作业状态读取`／`批准 CL106r2：重排其余作业状态读取`；批准行不进入 stdin，所以状态读取的 stdin 不变。
- **B1**：拿到 token（包括对账接管的）之后，先以排他方式写 `write_domain/reservations/reservation_<根>.json` 并 fsync（`:423`），写失败即 `stopped_reservation_record_failed`，附 token。此后每个终态都带 `reservation` 身份。`end()` 改为先写 `terminal.json`，再写日志；日志失败不影响终态。
- **B2**：失败时如果没有输出根目录，就先 `os.mkdir` 一个空目录（`:518`），再按它的实际占用 hold；mkdir 失败即 `stopped_zero_output_unsettled`。按用户指示适配 CL104r3（`:508-514`）：
  - `ProfileStop`（写任何东西之前）以及建目录之前的 `OverrunStop` → 走空目录加 hold；
  - 带 `final_over_limit` 的 `OverrunStop`（写完之后、文件保留）→ 按原逻辑先量占用，≤R 才 hold，否则 `stopped_overrun_unbillable`。
  - 两者原本都是 `RepackError` 的子类，走的就是同一条路径；本版只在明细里加了 `error_type`／`profile_stop` 以便区分。
- **B3**：每次预占之前（包括第一根，各阶段都查）检查截止时间，已过即 `deadline_before_<根>`（`:399`）。原有的「每根做完再查」照旧保留。
- **B4**：锁名按每次启动区分，为 `write_domain/repack.lock.<lock_tag>`（`pilot_s01`／`rest_s01`），由作业在预检第一步以 `O_CREAT|O_EXCL` 创建，写入作业身份，结束后不删（`:264`）。
  - 创建之前先看其他 `repack.lock.*`：每个都必须读得出来，且所指 job 目录里已有 `terminal.json`，否则 `stopped_locked`。
  - 远端启动脚本也会预先拒绝「本次的锁已存在」的情况。
  - 其余阶段的批准行写明「（上一阶段终态已核）」。
  - PROMPT 的写法是「共用 `repack.lock`」，又说以 `repack.lock.<阶段>` 新建。我取后者，并用「阶段＋启动号」作为后缀，以便同一阶段重启时换锁名。
- **B5**：
  - 每轮计时开始前一刻，用 `just_before` 再量一次目标文件的 mincore（`:675`）；≥10% 即该轮无效。
  - 样本数不等于请求数，或顺序不一致，也算无效。
  - 任一无效 → `pilot_inconclusive`，数据照常写出。
  - 主指标是每秒样本数；MB/s 只作参考。
  - 关闭增量（r2.1，按裁定改）：`close_increment`（`:616`）＝`u_after_close − u_before_close`，取自 repack_h5 07667b93 的输出（`repack_h5.py:270`、`:273`）。file_list 的占用另报：作业量得的 `st_blocks×512`（`:445`）、文件大小，以及 `final_used − u_after_close`。repack 输出缺这些字段时就抛错，不会悄悄改用别的口径。
- **B6**：done 记录写入根表 SHA 与清单 SHA；`recorded_problem()` 核对两者都等于当前绑定值（`:375`）。
- **B7（r2.1 重做）**：绑定 `FINAL_SHA_CL104r2.txt` `88d62616…`（r3 加 `u_*_close`）、`repack_h5.py` `07667b93…`、`verify_repack.py` `9a38222f…`，以及 PROMPT `460586f5…`。该 SHA 取自目录中的清单，与磁盘文件复算一致；用户已确认 07667b93 即所指版本。
  - stdin：试点启动 `cf1e57e236d564542dcdb74c033658f84b2b2b79ec9bdbc3cd494080d7000739`，其余启动 `4f3cd80f01ed3585daecd2b691f2fa8db808bac493045342259abfd59b5452b5`（此前的 2b076e4f／f37a7c71 作废）。
  - 两个状态读取 stdin 重算后不变（9149e1c2／a054957e）。
  - 四个 gate 的第 2 步检查全部相符。
- **余量**：CL104r3 的 `group_bound` 对每个 dataset 多计 4 KiB，即每个 group 多 90,112 B。0001 的余量降为 140,209,420 B（推断）；初始化检查 C＋1 MiB ≤ 上限，各根都满足。
- **测试**（WSL：numpy 1.21.5，h5py 3.6.0，HDF5 1.10.7；repack_h5 为 07667b93）：`test_job_repack.py` `Ran 13 tests`，`OK`；CL104 `test_repack.py`（`e1ef184f`）`Ran 29 tests`，`OK`。新增 9–13，各对应 B1、B2、B3、B4、B5；r2.1 只在测试 2 中加了关闭增量与 file_list 占用的断言。
  - 旧测试的调整，都只是适配，没有降低判据：
    - 测试 3 不再依赖某一版的错误文字，也不要求有 0.h5（r3 在建目录之前就停）；(b) 改为「写完后实测超过 R」来构造 unbillable。
    - 测试 7、8 把时钟推进移到根完成之后，原因是新增了预占前检查。
    - 夹具配置增加 `lock_tag`。
  - 12 处变异（原 7 处＋新 5 处）都被目标测试抓到。
  - 演练（scratchpad，替身账本）：真实的 `ProfileStop`（源 group 带 attr）和真实的建目录前 `OverrunStop` 都以 `held` 结束，空目录被建出，账本 HELD 4,096 B。`final_over_limit` 在正常数据下被逐次检查挡住，没有单独构造。

## 9. r3 修订（`PROMPT_CL104r4_CL106r3_fix_local.md` `4add0797…` 的 B 部分）
- 改了 `job_repack.py`（`2b177d61`）、`run_repack_start.py`、`tests/test_job_repack.py` 与两份申请；按 PROMPT 通用要求 1，另更新本报告与 FINAL_SHA。
- **B1**：`reconcile_reserve()`（`:524`）只返回匹配的行，不再写日志。作业先排他写出 `reservation_<根>.json`，再在受保护的 try 块里写 `reserve_reconciled`（`:475`）。这条日志写失败，就走「空目录或已有目录＋hold」的失败路径，终态带 token。
- **B2**：读 status、核完两道门之后，紧挨着 `reserve()` 再查一次截止时间（`:453`）。已过即 `deadline_before_<根>`，终态明细注明 `after='status'`。
- **B3**：`acquire_process_lock()`（`:290`）对 `write_domain/repack.process.lock` 加 `fcntl.flock(LOCK_EX|LOCK_NB)`。
  - fd 在作业期间一直持有：进程退出时随之释放；`run()` 结束时也会关闭，以便同一进程里的下一个作业。
  - 取不到即 `stopped_locked`。
  - 原有按启动区分的锁文件保留，作为记录。
- **B4**：`Job.repack()`（`:591`）同时捕获 stdout 与 stderr；出错时以排他方式写入 `job/repack_<根>.out`，再把异常照原样抛出。`write_failure()`（`:556`）记录 `overrun_result`（即 `OverrunStop.result`）和 `occupancy_close`（`:128`：`u_before_close`、`u_after_close`、`final_used_bytes`、`final_over_limit`），并写一行 `write_failure` 日志（`log_quiet`，`:222`，写不进去也不改变结果）。进度记录与完成记录也带 `occupancy_close`。
- **B5**：`pass_summary()`（`:754`）一个样本都没有时，速率与百分位记为 null，不抛错；`keys[0]` 的路径核对改为只在有键时进行。有效性判定因此判为无效，终态 `pilot_inconclusive`。
- **B6**：绑定 PROMPT `4add0797…`、`FINAL_SHA_CL104r2.txt`（按 r4 重写，`52af80ec…`）、`repack_h5.py` `5b7dcd5e…`、`verify_repack.py` `9a38222f…`；清单中各文件本机复算一致。
  - stdin：试点启动 `8cbec8d9caaebab4476b0c5ddf4854fce346634370a63373264deaef307bdd29`，其余启动 `d1f1a390c61b19384b26f75a4c5e745b433e945c80aadbd828fdb541a1248916`；状态读取重算后不变（9149e1c2／a054957e）。
  - 四个 gate 的第 2 步检查全部相符。远端脚本未改（`0af50e29`）。
- **测试**（WSL：numpy 1.21.5，h5py 3.6.0，HDF5 1.10.7；repack_h5 为 5b7dcd5e）：`test_job_repack.py` `Ran 18 tests`，`OK`；CL104 `test_repack.py`（`f58a9f36`）`Ran 31 tests`，`OK`。
  - 新增 14–18：
    - 16 用一个真实子进程持锁；
    - 17 把 `repack_h5.repack_root` 临时包一层，按 `final_over_limit` 的方式打印结果行并抛出带 `result` 的 `OverrunStop`；
    - 18 直接用 `pass_summary` 生成零样本结果。
  - 5 处变异都被目标测试抓到（变异脚本在 scratchpad，不属于交付件）。
  - 真客户端经 socket 连真账本的演练重跑：先取进程锁，再取锁记录，走完预检，停为 `stopped_budget_gate`。
- **登记**：`repack.process.lock` 是写入域里的一个空文件，首次使用时创建，不删除。
## 10. r3 重新绑定（CL104 修订后）
- 只重新绑定，`job_repack.py` 未改（仍为 `2b177d61`）。绑定目录中的 `FINAL_SHA_CL104r2.txt`（`9834d109…`，表头为 r4 加根组 attr dtype 规则，以及 file_list 前停止时报告关闭占用），其中 `repack_h5.py` `36560d15…`，其余各项本机复算一致。该清单取自目录，与磁盘文件复算一致；用户已确认 36560d15 即所指版本。
- **核对 `write_failure()`**：
  - `repack_h5` 36560d15 有两处 `OverrunStop` 带 `result`：写 file_list 之前的 gate 停止（`:320-325`，0.h5 已关闭，`stopped_before='file_list.pkl'`）与 `final_over_limit`（`:335-337`）。两处的结果行都含 `u_before_close`、`u_after_close`（`make_row`，`:306-317`）。
  - `write_failure()` 用 `getattr(exc, 'result', None)` 取得结果行，并经 `close_occupancy()` 记录这两项，不需要改代码。
  - 其余两处 `OverrunStop`（每次写之前、建目录之前）的 `result` 为 None，此时 `occupancy_close` 记为 null。
- **测试 17 补了一段断言**（测试数仍为 18）：临时让真实的 `repack_h5.Gate.check` 在 `file_list.pkl` 那一步停下，由真实的 `repack_root` 附上结果行。断言：终态为 `held`；`stopped_before=='file_list.pkl'`；没有写出 file_list；`occupancy_close` 的 `u_before_close`、`u_after_close` 是整数，且等于结果行里的值。
- stdin：试点启动 `65b26eab2256870d870fc097bdff196641b186048031a37c919ea173b3dca6ca`，其余启动 `b0e23b32a603026e5350316d88c72eaebae4e476c869b9f3bbf5e85db8b68e88`（8cbec8d9／d1f1a390 作废）；状态读取不变（9149e1c2／a054957e）。四个 gate 的第 2 步检查全部相符。
- 测试（WSL：numpy 1.21.5，h5py 3.6.0，HDF5 1.10.7；repack_h5 为 36560d15）：`test_job_repack.py` `Ran 18 tests`，`OK`；CL104 `test_repack.py`（`3fcb4221`）`Ran 33 tests`，`OK`。