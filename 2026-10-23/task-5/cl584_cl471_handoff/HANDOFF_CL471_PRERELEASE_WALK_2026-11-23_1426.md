# 交接：CL471（Wayformer 三颗种子，142）放行前走查，分给新的审查方会话

写前读钟：2026-11-23 14:26（UTC+08:00）。写的人：当前审查方会话（“主会话”）。主会话继续负责 CL417、CL447、CL298/CL436、CL308；CL286 已分给另一个会话。**新会话只负责 CL471 的放行前走查与两份核对文件**，不对其它线下裁定。

标注：**已核**＝主会话本轮在文件上核过；**转述**＝来自执行方报告或旧记录，主会话没有重核；**推断**。转述与推断的内容，用之前自己对原文核。

## 1 这条线是什么、停在哪

- CL471：在 142 上无人值守地训练 Wayformer 三颗种子（论文第二个模型的复现依据），约九天。执行方是 Claude Code 会话，用户按它最近交付的文件名认它（现在是 `REPORT_CL471_CL580_RELEASE_R5_STOP_20261123.md`）。
- 启动的次序（转述，以步骤表为准）：切换前只读核对 → 迁移 → 停旧守护 v3.1 → 起动守护 v3.2（起动 r4，只能用一次）→ 本机起动观察 v5.4、布防告警 v3.1 → **解除拦截（解除 r5，不能收回）** → 打包守护写汇总 → 守护冻结 → 两颗种子发射 → 第三颗。
- 142 现况（转述，执行方 14:19 读数）：拦截在位；20 批已打包、已中转；没有汇总、没有冻结、没有训练；旧守护与打包守护在；`/home` 可用约 1.50 TB；GPU 0 空闲。切换还没做。
- **工程已冻结（已核，主会话 14:25 的裁定 CL583）：** 解除 r5 是定稿，不做 r6；不再审读、演练、改版。执行方只再交一份清单 `FINAL_PACKAGE_CL471_<时间>.md` 就停。

## 2 新会话要交的东西

1. 把第 3 节的文件全部读完（逐行，不是通读），然后写 `WALK_CL471_<日期>.md` 与 `EVIDENCE_CL471_<日期>.md`（skill pre-launch-gate），提交到电脑，给用户路径与摘要。
2. 告诉用户：能不能放行；不能的话卡在哪几行。**判断标准已由用户与主会话定下，照用：**只有两类发现阻止放行——会让某颗种子的训练输入、配置、代码或随机性与登记的不同；或发射路径上存在没有任何事件叫醒人的状态。其余记入已知缺陷，不阻止，也不要为它们给执行方派发改版。用户明确说过工程问题不能再一轮轮拖。
3. 放行本身（解除拦截）要用户亲口同意；放行文件由新会话写，写前先把自己的决定、方法、理由、风险给用户。

## 3 要读的文件（路径与摘要均已核，主会话本机重算；基准目录 `D:\Codex\2026-10-23\task-5\cl471_wayformer_training\`）

```text
remote\release_hold_r5.sh        3a5e7cbe6acf22f15f53fcc3f21976d72f953c1780cdd4d3d19e7dd01f77789a
remote\start_v3_2_r4.sh          b64a9a780d6376589bab152262758f38406385a09b3e3b92425defd0c0d82950
remote\formal_daemon_v3_2.py     07ed3b73cab807b3278c335d6d7e6cc467b44ac19bd271086a19b91dd1dd1053
remote\watch_probe_v5_3.py       ad0662e95a45e71bbbbd074c0678a114c5c91ce29d82bb7f3ad5a8b785a212d8
remote\watch_v5_4.py             2dedeedeac4cb679890863736eef8f7426925e07dc07434ca30444f135e8c88f
checks\s19_watch_alarm_v3_1.py   10d84668f28868252f73bd90ba9d211a058c1eaa64bba4d1bf685cb604e5f0aa
checks\s20_preswitch_judge_v2.py c7bda5d80c334b47c9a04f80b4dc86397e9511b1373c7cb502c2c75a5457cba0
records\s20_step_table_final.md  d2461873ee4d5b94e4e8acb676d848451f30d0429b00fca4a5f2696a8a8bdfb7
records\s20_count_table_final.md 561f6cee53a155c57cb8c4dbc590da5c539ef4d717c757b25fbfb23bdd499265
records\s20_prereqs_final.md     65e74151488a8a122b95e2a1883754471970d77cf33a2d262879e1fbcc99e76e
REPORT_CL471_CL555_PACKAGE_STOP_20261123.md         f56942aca28f119e7223d0b1298b4426fdc5226884054d207b672081e55e2661
REPORT_CL471_CL565_PACKAGE_STOP_20261123.md         96c1681213ce827c3356621269b3782e63040f71470f201f769ffbf6625e89e4
REPORT_CL471_CL580_RELEASE_R5_STOP_20261123.md      1478f3028c539cb22bb7fc2959b65bd3811c6baab17017e34c0e19276e5eacb5
```

主会话的裁定（全路径）：

