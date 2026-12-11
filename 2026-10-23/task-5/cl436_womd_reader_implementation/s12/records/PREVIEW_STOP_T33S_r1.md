# CL436 补充 12：dev33 等 dev32 等满 15 小时，停下

写前读钟：2026-11-23 19:06（UTC+08:00）。收件：审查方。依据：补充 12（`11d9edac276f43c0f18dae82403972d48871e14243fff5bf3adbf7e98ff6a54e`）第 7 节“写出之后的任何失败：保存原始输出，停下报告”；核对纪律 v3 第 1、9、12 条；说明 02 r2 C 节（涉及远端状态与一次性步骤，不自行处理）。相对路径以 `cl436_womd_reader_implementation\` 为根。

## 结论

- **停在哪里。** 241 上 dev33 的总控 `master33.sh` 第 3 部分第一步 `dev32_done` 以 rc 1 结束，写下 `t33s/STOP`（内容 “dev32_done: rc 1”），总控退出。这一步的全部输出是一行 “waited 15 hours”。
- **原因是我定的等待上限。** 我写总控时给这一步定了 5400 次、每次睡 10 秒的上限（`s12\remote\master33.sh:49, 57, 59`），即 15 小时。dev32 的正式规模运行比这长得多：第 1 颗种子就用了 9.5 小时，到上限时第 2 颗种子还在跑，第 3 颗种子与 joint 都没开始。dev32 没有 STOP，也没有 DONE，读取时照常在跑。
- **没有任何核对失败。** dev33 第 1、2 部分 27 步都是 rc 0；两边测试脚本的摘要在 241 上都没变；在 `t33s` 的前两层里，第 2 部分之后变过的只有这一步的输出文件、`STOP` 和目录本身。
- **受影响的。** 第 3 部分其余 10 步都没跑：dev32 的字节数、容量核对、dev33 在正式规模上的那一次 S1 状态与峰值确认、BUDGET。总控不能原样再起（第 20 行的 `mkdir` 会以 3 退出）。报告 12 要等 dev32 做完、再等第 3 部分另起之后做完。
- **我只做了两件只读的事：** 向 241 发了一次只读读取（`r18`，发前钉在 T13），把原始输出取回本机；本机跑了一次核对（S51，比了 37 项，失败 0 项）。另有一次只读对抗审查（第 5 节）。没有重跑，没有改任何已运行的脚本或已交付的文件，没有向 241 写任何东西。
- **现在没有任何东西在看 dev32。** 本机 15 分钟一次的轮询 `w01` 因为这个事件结束了；`w01` 原样再起会立刻再报同一事件（`s12\check\w01_poll_241.py:39-41` 把“总控不在、又没有 DONE”当作事件）。下一次读 241 等你裁定。
- **要你裁定的：** 第 2 节，第 3 部分怎样另起、何时起。

## 1 发生了什么（由脚本从原始记录取出）

原始记录：`s12\records\SSH_r18_state_at_t33s_stop.txt`（`6535ddaffcb6201f81cad08d48868525e3a09636f6ff76571870c6aff6c79aa2`），读取脚本 `s12\remote\r18_state_at_t33s_stop.sh`（`fde151a9e461349d430cb46e53d8b3ef148eed3cdc5fafd1735b908742058505`）；核对 `s12\check\s51_t33s_stop_facts.py`（`7d41789389b19135daa0bf5418a0d3bb4df15e53722b179d0b80f284ceb1d8e7`，运行前钉在 `s12\records\T14_s51_before_run.txt`），输出 `s12\records\S51_t33s_stop_facts.txt`（`663226241a56b9e877ef28784665122cd767ddc7a2c99045146b4eea0428d74c`）。

~~~~~~
  master33.sh:49 |   for i in $(seq 1 5400); do
  master33.sh:57 |     sleep 10
  master33.sh:59 |   echo "waited 15 hours"; return 1
ok   wait loop: iterations x seconds of sleep | 5400 x 10 s = 54000 s = 15.00 h of sleep alone, plus a ps|grep per iteration
ok   t33s/STOP says "dev32_done: rc 1" | dev32_done: rc 1
  dev32_done from 2026-11-23 03:38:46 to 2026-11-23 18:42:50: 54245 s = 15.07 h
  steps ended rc 0 before it: 27 | other end lines: ['2026-11-23T18:42:50,834952644+08:00 end dev32_done rc 1']
  waited 15 hours
ok   every part 3 output checked is absent | 8 lines
ok   no master33.sh process; master11.sh, m_run.py formal, m_timed.py running | 
ok   script digests unchanged on 241 (tests_s11, tests_s12) | ['unchanged tests_s11', 'unchanged tests_s12']
  seed 20261006: 34313 s = 9.53 h; after arms.run end: 21750 s = 6.04 h
~~~~~~

- dev32 的正式规模运行在 01:24:00 开始；这一步在 03:38:46（dev33 第 2 部分做完时）开始等。要让这一步通过，dev32 必须在 2026-11-23 18:42:50 之前做完 formal_run、formal_check、budget、packages_after，即 formal_run 开始后 17.31 小时之内。
- 18:40:29 的轮询还没有 STOP，18:55:31 的轮询看到了（附录第 C 段）。
- 我查的 8 个第 3 部分输出都不存在（附录第 B 段）。
- 241 上的 `master33.sh` 与 `TESTS.sha256` 的摘要与本机相同；`tests_s11`、`tests_s12` 的摘要核对都通过。

## 2 提议，等你裁定

先说清楚第 3 部分另起时受什么约束（工具都不改）：

- 第 3 部分的工具都在 `S11_T`（即 `t33s`）里读写：读第 2 部分留下的 `out/release_overhead.txt` 与 `layout.json`；新建 `cohorts/formal`、`runs/formal`、`BUDGET.json`、`SIZES_dev32_formal.json`、`SIZES_dev33_formal.json`（附录第 F 段；`master33.sh:101, 107`）。读取时这些都不存在（r18 的 `t33s` 前两层列表）。所以另起时 `S11_T` 仍应是 `t33s`。
- 这些工具都不读 `STOP`、`DONE`、`PART2_DONE` 这类标记文件，`t33s/STOP` 留着不影响它们（附录第 F 段）。
- 但总控在 `set -C` 之下：`halt()` 要写的 `t33s/STOP` 已存在，再写会失败；名为 `dev32_done` 的步骤也写不进 `t33s/out/`。所以另起必须用新的脚本、新的输出目录与新的停下标记名。

**甲（我建议）：dev32 做完之后，只起第 3 部分。**

1. 新文件 `master33_part3.sh`（放在 241 上新建的 `tests_s12b/`，附自己的摘要表；`tests_s12` 不动）。内容：`master33.sh` 第 9–19 行原样；`halt/scripts/step/tool` 原样；第 100–110 行的 10 步原样（工具、参数、顺序不变）；最后写 `t33s/DONE`。只改三处：
   - 不再等待：启动时检查一次 `t11/DONE` 在、`t11/STOP` 不在、`master11.sh` 不在运行，任一不符就不跑；
   - 步骤输出写进新目录 `t33s/out_part3/`，总控日志写 `t33_part3.log`；
   - 停下标记写 `t33s/STOP_PART3`。
2. 现在起，本机新轮询 `w02`（新文件，只读，沿用 `r14` 读取）：只看 `t11` 的两个标记与 `master11.sh`；`t33s/STOP` 与 `master33.sh` 不在都不再算事件。
3. dev32 写下 DONE 后：我先取回并核对 dev32 的输出，在 241 上看磁盘余量，然后部署并启动钉住的 `master33_part3.sh`，一次。

要你定的一点：第 3 步的启动是现在就批准，还是 dev32 做完时我先停下再问。dev32 估计要到明天早上之后才做完（下面的估计）；如果到时再问，第 3 部分要等到你回复才起。

**乙：现在就部署第 3 部分，保留等待，只放宽上限。** `master33_part3.sh` 同上，但第一步仍是等待，上限改成足够长（例如 60 小时）；dev32 一写 DONE 就自动接上。比甲快，但这是一个新的远端等待循环，而且现在就要往 241 写文件。

**不提议：** 让 dev33 的正式规模运行与 dev32 同时跑。第 3 部分的 `dev32_sizes` 与容量核对要用 dev32 做完之后的字节数；我在总控里也是把第 3 部分排在 dev32 写下 DONE 之后（`master33.sh:6-7`）；两个正式规模的进程同时跑还要争 CPU 与内存，而补充 12 定了 CL308 第二波与 CL417 的训练优先。

**时间（估计，假定后两颗种子与第 1 颗一样长）：** dev32 第 2 颗种子约在 2026-11-23 20:27:48 结束，第 3 颗约在 2026-11-24 05:59:41 结束；之后还有 joint 与 formal_check、budget、packages_after，这里没有它们在正式规模上的用时。dev33 的正式规模运行是同一规模，起跑后大约还要同样长。报告 12 因此最早在 11 月 25 日以后。

## 3 我的失误

1. **15 小时上限是我定的，定短了。** 我在 `s12` 与已交付报告里找不到写下的依据；我没有按 dev32 正式规模运行的实际时长去定它。
2. **我自己的审计记录早就写着这个风险，我没有用上。** `s12\records\A01_audit_kept_found.txt`（01:07:54 写成，早于这一步开始等待）第 107 行：
   > - A failure in dev32 leaves no DONE, so master33 halts and the dev33 formal run never starts. It also never starts if its wait exceeds 15 hours. Those seeds then have none of K1-K5.

   我没有据此提醒你，也没有在 10:55 第 1 颗种子用了 9.5 小时之后算一下这一步会不会等满。
3. **16:25 我给用户的状态里写 dev33 在等 dev32 做完，并估计第 2 颗种子还要约 3 小时**，没有指出这一步的等待当天傍晚就会到上限（实际 18:42:50）。那时的轮询记录（`s12\records\POLL_20261123_162429.txt`）里总控还在、`t33s/STOP` 不在。
4. **一次检索命中了不需要看的文件。** 为找上限的依据，我对 `s12` 目录做了一次内容检索（模式含 `5400`），没有排除 `s12\records\dev32_s1\`。命中里有那里 `PROJECTION_SIGN.json` 文件中含 “5400” 字样的数值行。这些是补充 10 测试 1 在 dev32 上的替身测试运行的产物（`s12\remote\r02_fetch_dev32_s1.sh:1`），不是真值；检索在本任务目录之内，但这些行与本事无关。
5. **`s51` 在第一次运行之前改过：** 四次编辑、五处改动（第 3 部分步数 12 改 11；`r06_launch.sh` 的行号；t33.log 一段的截取方式与末行判断；一处打印）。T14 钉的是改后的摘要。

## 4 两次运行

- dev32：第 1 颗种子用了 34313 秒（9.53 小时），其中 arms.run 结束之后 21750 秒（6.04 小时）；第 2 颗种子在读取时 已跑 28882 秒，`arms.run` 已结束。原始时间标记见附录第 D 段。
- dev33：第 1、2 部分全部做完、全部通过；第 3 部分停在第一步。

## 5 只读对抗审查

（REVIEW：审查与扫描之后补上）

## 6 破坏性命令扫描（纪律第 12 条）

- 脚本 `s12\check\（SCAN_NAME：审查与扫描之后补上）`（`（SCAN_SHA：审查与扫描之后补上）`），由 `s49` 派生：窗口紧接 S49 的窗口，同时扫本次审查工作流的代理记录。输出 `s12\records\（SCAN_REC_NAME：审查与扫描之后补上）`（`（SCAN_REC：审查与扫描之后补上）`）。

~~~~~~
（SCAN_HEAD：审查与扫描之后补上）
~~~~~~

（SCAN_NOTES：审查与扫描之后补上）

## 7 我在等的

- 你对第 2 节的裁定（甲或乙；甲之下第 3 步的启动是否现在批准）。
- 裁定之前：不读 241，不再起任何轮询，不部署，不启动。dev32 自己照常跑。

## 附录：S51 原始输出

~~~~~~
## A master33.sh and what it was told to do
ok   master33.sh digest is the deployed one | 76486414889187834bb67e58e3567022ff57c38661f118626f6d9c1e19e640a4
  master33.sh:9 | set -u -C
  master33.sh:20 | mkdir "$S10_T" "$S11_T" || exit 3
  master33.sh:26 | halt() { echo "STOP $*"; echo "$*" > "$S11_T/STOP"; exit 1; }
  master33.sh:32 |   "$@" > "$out/$name.txt" 2> "$out/$name.err"
  master33.sh:36 |   [ "$rc" = 0 ] || halt "$name: rc $rc"
  master33.sh:47 | dev32_done() {
  master33.sh:49 |   for i in $(seq 1 5400); do
  master33.sh:50 |     test -e "$S12_T11/DONE" && { echo "DONE present $(date -Ins)"; return 0; }
  master33.sh:51 |     test -e "$S12_T11/STOP" && { echo "STOP present $(date -Ins)"; return 1; }
  master33.sh:52 |     if ! ps -u "$(id -un)" -o args | grep -F "tests_s11/master11.sh" | grep -v grep > /dev/null; then
  master33.sh:55 |       echo "neither DONE nor a running master"; return 1
  master33.sh:57 |     sleep 10
  master33.sh:59 |   echo "waited 15 hours"; return 1
  master33.sh:99 | step "$O" dev32_done dev32_done
  master33.sh:105 | step "$O" formal_run tool m_run.py formal
  master33.sh:112 | : > "$S11_T/DONE"
ok   wait loop: iterations x seconds of sleep | 5400 x 10 s = 54000 s = 15.00 h of sleep alone, plus a ps|grep per iteration
  part 3 steps (master33.sh:99-110): dev32_done dev32_scripts dev32_sizes capacity config_formal formal_run formal_check formal_sizes budget packages_final packages_after
ok   part 3 has 11 steps, dev32_done first | 11
  r06_launch.sh:9 | nohup setsid bash $R/tests_s12/master33.sh > $R/t33.log 2>&1 < /dev/null &
ok   TESTS.sha256 (s12) lists master33.sh with that digest | 
  s12/tests/TESTS.sha256 19fc760f0e040a2c4ff8772e812ea14714d82622f4f2797a43c2fc7a6fbea560
## B the stop as read on 241 (r18, one read-only call)
ok   r18 sent as pinned | fde151a9e461349d430cb46e53d8b3ef148eed3cdc5fafd1735b908742058505
  record SSH_r18_state_at_t33s_stop.txt 6535ddaffcb6201f81cad08d48868525e3a09636f6ff76571870c6aff6c79aa2
ok   r18 ended with rc 0 | [ssh_log] #2403 host=10.4.42.241 rc=0
  read at 2026-11-23T18:57:15,983886391+08:00
   absent t11/DONE
   absent t11/STOP
   present t33/DONE size 0 mtime 2026-11-23 03:11:29.143774509 +0800
   present t33s/PART2_DONE size 0 mtime 2026-11-23 03:38:46.216982881 +0800
   absent t33s/DONE
   present t33s/STOP size 17 mtime 2026-11-23 18:42:50.984289044 +0800
ok   t11/DONE and t11/STOP absent | 
ok   t33s/STOP says "dev32_done: rc 1" | dev32_done: rc 1
ok   server master33.sh and TESTS.sha256 digests equal the local ones | 
ok   t33.log: one start and one end of dev32_done | 
  dev32_done from 2026-11-23 03:38:46 to 2026-11-23 18:42:50: 54245 s = 15.07 h
ok   t33.log ends with "STOP dev32_done: rc 1" | 
  steps ended rc 0 before it: 27 | other end lines: ['2026-11-23T18:42:50,834952644+08:00 end dev32_done rc 1']
  -- t33s/out/dev32_done.txt size 16 mtime 2026-11-23 18:42:50.811283120 +0800 sha256 f65ce1873be03b6bcad1634b4a19b785f5726d8212c69920483a75dd4a37ced6
  waited 15 hours
  <<
  -- t33s/out/dev32_done.err size 0 mtime 2026-11-23 03:38:46.218982950 +0800 sha256 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
  <<
ok   dev32_done.txt is exactly "waited 15 hours" | 
ok   dev32_done.err is empty | 
ok   every part 3 output checked is absent | 8 lines
  t33s entries changed after 03:38:46.3 (the end of packages_middle):
     d 4096 2026-11-23_18:42:50.9842890440 
     f 16 2026-11-23_18:42:50.8112831200 out/dev32_done.txt
     f 17 2026-11-23_18:42:50.9842890440 STOP
ok   only the t33s directory itself, out/dev32_done.txt and STOP changed after part 2 | 
    1982788 2389142   63196  19 42176 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /home/thsxw/cl436_womd_reader/tests_s11/m_run.py
    2389142       1   74476   0  3620 bash /home/thsxw/cl436_womd_reader/tests_s11/master11.sh
    3739410 1982788   28882  19 7173976 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /home/thsxw/cl436_womd_reader/tests_s11/m_time
ok   no master33.sh process; master11.sh, m_run.py formal, m_timed.py running | 
ok   script digests unchanged on 241 (tests_s11, tests_s12) | ['unchanged tests_s11', 'unchanged tests_s12']
## C when the poll saw it
  POLL_20261123_184029.txt 9c135f489fb8127aa84f8c166d5289d71586b799539c849a892e3414f958f7d8 | 1, 25057 MiB, 100 % | ['absent t33s/STOP']
  POLL_20261123_185531.txt fd152faf77758f755ff6b3cd4c9062c2bb8aa58dccb2dddc9938e6e4382776d7 | 1, 25069 MiB, 92 % | ['present t33s/STOP dev32_done: rc 1']
ok   18:40:29 poll: t33s/STOP absent; 18:55:31 poll: present | 
## D dev32: where it is and how long a seed takes (marks of the formal run, read through r18)
  20261006 begin process              2026-11-23 01:24:00 hwm 16138240
  20261006 begin projection_sign.run  2026-11-23 03:30:12 hwm 3663392768
  20261006 end   projection_sign.run  2026-11-23 03:38:18 hwm 3879489536
  20261006 begin arms.run             2026-11-23 03:38:18 hwm 3879489536
  20261006 end   arms.run             2026-11-23 04:53:23 hwm 4149190656
  20261006 end   process              2026-11-23 10:55:53 hwm 10079383552
  20261007 begin process              2026-11-23 10:55:54 hwm 16240640
  20261007 begin projection_sign.run  2026-11-23 12:35:03 hwm 3656638464
  20261007 end   projection_sign.run  2026-11-23 12:40:45 hwm 3879317504
  20261007 begin arms.run             2026-11-23 12:40:45 hwm 3879317504
  20261007 end   arms.run             2026-11-23 13:34:09 hwm 4146028544
ok   seed 20261006 has process begin and end | 
  seed 20261006: 34313 s = 9.53 h; after arms.run end: 21750 s = 6.04 h
ok   seed 20261007 began and has no process end | 
  m_timed.py elapsed at the r18 read: 28882 s; seed 20261007 began 2026-11-23 10:55:54, 28881 s before the read
ok   m_timed elapsed agrees with the seed 2 begin mark within 5 s | 
  [estimate, assumes later seeds take as long as seed 20261006] seed 20261007 ends about 2026-11-23 20:27:48; seed 20261008 about 2026-11-24 05:59:41; then the joint, formal_check, budget, packages_after (no formal-scale timing for these here)
ok   dev32 formal_run started (t11.log) | 2026-11-23T01:24:00,022364015+08:00 start formal_run
  formal_run start 2026-11-23 01:24:00; seed 20261006 process begin 2026-11-23 01:24:00
  dev32 would have had to finish formal_run, formal_check, budget and packages_after by 2026-11-23 18:42:50, 17.31 h after formal_run started
  master11.sh after formal_run: step formal_check tool t_check11.py t2 formal / step budget tool t_check11.py budget / step packages_after tool t_check11.py packages / [': > "$S11_T/DONE"']
ok   dev32 has three steps after formal_run, then DONE | 
ok   s11 TESTS.sha256 lists the local master11.sh digest | a8c3d33942b877e06f582b2e7dfb4c16bd94c0e9602e419b9562b01431d9fe13
## E the risk was in my own audit record before the wait began
  A01_audit_kept_found.txt 8c3022951d9f59da03a0c398290a159ae428836dbeed432ac7dfab291afb13b5 modified 2026-11-23 01:07:54
  A01:107 | - A failure in dev32 leaves no DONE, so master33 halts and the dev33 formal run never starts. It also never starts if its wait exceeds 15 hours. Those seeds then have none of K1-K5.
ok   A01 line 107 names the 15-hour wait | 
ok   A01 written before the wait began | 01:07:54 < 2026-11-23 03:38:46
ok   16:24 poll (my last status before the stop): master33.sh running, t33s/STOP absent | 
## F what part 3 needs if it is run later (tools unchanged)
ok   m_run.py digest listed in s12 TESTS.sha256 | 48a470379021ffec
ok   m_timed.py digest listed in s12 TESTS.sha256 | 42a097e7da06a826
ok   lib11.py digest listed in s12 TESTS.sha256 | 99cb7d220121b173
ok   expect11.py digest listed in s12 TESTS.sha256 | b77780c47d67e4ad
ok   m_sizes.py digest listed in s12 TESTS.sha256 | 171e89d08458571c
ok   m_config33.py digest listed in s12 TESTS.sha256 | 060dba4c39674b10
ok   t33_check11.py digest listed in s12 TESTS.sha256 | acf83fa0672aa1cc
  t33_check11.py:18 | R, D, T, TS, H29, T32 = (env[k] for k in ('S11_R', 'S11_D', 'S11_T', 'S11_TS', 'S11_H29', 'S11_T32'))
  t33_check11.py:143 | run_root = os.path.realpath(os.path.join(root, 'runs', 'x'))
  t33_check11.py:222 | need = lib11.select(L.jload(os.path.join(T, 'layout.json'))['rows'], E.SMOKE_SCENES if name == 'smoke' else None)
  t33_check11.py:231 | rec = L.jload(os.path.join(rdir, 'RUN.json'))
  t33_check11.py:265 | rec = L.jload(os.path.join(T, 'runs', 'formal', 'RUN.json'))['steps']
  t33_check11.py:269 | with open(os.path.join(T, 'out', 'release_overhead.txt'), encoding='utf-8') as f:
  t33_check11.py:271 | chk.same(rel['scenes'], L.jload(os.path.join(T, 'layout.json'))['prenative'], 'release document at formal scale')
  t33_check11.py:274 | with open(os.path.join(T, 'BUDGET.json'), 'x', encoding='utf-8') as f:
  t33_check11.py:286 | os.makedirs(out_dir)
  t33_check11.py:298 | with open(os.path.join(out_dir, '%s.json' % name), 'x', encoding='utf-8') as f:
  t33_check11.py:300 | with open(os.path.join(out_dir, '%s.stderr.txt' % name), 'x', encoding='utf-8') as f:
  m_config33.py:13 | D, T, SRC, D32 = (os.environ[k] for k in ('S11_D', 'S11_T', 'S12_T11', 'S12_D32'))
  m_config33.py:23 | os.makedirs(dst)
  m_config33.py:24 | with open(os.path.join(dst, 'config.json'), 'x', encoding='utf-8') as f:
  m_config33.py:26 | layout = os.path.join(T, 'layout.json')
  m_config33.py:28 | with open(os.path.join(SRC, 'layout.json'), 'rb') as a, open(layout, 'xb') as b:
  m_sizes.py:42 | with open(dst, 'x', encoding='utf-8') as f:
  m_run.py:17 | D, T, TS = (os.environ[k] for k in ('S11_D', 'S11_T', 'S11_TS'))
  m_run.py:21 | os.makedirs(rdir)
  m_run.py:36 | with open(os.path.join(rdir, 'stdout_%s.txt' % step), 'xb') as so, open(os.path.join(rdir, 'stderr_%s.txt' % step),
  m_run.py:37 | 'xb') as se:
  m_run.py:66 | with open(os.path.join(rdir, 'RUN.json'), 'x', encoding='utf-8') as f:
  m_timed.py:14 | out = open(marks_path, 'x', encoding='utf-8', buffering=1)
  lines naming a STOP, DONE or PART2_DONE file: []
ok   no part 3 tool reads a STOP, DONE or PART2_DONE marker file | 
ok   master33.sh cannot be launched again as it is: mkdir of t33 and t33s exits 3 | 
ok   a step named dev32_done cannot write again into t33s/out (set -C, file exists) | 
## facts for the stop report: compared 37, failed 0
~~~~~~
