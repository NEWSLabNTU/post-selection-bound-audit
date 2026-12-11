# CL436 补充 12：dev33 等 dev32 等满 15 小时，停下

写前读钟：2026-11-23 19:35（UTC+08:00）。收件：审查方。依据：补充 12（`11d9edac276f43c0f18dae82403972d48871e14243fff5bf3adbf7e98ff6a54e`）第 7 节“写出之后的任何失败：保存原始输出，停下报告”；核对纪律 v3 第 1、9、11、12 条；说明 02 r2 C 节（涉及远端状态与一次性步骤，不自行处理）；CL567 第 4 节（工作流可用，结论由保存的脚本重新推出并附范围记录）。相对路径以 `cl436_womd_reader_implementation\` 为根。本文件由 `s12\check\s58_assemble_t33s_stop_r2.py` 从 `s12\src\STOP_BODY_12_T33S_r2.md` 组装；第一版正文只用来出过审查用的预览，没有发出（第 5 节）。

## 结论

- **停在哪里。** 241 上 dev33 的总控 `master33.sh` 第 3 部分第一步 `dev32_done` 以 rc 1 结束，写下 `t33s/STOP`（内容 “dev32_done: rc 1”），总控退出。这一步的全部输出是一行 “waited 15 hours”。
- **原因是我定的等待上限。** 我写总控时给这一步定了 5400 次、每次睡 10 秒的上限（`s12\remote\master33.sh:49, 57, 59`），即 15 小时。dev32 的正式规模运行比这长得多：第 1 颗种子就用了 9.5 小时，到上限时第 2 颗种子还在跑，第 3 颗种子与 joint 都没开始。dev32 没有 STOP，也没有 DONE，18:57 读取时照常在跑。
- **dev33 的核对没有失败过。** 第 1、2 部分 27 步都是 rc 0；两边测试脚本的摘要在 241 上都没变。第 3 部分只做了这一步：在 `t33s` 的前两层里，第 2 部分结束之后变过的只有 `out/dev32_done.txt`、`out/dev32_done.err`、`STOP`、第 2 部分自己的结束标记 `PART2_DONE`，以及 `t33s` 与 `out` 两个目录的修改时间（S57 第 B 段）。
- **受影响的。** 第 3 部分其余 10 步都没跑：dev32 的字节数、容量核对、dev33 在正式规模上的那一次 S1 状态与峰值确认、BUDGET。总控不能原样再起（第 20 行的 `mkdir` 会以 3 退出）。报告 12 要等 dev32 做完、再等第 3 部分另起之后做完。
- **停下之后我做的，全部列在这里：** 一次只读读取 241（`r18`，发前钉在 T13）；写核对 `s51`，第一次运行前改过，跑一次（钉在 T14，比了 37 项，失败 0 项；其中一项按字面是错的，见第 1 节）；在本机做了几次检索（第 3 节第 4 条，S57 第 J 段）；写第一版正文，用 `s52` 出预览；一次只读对抗审查（第 5 节）；复核 `s57` 跑一次（钉在 T16，比了 32 项，失败 1 项，失败的一项见第 2 节）；破坏性命令扫描（第 6 节）；写我自己的记忆笔记。没有重跑任何东西，没有改任何已运行的脚本或已交付的文件，没有向 241 写任何东西。
- **现在没有任何东西在看 dev32。** 本机 15 分钟一次的轮询 `w01` 在 18:55:31 读到 `t33s/STOP` 后结束了：19:30 本机进程表里已没有它（S57 第 K 段）。它不能原样再起：再起后第一次读取（15 分钟之后）会因 `t33s/STOP` 再报同一事件（`w01_poll_241.py:37-38`）；加上 `--seen t33s/STOP`，又会因 `master33.sh` 不在、没有 `t33s/DONE` 而报事件（第 39-41 行；S57 第 C 段）。在你裁定之前，dev32 若写下 STOP 或 DONE，都没有人看到；裁定要多久，报告 12 就再晚多久。
- **要你裁定的：** 第 2 节，第 3 部分怎样另起、何时起，以及现在能不能先起只读轮询。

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
- 18:40:29 的轮询还没有 STOP，18:55:31 的轮询看到了（附录 S51 第 C 段）。
- r18 按名字查的 8 个第 3 部分输出都不存在；`t33s` 前两层的列表里也没有别的第 3 部分输出（S57 第 B 段）。`t33`（`S10_T`）这次没有查；第 3 部分里用到它的只有 `packages_final`，那一步没有跑。
- 241 上的 `master33.sh` 与 `TESTS.sha256` 的摘要与本机相同；`tests_s11`、`tests_s12` 各自对照 241 上自己的摘要表都通过。241 上 `tests_s11` 的摘要表是否与本机相同，这次没有读；上面 “formal_run 之后还有三步” 取自本机的 `s11\remote\master11.sh`。
- **S51 有一项按字面是错的。** “only the t33s directory itself, out/dev32_done.txt and STOP changed after part 2” 用的切点是 03:38:46.3，并标作 packages_middle 的结束；实际第 2 部分在 03:38:46.2156 结束，dev32_done 在 03:38:46.2198 开始，这 80 多毫秒里变过的 `out/dev32_done.err`、`out` 与 `PART2_DONE` 因此没算进去。S57 第 B 段用 t33.log 里的结束时刻重算，结论在上面 “核对没有失败过” 那一条。S51 没有重跑。另外 S51 有三项只是脚本文本的复述，不会失败：等待上限的算式、“总控不能原样再起”、“名为 dev32_done 的步骤写不进去”；它们成立要靠 r18 里 `t33`、`t33s`、`out/dev32_done.txt` 都在，这一点 r18 有。

## 2 提议，等你裁定

先说清楚另起第 3 部分时受什么约束（S57 第 A、B 段；工具都不改）：

- **在哪里读写。** 第 3 部分跑的 9 个工具文件（摘要都与 241 上部署的相同）新建的东西都在 `t33s` 下：`cohorts/formal`、`runs/formal`、`BUDGET.json`、`SIZES_dev32_formal.json`、`SIZES_dev33_formal.json`，都用独占方式新建，读取时都不存在。它们读 `t33s` 里第 2 部分留下的 `out/release_overhead.txt`、`layout.json`、`t1/rehearsal.time`；也读 `t33s` 之外的 `t11`（formal 的 cohort 配置与 dev32 的运行目录）、`tests_s11`（`dev32_scripts`）、`/proc` 与 `statvfs`（`capacity`）。`packages_final` 跑的 `t33_check.py` 的 `c_packages` 只读三个包与它们的摘要表，不新建文件。所以另起时 `S11_T` 仍须是 `t33s`。
- **标记文件。** S57 在 11 个文件（9 个工具文件加它们直接导入的 `standin/dev_spine.py`、`womdr/hooks.py`）里找 STOP、DONE、PART2_DONE 这几个词，命中 6 行：

~~~~~~
  word t33_check.py:146 | done = put('joint/DONE', b'done 2000-01-01T00:00:00+08:00\n')
  word t33_check.py:169 | 'DONE of another form': edit(put('joint/DONE', b'done\n')),
  word t33_check.py:499 | 'joint_done': os.path.exists(os.path.join(rr, 'joint', 'DONE'))}
  word tlib.py:7 | joint/DONE                         the time string
  word tlib.py:326 | if rel == 'joint/DONE':
  word standin/dev_spine.py:57 | stop = os.path.join(run, 'run', 'STOP.json')
~~~~~~

  S57 的这一项 “这 11 个文件里没有一行点名 STOP、DONE 或 PART2_DONE 文件” 因此失败：“FAIL no line names a STOP, DONE or PART2_DONE file in these 11 files | 6 lines with the word”。失败的原因是我把判定写得太宽：这 6 行点名的是读取器在运行根里写的 `joint/DONE` 与 `run/STOP.json`，不是总控的标记。6 行里没有一行提到 `t33s` 的 `STOP`、`DONE` 或 `PART2_DONE`；这是我读这 6 行原文得出的，没有另跑核对。按纪律第 1 条，S57 不改、不重跑。这 11 个文件再往下导入的模块没有找。
- **哪些必须换新。** 新的总控脚本：`master33.sh:20` 的 `mkdir` 会以 3 退出。新的停下标记名：`set -C` 之下 `t33s/STOP` 已存在，`halt()` 再写会失败。新的输出目录不是 `set -C` 逼的（剩下 10 步的输出名在 `t33s/out` 里都不存在），而是纪律第 9 条：“失败后要重来，就用新的目录名，旧的原样留着”。

**甲（我建议）：先只在本机写好、演练好、交你审，dev32 做完之后再起第 3 部分。**

裁定之后，先只做本机的事，不碰 241：

1. 写 `master33_part3.sh` 与它的启动脚本。与 `master33.sh` 的全部不同：
   - 保留：第 9–19 行；`scripts/step/tool`；`dev32_scripts()`（第 61 行）；`cd "$S10_D"`（第 22 行）；开头的时间行与 `nvidia-smi`（第 23–24 行）；第 100–110 行的 10 步（含第 103 行的 `nvidia-smi`）；第 111 行的结束行。
   - 去掉：第 20–21 行的 `mkdir`；第 47–60 行与第 99 行的等待。
   - 改：`O=$S11_T/out_part3`，`mkdir "$O" || exit 3`（不加 `-p`，已存在就不跑）；`halt()` 写 `t33s/STOP_PART3`；做完写 `t33s/DONE_PART3`（不写 `t33s/DONE`，免得与旧的 `t33s/STOP` 并存而说不清）；`scripts()` 另核新目录 `tests_s12b` 的摘要表，表里有 `master33_part3.sh` 与启动脚本；启动时检查一次 `t11/DONE` 在、`t11/STOP` 不在、`master11.sh` 不在运行，任一不符就不跑。
   - 启动脚本仿 `r06`：先 `nvidia-smi`；`t33_part3.log`、`t33s/out_part3`、`STOP_PART3`、`DONE_PART3` 与上面 5 个第 3 部分输出都不存在才起；两张摘要表都核过才起；看 `/mnt/evo` 与 `/home` 的余量；总控本身用 `nice -n 19 ionice -c2 -n7` 起（这次 `master33.sh` 以 NI 0 跑了 15 小时，见第 3 节第 8 条）。
2. 在本机用替身工具把总控与启动脚本完整跑通一次（纪律第 11 条），记录放进 `s12\records\`。
3. 写 `w02`（只读，沿用 `r14` 的一次性读取）：事件是 `t11/DONE`、`t11/STOP`、`master11.sh` 不在又没有 `t11/DONE`（隔 60 秒再读一次仍如此才报；`r14` 先读标记后读进程表，两次读之间写下 DONE 会被误报）、连续三次读不到、窗口用完（报出来并停下）。间隔 900 秒，96 次（24 小时）。先对已存的 POLL 记录做自检，钉住再起。它看不出 dev32 卡住不动。
4. 写第 3 部分起跑之后用的只读读取与轮询：看 `STOP_PART3`、`DONE_PART3`、`t33_part3.log`、`out_part3` 与 `master33_part3.sh` 进程。
5. 把这些脚本的 SHA、演练记录与自检输出交给你审。

之后三件，各自等你批准：(a) 起 `w02`；(b) dev32 写下 DONE 后，取回并用保存的脚本核对它的输出（取哪些、用哪个脚本，随第 5 步一起交你审）；(c) 核对通过后部署并启动 `master33_part3.sh`，一次。

**要你定的：** 选甲还是乙；选甲的话，第 1–5 步（只在本机）是否现在就做；`w02` 能否在自检与钉住之后就起，还是也等第 5 步交审之后。只要 `w02` 不起，dev32 的 STOP 或 DONE 就没有人看到。

**乙：现在就部署第 3 部分，保留等待，只放宽上限。** 总控同上，但第一步仍是等待，上限放长。代价：这是一个新的远端等待循环，与 `w01` 所代替的那条要求（远端只做一次性读取，等待放在本机）相反，要你明确收回那条要求才能选；新的上限同样没有依据；第 3 部分会在没有人先核对 dev32 输出的情况下自己起（`capacity` 一步仍会核磁盘与内存）；纪律第 11 条照样适用，部署前要你审过 SHA、要先演练。我不建议。

**不提议：** 让 dev33 的正式规模运行与 dev32 同时跑。`dev32_sizes` 要用 dev32 做完之后的运行目录；`capacity` 量的是当时的空闲内存与磁盘，dev32 同时在跑会让它失真；我在总控里也是把第 3 部分排在 dev32 写下 DONE 之后（`master33.sh:6-7`）；补充 12 定了 CL308 第二波与 CL417 的训练优先。

**时间（估计）：** 按 arms.run 之后的用时算，dev32 第 2 颗种子约在 2026-11-23 19:36:39 结束，第 3 颗约在 2026-11-24 05:08:32；按整颗种子算，约在 2026-11-23 20:27:48 与 2026-11-24 05:59:41。 第 2 颗种子已测的两段都比第 1 颗短（S57 第 D 段），哪一种算法更准，现在说不定。第 3 颗之后还有 joint 与 formal_check、budget、packages_after，这里没有它们在正式规模上的用时。dev33 的正式规模运行用的是同一个 cohort（`m_config33.py` 读 t11 的 cohort 配置），也是三颗种子加 joint，没有它自己的用时；按第 1 颗的用时估，起跑之后还要一天以上。报告 12 因此估计不早于 11 月 25 日。

## 3 我的失误

1. **15 小时上限是我定的，定短了。** 我没有按 dev32 正式规模运行的实际时长去定它。为找当时的依据，我查了 `s12`（第 4 条）、实现根目录顶层的已交付报告（`*.md`；命中两行，都是时间戳里的数字）、我自己的记忆笔记与本会话记录，都没有找到；会话记录里只命中总控本身的那几行。这几次检索的命令都列在 S57 第 J 段；会话记录那一次的命中行格式不同，S57 没有数出它的行数（显示为 0）。
2. **我自己的审计记录早就写着这个风险，我没有用上。** `s12\records\A01_audit_kept_found.txt`（01:07:54 写成，早于这一步开始等待）第 107 行：
   > - A failure in dev32 leaves no DONE, so master33 halts and the dev33 formal run never starts. It also never starts if its wait exceeds 15 hours. Those seeds then have none of K1-K5.

   我没有据此提醒你，也没有在 10:55 第 1 颗种子用了 9.5 小时之后算一下这一步会不会等满。
3. **16:25 我给用户的状态里写 dev33 在等 dev32 做完，并估计第 2 颗种子还要约 3 小时**，没有指出这一步的等待当天傍晚就会到上限（实际 18:42:50）。那时的轮询记录（`s12\records\POLL_20261123_162429.txt`）里总控还在、`t33s/STOP` 不在。“约 3 小时” 是按 arms.run 之后的用时算的；按整颗种子算是约 4 小时（S57 第 D 段）。
4. **一次检索命中了不需要看的文件。** 为找上限的依据，我对 `s12` 目录做了一次内容检索，没有排除 `s12\records\dev32_s1\`。检索与命中（只列文件与行数，不列内容；输出只在本会话记录里）：

~~~~~~
10:57:28 Grep pattern='waited 15|5400|15 hours|15 小时|十五小时|15 h' path='D:\\Codex\\2026-10-23\\task-5\\cl436_womd_reader_implementation\\s12' glob='!records/POLL_*' mode='content' | hit lines 111 in 27 files
         1  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\A01_audit_kept_found.txt
         1  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\SSH_r05_precheck.txt
         1  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\SSH_r09_state_at_stop.txt
         1  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\SSH_r18_state_at_t33s_stop.txt
         2  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\base160\run\joint\PROJECTION_SIGN.json
         3  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\base160\run\seed\20261006\PROJECTION_SIGN.json
        11  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\base160\run\seed\20261007\PROJECTION_SIGN.json
         2  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\base160\run\seed\20261008\PROJECTION_SIGN.json
         2  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\dev32_4\run\joint\PROJECTION_SIGN.json
         3  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\dev32_4\run\seed\20261006\PROJECTION_SIGN.json
        11  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\dev32_4\run\seed\20261007\PROJECTION_SIGN.json
         2  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\dev32_4\run\seed\20261008\PROJECTION_SIGN.json
         5  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\large600\run\joint\PROJECTION_SIGN.json
         8  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\large600\run\seed\20261006\PROJECTION_SIGN.json
         3  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\large600\run\seed\20261007\PROJECTION_SIGN.json
         5  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\large600\run\seed\20261008\PROJECTION_SIGN.json
         2  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\one110\run\joint\PROJECTION_SIGN.json
         1  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\one110\run\seed\20261006\PROJECTION_SIGN.json
        11  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\one110\run\seed\20261008\PROJECTION_SIGN.json
         3  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\two110\run\joint\PROJECTION_SIGN.json
         5  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\two110\run\seed\20261006\PROJECTION_SIGN.json
        11  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\two110\run\seed\20261008\PROJECTION_SIGN.json
         1  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\zero110\run\seed\20261006\PROJECTION_SIGN.json
         4  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\zero110\run\seed\20261008\PROJECTION_SIGN.json
         2  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\remote\master33.sh
         9  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\remote\r04_deploy.sh
         1  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\stage\dev33\receipts_real\cl211\final_aggregate.json
~~~~~~

   `dev32_s1` 下的命中都是 `PROJECTION_SIGN.json` 里含 “5400” 字样的数值行。这些文件是补充 10 测试 1 在 dev32 上的替身测试运行的产物（`s12\remote\r02_fetch_dev32_s1.sh:1`），由 `s12\check\f01_unpack.py` 从那次读取的日志解到这里（S57 第 G 段），不是真值。检索在本任务目录之内，但这些行与本事无关。
5. **脚本第一次运行之前改过：** `s51` 四次编辑、五处改动（第 3 部分步数 12 改 11；`r06_launch.sh` 的行号；t33.log 一段的截取方式与末行判断；一处打印），T14 钉的是改后的摘要。`s56` 由 `s49` 用 `sed` 派生时把说明文字的收尾引号换掉了、留下一行旧说明，改了两处；又两次补了已交付与已钉住文件的表；T17 钉的是改后的摘要。`s54` 的说明文字里留了两行 usage，没有改。
6. **S51 的切点错了**（第 1 节最后一条）：一项按字面是错的，却通过了。
7. **S51 只找了 7 个文件，判定式也不一致**（斜杠只认在 STOP 前，不认在 DONE 前）；S57 补到 11 个文件，但我又把判定写得太宽，那一项失败（第 2 节）。
8. **`master33.sh` 以 NI 0 跑了 15 小时。** `r06` 启动总控时没有加 `nice`/`ionice`，只有 `tool()` 里的工具是 `nice -n 19 ionice -c2 -n7`（S57 第 E 段）。等待那一步每 10 秒做一次 `ps | grep`，占用很小，但与补充 12 “CPU，`nice -n 19 ionice -c2 -n7`” 不合。dev32 的 `master11.sh` 是同样的做法，也以 NI 0 在跑。
9. **第一版正文（只出过预览）里有几处错，审查查出、这一版已改：** 说 `w01` 原样再起会 “立刻” 报，并引错了行；说 “w01 结束了” 却没有给依据；说第 3 部分的工具 “都在 t33s 里读写”、“都不读标记文件”，比查过的多；甲的总控漏了 `dev32_scripts()`、输出目录的建立、新总控自身的摘要核对，`halt` 既说原样又说改标记名；还请你 “现在就批准” 启动一个还没写出来的脚本，这与纪律第 11 条不合；乙没有说它与 “不再用远端等待循环” 相反；“结论” 里只说做了两件事。

## 4 两次运行

- dev32：第 1 颗种子用了 34313 秒（9.53 小时），其中 arms.run 结束之后 21750 秒（6.04 小时）；第 2 颗种子在 18:57 读取时 已跑 28882 秒，`arms.run` 已结束。原始时间标记见附录 S51 第 D 段。
- dev33：第 1、2 部分全部做完、全部通过；第 3 部分停在第一步。

## 5 只读对抗审查

- 工作流 `wf_c7fecdc5-f54`：三名只读审查者（事实、提议、纪律），各配一名反驳核验者；只准用 Read 与 Grep，只准开点名的 30 个文件；每个提示原样带核对纪律第 13 条。审查的对象是用第一版正文 `s12\src\STOP_BODY_12_T33S.md`（`3412365b686c4016019682fb0e184bd607efdbd684c5f849747603f5e31dd3c9`）经 `s12\check\s52_assemble_t33s_stop.py`（`e98144fd62f80044d1cffd7fe7ba338d86fc20c0382df71db61ea1f869571f4d`）组装出的预览 `s12\records\PREVIEW_STOP_T33S_r1.md`（`e9da59145d36a5fe5c1e1bc024a3daf0ca81150299b4014dea812c96c26d9c7e`；组装输出 `s12\records\B18_preview_t33s_stop.txt`，`1c62db04a47db4c0800bb3250cadada452070b8efd9306849715a04578d292eb`）。审查用的三个脚本与预览在运行前钉在 T15。
- 范围（`s12\check\s53_workflow_scope.py`）：## workflow scope: agent records 6, calls compared 164, outside 0
- 证据逐字（`s12\check\s54_review_evidence.py`）：## evidence items by class {'MATCH': 386, 'NO_MATCH': 6}。不符的 6 条里，5 条引的是轮询记录：`POLL_20261123_185531.txt` 的行尾是 CR CR LF，`s54` 按文本方式读，行号与审查者看到的不同（S57 第 F 段）；另两个轮询记录是同一个 `w01` 写的，我推断是同一原因，没有另查。1 条引预览时去掉了加粗记号。6 条里有 2 条在提示里。
- 记录（`s12\check\s55_review_record.py`，输出 `399e1638404ff94504d0b81f125df3ffb466ca0dddd59a460fd1243debf774cb`）：

~~~~~~
A05_review_facts.txt 6107031b3196009edb966d84f9c53453a00fa620ca55434097b0a37f6d230b74 33375 {'overstated': 4, 'wrong': 1, 'inconsistent': 1, 'note': 5} {'confirmed': 5, 'partly': 1}
A05_review_proposal.txt 929b496daf1eb8f75faaa96dd38776cf59a9f96a3762fd5ad59a1f4572c526b9 42142 {'unsafe': 2, 'missing': 6, 'inconsistent': 1, 'overstated': 2, 'note': 3} {'confirmed': 7, 'partly': 4}
A05_review_discipline.txt 029e01519adada59de6ad651a1cceb57c8b9b32a5bc283209d5c903618e190be 45753 {'unsafe': 4, 'overstated': 3, 'inconsistent': 1, 'missing': 3, 'note': 1} {'partly': 4, 'confirmed': 7}
~~~~~~

- 采用：全部非提示的发现，用核验者改正后的说法（核验者部分驳回的部分不用）；提示 9 条全部采用。`facts04`、`facts05`、`discipline02` 各有引文不符（上面的原因），它们的结论另由 S57 第 C、J、K 段重新推出。
- 重新推出：`s12\check\s57_review_rederive.py`（`6ecb7313e150c661e1d0a435ab6efcc7bb93bf4be35136b82961b4eb0ac0b6ee`，钉在 T16），输出 `s12\records\S57_review_rederive.txt`（`ec2f6503cec331be145446784214a699b9a58a8e3e9f7ef5e318b1f16c8017b1`）：## review re-derivation: compared 32, failed 1。失败的一项见第 2 节。

## 6 破坏性命令扫描（纪律第 12 条）

- 脚本 `s12\check\s56_scan_commands.py`（`380c44e43fd64929ff0d34d76321c89ca85631f46d4b7ce97007e2379a53b604`，钉在 T17），由 `s49` 派生：窗口紧接 S49 的窗口，同时扫本次审查工作流的代理记录。输出 `s12\records\S56_scan_t33s_stop.txt`（`d0d121550689fb051994d97cac6474bf32cebd40c0d9cff0081224075750c436`）。

~~~~~~
window (UTC) 2026-11-23T04:53:56.848Z to 2026-11-23T11:34:48.295Z | distinct tool calls 265
by record {'main': 101, 'agent': 164}
compared 77 | different 0
## counts {"1:REDIRECT": 10, "2:REDIRECT": 7, "3:changed_or_failed_or_pending": 17, "3:created": 10, "5:remote": 1}
~~~~~~

- 命令里的 `rm`、`rmdir`、`del`、`mv`、`kill`、覆盖写：0 处。
- 命令里的重定向 10 处（时间为 UTC+08:00）：6 处是 `set -C` 之下新建的钉住记录（12:53:56 的 T12 是 S49 自己的，窗口与 S49 相接、重叠这一条；T13 连同 r18 的两个输出文件、T14、T15、T16、T17）；2 处是 `set -C` 之下用 `sed` 新建脚本（19:07:17 的 `s54`、`s55`，19:08:47 的 `s56`）；2 处是向我自己的记忆笔记追加（16:25:20、19:09:30）。
- 写文件工具对已有文件的改写 17 处：我的记忆笔记与索引 2 处（12:56，更正 02 之后）；`s51` 4 处、第一版正文 2 处、`s56` 4 处、第二版正文 4 处、`s58` 1 处，都在各自第一次被运行或使用之前。新建文件 10 处。
- 脚本正文里的命中 7 处：`master33.sh` 5 处与 `r06_launch.sh` 1 处都是早先在 241 上跑过的写法（`set -C` 之下），这个窗口里没有在 241 上运行；`run_check.sh` 1 处是 `set -C` 之下的输出。
- 发往 241 的调用 1 次（r18，只读）。`w01` 在 18:55 之前每 15 分钟一次的只读读取由它自己发出，不在命令表里。工作流 1 次（第 5 节的审查）。
- 被标为失败或含回溯的调用 2 次：19:30:14 是 `s57` 那一次（rc 1，失败的一项见第 2 节）；18:59:12 那一次只是打印 `s49` 的源码，源码里有 “Traceback (most recent call last)” 这串字，扫描把它当成了回溯。
- 已交付与已钉住的文件重算 77 个，不同 0 个。对已交付文件的写入：0 处。

## 7 我在等的

- 你对第 2 节的裁定。
- 裁定之前：不读 241，不起任何轮询，不部署，不启动，也不写甲的那些脚本。dev32 应当照常跑（这是按 18:57 读取的预期，之后没有再看）。

## 附录 A：S51 原始输出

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

## 附录 B：S57 原始输出

~~~~~~
## A part-3 tools: the nine files 241 runs or imports from tests_s12, and two package modules they import
ok   t33_check.py equals the deployed digest | b7198f286d0ec205
ok   t33_check11.py equals the deployed digest | acf83fa0672aa1cc
ok   m_config33.py equals the deployed digest | 060dba4c39674b10
ok   m_sizes.py equals the deployed digest | 171e89d08458571c
ok   tlib.py equals the deployed digest | e7628ed596008748
ok   m_run.py equals the deployed digest | 48a470379021ffec
ok   m_timed.py equals the deployed digest | 42a097e7da06a826
ok   lib11.py equals the deployed digest | 99cb7d220121b173
ok   expect11.py equals the deployed digest | b77780c47d67e4ad
  word t33_check.py:146 | done = put('joint/DONE', b'done 2000-01-01T00:00:00+08:00\n')
  word t33_check.py:169 | 'DONE of another form': edit(put('joint/DONE', b'done\n')),
  word t33_check.py:499 | 'joint_done': os.path.exists(os.path.join(rr, 'joint', 'DONE'))}
  word tlib.py:7 | joint/DONE                         the time string
  word tlib.py:326 | if rel == 'joint/DONE':
  word standin/dev_spine.py:57 | stop = os.path.join(run, 'run', 'STOP.json')
  files searched: 11 (t33_check.py, t33_check11.py, m_config33.py, m_sizes.py, tlib.py, m_run.py, m_timed.py, lib11.py, expect11.py, standin/dev_spine.py, womdr/hooks.py); not searched: other modules those import
FAIL no line names a STOP, DONE or PART2_DONE file in these 11 files | 6 lines with the word
  where part 3 reads and writes (lines naming T, SRC, S12_T11, /proc, statvfs, makedirs or an exclusive open):
    t33_check11.py:21 | REH = os.path.join(T, 't1', 'rehearsal_real')
    t33_check11.py:82 | def time_file():
    t33_check11.py:84 | with open(os.path.join(T, 't1', 'rehearsal.time'), encoding='utf-8') as f:
    t33_check11.py:94 | t = time_file()
    t33_check11.py:142 | root = os.path.join(T, 'pretest_release')
    t33_check11.py:143 | run_root = os.path.realpath(os.path.join(root, 'runs', 'x'))
    t33_check11.py:151 | loc = {'standin-scene': {'path': os.path.join(T, 'no_such_source', 'a.pkl'), 'sha256': '0' * 64,
    t33_check11.py:153 | ann = {'path': os.path.join(T, 'no_such_source', 'labels.tfrecord'), 'sha256': '0' * 64, 'proto_dir': root,
    t33_check11.py:206 | with open('/proc/meminfo', encoding='ascii') as f:
    t33_check11.py:212 | st = os.statvfs(p)
    t33_check11.py:222 | need = lib11.select(L.jload(os.path.join(T, 'layout.json'))['rows'], E.SMOKE_SCENES if name == 'smoke' else None)
    t33_check11.py:223 | cfg = L.jload(os.path.join(T, 'cohorts', name, 'config.json'))
    t33_check11.py:230 | rdir = os.path.join(T, 'runs', name)
    t33_check11.py:265 | rec = L.jload(os.path.join(T, 'runs', 'formal', 'RUN.json'))['steps']
    t33_check11.py:269 | with open(os.path.join(T, 'out', 'release_overhead.txt'), encoding='utf-8') as f:
    t33_check11.py:271 | chk.same(rel['scenes'], L.jload(os.path.join(T, 'layout.json'))['prenative'], 'release document at formal scale')
    t33_check11.py:272 | out = lib11.budget([peak(str(s)) for s in L.SEEDS], peak('joint'), time_file()['peak'], rel['peak_increase'])
    t33_check11.py:274 | with open(os.path.join(T, 'BUDGET.json'), 'x', encoding='utf-8') as f:
    t33_check11.py:284 | cfg = os.path.join(T, 'cohorts', 'smoke', 'config.json')
    t33_check11.py:285 | out_dir = os.path.join(T, 't3')
    t33_check11.py:286 | os.makedirs(out_dir)
    t33_check11.py:298 | with open(os.path.join(out_dir, '%s.json' % name), 'x', encoding='utf-8') as f:
    t33_check11.py:300 | with open(os.path.join(out_dir, '%s.stderr.txt' % name), 'x', encoding='utf-8') as f:
    m_config33.py:13 | D, T, SRC, D32 = (os.environ[k] for k in ('S11_D', 'S11_T', 'S12_T11', 'S12_D32'))
    m_config33.py:15 | src = os.path.join(SRC, 'cohorts', name, 'config.json')
    m_config33.py:22 | dst = os.path.join(T, 'cohorts', name)
    m_config33.py:23 | os.makedirs(dst)
    m_config33.py:24 | with open(os.path.join(dst, 'config.json'), 'x', encoding='utf-8') as f:
    m_config33.py:26 | layout = os.path.join(T, 'layout.json')
    m_config33.py:28 | with open(os.path.join(SRC, 'layout.json'), 'rb') as a, open(layout, 'xb') as b:
    m_sizes.py:42 | with open(dst, 'x', encoding='utf-8') as f:
    m_run.py:19 | cfg = os.path.join(T, 'cohorts', name, 'config.json')
    m_run.py:20 | rdir = os.path.join(T, 'runs', name)
    m_run.py:21 | os.makedirs(rdir)
    m_run.py:36 | with open(os.path.join(rdir, 'stdout_%s.txt' % step), 'xb') as so, open(os.path.join(rdir, 'stderr_%s.txt' % step),
    m_run.py:37 | 'xb') as se:
    m_run.py:44 | with open('/proc/%d/status' % p.pid, encoding='ascii', errors='replace') as f:
    m_run.py:66 | with open(os.path.join(rdir, 'RUN.json'), 'x', encoding='utf-8') as f:
ok   budget reads t33s/t1/rehearsal.time (t33_check11.py:84, called at 272) | 
  t33_check.py c_packages, lines 71-91:
    71 | def c_packages():
    72 |     chk = L.Check('packages')
    73 |     for code, name in ((D29, 'dev29'), (D32, 'dev32'), (D, 'dev33')):
    74 |         with open(os.path.join(TS, '%s.tar.sha256' % name), encoding='utf-8') as f:
    75 |             lines = [x for x in f.read().split('\n') if x.strip()]
    76 |         chk.ok(lines[0].endswith('  %s.tar' % name) and L.sha_file(os.path.join(code, 'code.tar')) == lines[0][:64],
    77 |                '%s | tar digest' % name)
    78 |         want = {x[66:]: x[:64] for x in lines[1:]}
    79 |         bad = [k for k, h in want.items()
    80 |                if not os.path.isfile(os.path.join(code, k)) or L.sha_file(os.path.join(code, k)) != h]
    81 |         chk.ok(not bad, '%s | members compared %d, different 0' % (name, len(want)), bad or '')
    82 |         extra = []
    83 |         for d, _, files in os.walk(code):
    84 |             for f in files:
    85 |                 rel = os.path.relpath(os.path.join(d, f), code).replace(os.sep, '/')
    86 |                 if rel not in want and f.endswith(('.py', '.md', '.json', '.pyc')):
    87 |                     extra.append(rel)
    88 |         chk.ok(not extra, '%s | code files outside the digest list 0' % name, extra or '')
    89 |     chk.finish()
    90 | 
    91 | 
ok   t33_check.py c_packages opens files for reading only, creates nothing | 
  master33.sh:109 | step "$O" packages_final tool t33_check.py packages
  master33.sh:13 | export S10_R=$R S10_D=$R/dev_33 S10_D29=$R/dev_29 S10_T=$R/t33 S10_HO=$R/harness_33 S10_H29=$R/harness_29 S10_TS=$TS
## B what changed in t33s (top two levels) after part 2 ended
  part 2 ended (end packages_middle) 2026-11-23T03:38:46,215601819+08:00; dev32_done started 2026-11-23T03:38:46,219821929+08:00; cut-off used here 2026-11-23_03:38:46.215601
  S51 used the cut-off 2026-11-23_03:38:46.3: True
     d 4096 2026-11-23_18:42:50.9842890440 
     d 4096 2026-11-23_03:38:46.2189829500 out
     f 0 2026-11-23_03:38:46.2189829500 out/dev32_done.err
     f 16 2026-11-23_18:42:50.8112831200 out/dev32_done.txt
     f 0 2026-11-23_03:38:46.2169828810 PART2_DONE
     f 17 2026-11-23_18:42:50.9842890440 STOP
ok   after part 2 ended: t33s and out (directories), out/dev32_done.txt, out/dev32_done.err, STOP, PART2_DONE | ['.', 'PART2_DONE', 'STOP', 'out', 'out/dev32_done.err', 'out/dev32_done.txt']
ok   PART2_DONE is master33.sh:96, out is created at master33.sh:21 | 
  named absent by r18: ['t33s/out/dev32_scripts.txt', 't33s/out/dev32_sizes.txt', 't33s/out/capacity.txt', 't33s/out/config_formal.txt', 't33s/out/formal_run.txt', 't33s/SIZES_dev32_formal.json', 't33s/runs/formal', 't33s/DONE']
ok   not in the depth-2 listing: t33s/cohorts/formal | 
ok   not in the depth-2 listing: t33s/runs/formal | 
ok   not in the depth-2 listing: t33s/BUDGET.json | 
ok   not in the depth-2 listing: t33s/SIZES_dev32_formal.json | 
ok   not in the depth-2 listing: t33s/SIZES_dev33_formal.json | 
ok   not in the depth-2 listing: t33s/out/formal_check.txt | 
ok   not in the depth-2 listing: t33s/out/budget.txt | 
ok   not in the depth-2 listing: t33s/out/packages_final.txt | 
ok   not in the depth-2 listing: t33s/out/packages_after.txt | 
ok   not in the depth-2 listing: t33s/out/formal_sizes.txt | 
## C the w01 poll: what it would do if restarted unchanged
  judge(POLL_185531) = ('event', 'marker present: t33s/STOP') | with --seen t33s/STOP = ('event', 'master gone without its DONE: tests_s12/master33.sh')
ok   unchanged: the marker t33s/STOP is the event (w01_poll_241.py:37-38) | 
ok   with --seen t33s/STOP: master33.sh gone without its DONE (lines 39-41) | 
  w01_poll_241.py:69 | ap.add_argument('--every', type=int, default=900) | :76 | time.sleep(a.every)
ok   w01 sleeps --every (default 900 s) before each read | 
## D timing (marks read through r18)
  20261006: begin to projection_sign.run 7572 s; arms.run 4506 s
  20261007: begin to projection_sign.run 5949 s; arms.run 3204 s
  [estimate] seed 20261007 ends about 2026-11-23 20:27:48 (whole-seed basis, +34313 s) or about 2026-11-23 19:36:39 (after-arms basis, +21750 s)
  [estimate] seed 20261008 ends about 2026-11-24 05:59:41 or 2026-11-24 05:08:32 (one more whole seed each)
  at the 16:24 poll: 4.06 h left on the whole-seed basis, 3.20 h on the after-arms basis
ok   both bases computed from the marks | 
## E nice level of the masters (process tables in the polls)
    1982788 2389142   62189  19 42336 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /home/thsxw/cl436_womd_reader/tests_s1
    2389142       1   73469   0  3620 bash /home/thsxw/cl436_womd_reader/tests_s11/master11.sh
    2453415       1   71532   0  4224 bash /home/thsxw/cl436_womd_reader/tests_s12/master33.sh
    3739410 1982788   27875  19 7036396 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /home/thsxw/cl436_womd_reader/tests_
ok   master33.sh and master11.sh ran at NI 0 | {'master11.sh': '0', 'master33.sh': '0'}
  r06_launch.sh:9 | nohup setsid bash $R/tests_s12/master33.sh > $R/t33.log 2>&1 < /dev/null &
ok   r06 starts master33.sh without nice or ionice | 
  master33.sh:38 | tool() { PYTHONIOENCODING=utf-8 nice -n 19 ionice -c2 -n7 "$PY" -B "$TS/$1" "${@:2}"; }
## F what the review evidence check could not match (print only)
  POLL_20261123_185531.txt: 176 CR CR LF endings; line 10 by bytes: 'present t33s/STOP dev32_done: rc 1'; line 10 after text-mode reading: ''
  PREVIEW_STOP_T33S_r1.md:73 starts '5. **`s51` 在第一次运行之前改过：** 四次编辑、五处改动（第 3 部'
   NO_MATCH | D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\POLL_20261123_185531.txt:10 | 'present t33s/STOP dev32_done: rc 1'
   NO_MATCH | D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\POLL_20261123_185531.txt:10 | 'present t33s/STOP dev32_done: rc 1'
   NO_MATCH | D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\PREVIEW_STOP_T33S_r1.md:73 | '`s51` 在第一次运行之前改过：四次编辑、五处改动'
   NO_MATCH | D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\POLL_20261123_162429.txt:3 | '2026-11-23T16:24:28,732059645+08:00'
   NO_MATCH | D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\POLL_20261123_185531.txt:10 | 'present t33s/STOP dev32_done: rc 1'
   NO_MATCH | D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\POLL_20261123_184029.txt:169 | '0  4224 bash /home/thsxw/cl436_womd_reader/tests_s12/ma
## G provenance of s12\records\dev32_s1
  f01_unpack.py:1 | """CL436 supplement 12: unpack files that a fetch script of this supplement printed, from the ssh wrapper's log.
  f01_unpack.py:3 | usage: f01_unpack.py LOG_NUMBER NAME        e.g. 1707 dev32_s1        writes s12/records/NAME/ (new), never overwrites
ok   f01_unpack writes s12/records/NAME from an ssh log; usage names dev32_s1 | 
## J my own searches after the stop (this session, from 2026-11-23T10:55:00Z)
  10:55:34 Bash grep | ls -1 "/d/Codex/2026-10-23/task-5/cl436_womd_reader_implementation/s12/records/" | grep '^POLL_' | tail -n 8; date '+%Y-%m-%d %H:%M:%S %z'
      result lines 9
  10:56:36 Bash grep | cd "/d/Codex/2026-10-23/task-5/cl436_womd_reader_implementation/s12" && ls -la remote/ && ls -1 check/ && ls -1 records/ | grep -v '^POLL_' | tail -n 40
      result lines 133
  10:57:28 Grep pattern='waited 15|5400|15 hours|15 小时|十五小时|15 h' path='D:\\Codex\\2026-10-23\\task-5\\cl436_womd_reader_implementation\\s12' glob='!records/POLL_*' mode='content' | hit lines 111 in 27 files
         1  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\A01_audit_kept_found.txt
         1  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\SSH_r05_precheck.txt
         1  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\SSH_r09_state_at_stop.txt
         1  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\SSH_r18_state_at_t33s_stop.txt
         2  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\base160\run\joint\PROJECTION_SIGN.json
         3  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\base160\run\seed\20261006\PROJECTION_SIGN.json
        11  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\base160\run\seed\20261007\PROJECTION_SIGN.json
         2  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\base160\run\seed\20261008\PROJECTION_SIGN.json
         2  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\dev32_4\run\joint\PROJECTION_SIGN.json
         3  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\dev32_4\run\seed\20261006\PROJECTION_SIGN.json
        11  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\dev32_4\run\seed\20261007\PROJECTION_SIGN.json
         2  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\dev32_4\run\seed\20261008\PROJECTION_SIGN.json
         5  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\large600\run\joint\PROJECTION_SIGN.json
         8  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\large600\run\seed\20261006\PROJECTION_SIGN.json
         3  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\large600\run\seed\20261007\PROJECTION_SIGN.json
         5  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\large600\run\seed\20261008\PROJECTION_SIGN.json
         2  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\one110\run\joint\PROJECTION_SIGN.json
         1  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\one110\run\seed\20261006\PROJECTION_SIGN.json
        11  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\one110\run\seed\20261008\PROJECTION_SIGN.json
         3  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\two110\run\joint\PROJECTION_SIGN.json
         5  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\two110\run\seed\20261006\PROJECTION_SIGN.json
        11  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\two110\run\seed\20261008\PROJECTION_SIGN.json
         1  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\zero110\run\seed\20261006\PROJECTION_SIGN.json
         4  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\records\dev32_s1\t32\runs\zero110\run\seed\20261008\PROJECTION_SIGN.json
         2  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\remote\master33.sh
         9  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\remote\r04_deploy.sh
         1  D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\stage\dev33\receipts_real\cl211\final_aggregate.json
  10:57:41 Bash grep | cd "/d/Codex/2026-10-23/task-5/cl436_womd_reader_implementation" && ls -1 *.md | tail -n 20; echo ...; grep -n -E "15 ?小时|15 hours|十五小时|5400|等待.{0,20}上限|wait.{0,30}limit" *.md | cut -c1-400
      result lines 24
  10:57:48 Bash grep | cd "/d/Codex/2026-10-23/task-5/cl436_womd_reader_implementation/s12/records" && ls -la --time-style=full-iso A01_audit_kept_found.txt; grep -n -i -E "ETA|hours|小时|per seed|/seed|duration|wall" "/c/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory/cl436-supp12-resumed-cl530.md" | cut -
      result lines 4
  10:58:03 Grep pattern='.{0,300}(waited 15 hours|seq 1 5400).{0,200}' path='C:\\Users\\12254\\.claude\\projects\\D--Codex-NewsLab-RTX5090----\\5fb93c94-6156-4b8b-95ec-a6e74bfd5adf.jsonl' glob=None mode='content' | hit lines 0 in 0 files
  10:58:18 Bash grep | cd "/d/Codex/2026-10-23/task-5/cl436_womd_reader_implementation/s12/tests" && cat TESTS.sha256; sha256sum TESTS.sha256; echo; grep -n -E "S11_T|S12_T11|STOP|DONE|environ|def (capacity|budget|t2|main)|sys.argv" t33_check11.py m_config33.py m_sizes.py | cut -c1-220
      result lines 36
  10:58:25 Bash grep | cd "/d/Codex/2026-10-23/task-5/cl436_womd_reader_implementation/s12/tests" && grep -n -E "^def |^ if cmd|^ elif cmd|join\(T,|T, '|T \+|os.path.join\(T" t33_check11.py | cut -c1-200; echo ...; sed -n 1,40p m_config33.py
      result lines 63
  10:58:42 Bash grep | cd "/d/Codex/2026-10-23/task-5/cl436_womd_reader_implementation" && ls s11/tests | head -n 30; grep -n -E "STOP|DONE|S11_T|makedirs|'x'" s11/tests/m_run.py | cut -c1-200
      result lines 14
  10:58:47 Bash grep | cd "/d/Codex/2026-10-23/task-5/cl436_womd_reader_implementation" && sha256sum s11/tests/m_run.py s11/tests/m_timed.py s11/tests/lib11.py s11/tests/expect11.py s11/tests/m_release.py; ls s11; ls s11/remote 2>/dev/null | head; grep -n -E "^step|DONE|halt\(\)" s11/remote/master11.sh 2>/dev/null | head 
      result lines 42
  11:00:54 Bash grep | cd "/d/Codex/2026-10-23/task-5/cl436_womd_reader_implementation" && cat s11/tests/TESTS.sha256 | cut -c1-90; echo ...; grep -n -E "STOP|DONE" s11/tests/m_run.py s11/tests/m_timed.py s11/tests/lib11.py s11/tests/expect11.py s12/tests/m_sizes.py s12/tests/m_config33.py s12/tests/t33_check11.py | cut -
      result lines 16
  11:01:51 Bash grep | cd "/d/Codex/2026-10-23/task-5/cl436_womd_reader_implementation/s12" && sed -n 1,30p src/STOP_BODY_12_S41.md | cut -c1-400; echo; grep -n "^## " src/STOP_BODY_12_S41.md
      result lines 29
  11:03:26 Bash grep | grep -o -h -E "[A-Za-z0-9_\\]*PROMPT_CL436_SUPPLEMENT_12[A-Za-z0-9_.]*[^ ]{0,80}" "/c/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory/cl436-supp12-resumed-cl530.md" "/d/Codex/2026-10-23/task-5/cl436_womd_reader_implementation/STOP_REPORT_CL436_SUPPLEMENT_12_S35.md" | sort -u | head 
      result lines 1
  11:03:38 Bash grep | grep -n -i -E "supplement_12|补充 ?12.{0,40}(md|SHA)|11d9edac" "/c/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory/cl436-supp12-resumed-cl530.md" "/c/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory/cl436-supp12-stopped"*.md 2>/dev/null | cut -c1-300 | head -n 8
      result lines 6
  11:04:55 Bash grep | cd "/d/Codex/2026-10-23/task-5/cl436_womd_reader_implementation/s12" && head -n 6 remote/r02_fetch_dev32_s1.sh; grep -o -m1 -E '"mode": *"[a-z]+"' records/dev32_s1/t32/runs/base160/run/RUN.json records/dev32_s1/t32/runs/base160/config.json 2>/dev/null; ls records/dev32_s1/t32/runs/base160 | head; se
      result lines 12
  11:07:08 Bash grep | cd "/d/Codex/2026-10-23/task-5/cl436_womd_reader_implementation/s12/check" && sed -n 15,22p s45_review_evidence.py && grep -n "pkg\|s44\|CL559\|A04\|wf_961812c4\|s40" s45_review_evidence.py s46_review_record.py
      result lines 16
  11:09:30 Bash grep | cat >> "/c/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory/cl436-supp12-resumed-cl530.md" <<'EOF' ## 2026-11-23 19:10 — dev33 STOP at dev32_done (my 15 h wait limit), stop report in progress - POLL_20261123_185531: t33s/STOP "dev32_done: rc 1" at 18:42:50; output "waited 15 hours" (
      result lines 1
  11:28:52 Bash grep | cd "/d/Codex/2026-10-23/task-5/cl436_womd_reader_implementation" && ls s10/tests 2>/dev/null | head -n 30; sha256sum s10/tests/tlib.py 2>/dev/null; head -n 8 s12/check/f01_unpack.py; grep -n -E "^def c_packages|^def |S10_T|open\(|makedirs" s12/tests/t33_check.py | head -n 40
      result lines 42
## K is a w01 poll still running on this machine
  rc 0 | (no such process)
ok   no w01 poll process | 
## review re-derivation: compared 32, failed 1
~~~~~~