```text
D:\Codex\2026-10-23\task-5\cl555_cl471_package_defects\RULING_CL471_PACKAGE_DEFECTS_THREE_RULINGS.md
cfb9465c2ca6fd136bfe98b468aae61e1ea9ca3e0557637952d3e8f5305c1361
D:\Codex\2026-10-23\task-5\cl565_cl471_r4_and_next_watch\RULING_CL471_R4_AND_NEXT_WATCH.md
7ac604bc24dea6494a8a50682c9567e287311f7bf3c950ffe4a3776287cf1a0e
D:\Codex\2026-10-23\task-5\cl570_cl471_full_read_addendum\NOTE_CL471_FULL_READ_ADDENDUM_TO_CL565.md
39a067b30c4d161945d95a4d0a38202720a7d94d7547c3e3161bd437bd552003
D:\Codex\2026-10-23\task-5\cl580_cl471_release_r5\RULING_CL471_RELEASE_R5.md
42d75648cd5de12c7ac7ace1a458977dd555d342a8d4a4f74a366de318eede73
D:\Codex\2026-10-23\task-5\cl582_addendum_cl580_and_cl417_query\ADDENDUM_01_TO_CL580_CL471_RELEASE_R5.md
9d168bb391862a53b59e33ff967d9d2ea2fafd1eb164530b8bef6548e5c79d8b
D:\Codex\2026-10-23\task-5\cl583_cl471_r5_final\RULING_CL471_R5_FINAL_NO_R6.md
4de338214f265478e9da7cf8891bc1b2db67d2adea12fc511fa5580e0e656cdf
```

还要读、但主会话没有算摘要的（都在基准目录下，按步骤表与执行方将交的 `FINAL_PACKAGE_CL471_*.md` 点名的为准）：迁移与停止脚本（`remote\migrate_v3_2_r2.sh` 等）、`remote\launch_preconditions_v1.py`、`remote\make_config_v2.py`、`remote\make_frozen.py`、`remote\repack_daemon.sh`、切换前只读核对脚本、训练入口 `entry\` 下被钉住的各文件、各演练的原始输出（至少端到端四份与包演练）、`records\s20_review_1\result.json`。更早的裁定与通读记录在 T5 根下名字含 `cl471` 的各 `clNNN_` 目录里；向用户提任何一件事之前，先在这些目录和台账里查它是否已经裁过。

## 4 主会话已经读过什么（免得重复判断，但走查仍要自己读）

- 已核，全文：解除 r4（388 行）与 r4→r5 的 diff；告警 v3.1（363 行）；CL565、CL570；三份停止报告中的后两份。
- 已核，部分：守护 v3.2 第 50–51、70–92、313–345、380–395 行；探测 v5.3 第 5–12、129–151、177、210、244 行。
- 没读：起动 r4、观察 v5.4、三份定稿表格、演练输出、审读全文、训练入口各文件、迁移与停止脚本。

## 5 走查时要带上的事实

- **告警只在这台电脑和执行方会话都活着时有效**（转述，执行方报告称 CL555 已登记这一风险）。用户的这台电脑有过突然黑屏重启。九天里电脑或会话没了会怎样、谁能发现，要在 WALK 的“共享资源”与“等待”里写清，并在请用户放行时当作主要风险说明。
- 已接受的剩余（已核，CL580 第 2 节、CL583 第 2 节）：解除脚本最后一次读日志到改名之间、以及 `quiet` 内两次读 `/proc` 之间的毫秒级窗口。不要再为它开工程轮次。
- 已知缺陷清单在三份停止报告的第 7 节与步骤表里（转述）。推迟到开训后的：告警 ALARM_V3_1-1、-2、-10，探测 PROBE_WATCHER-1、-2（探测与告警都从本机发出或运行，开训后可换）。
- GPU 被别的账号占用时，守护等卡空闲再发射首批两颗（转述）；这是一个“等待”，要写进 WALK。
- 自动重启需要 `/tmp3` 可用不低于约 193 GB（已核，CL570 第 1 节原文）。`/tmp3`、`/home` 是别人也在写的盘。
- 训练数据是 CL447 在 243 建的 20 批，经本机中转到 142。CL447 的终报已由主会话验收（`D:\Codex\2026-10-23\task-5\cl575_cl447_final20_gate\GATE_CL447_FINAL20_2026-11-23.md`，`9aa47a753e9c188495c77743e1d58feb590828bdd35335e3825ca6080e6bd459`）：20 批逐批条数与 AutoBot seed 2 的正式载荷相等。**没核的一件留给这次走查：**0001–0004 四批是在中转日志开始之前传的，它们在 142 上的内容是否与清单一致，要从解除脚本的 `twenty_ok`（它核每批的 `.ok` 与 `.verified`）和打包守护写的汇总里读出依据。
- CL286 的 N（241 上，今晚起，14–24 小时）要求本机 `D:\Codex\2026-10-23\task-5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md` 全程不被追加、D 盘可用不低于 80 GB。CL471 的启动若会写这份日志或往 D 盘落大文件，先停下告诉用户。

## 6 规矩

- 先调用五个 skill（真的调用，不要只说已加载）；先读台账（Google Doc `10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU`）11-22、11-23 两天里 CL471/CL462 的各条，再读本文件，再读第 3 节。
- 回复用户用中文。给执行方的文件：它的报告是中文，对话是英文；主会话两种都用过，它都能照办。
- 不连服务器；142 的状态一律是“执行方读数”。不读任何真值。交付过的文件不改，更正另存新文件。
- 设备桥只开了 `D:\Codex\2026-10-23\task-5`，不要申请更大范围；T5 根上的递归搜索会超时，要点名子目录并加 `timeout`。
- 台账只在文末追加，写前读钟，条目首行带 “CL471”。新目录编号用 `cl590`–`cl599`（主会话用 `cl583`–`cl589`，CL286 的会话用 `cl577`–`cl579`）。
