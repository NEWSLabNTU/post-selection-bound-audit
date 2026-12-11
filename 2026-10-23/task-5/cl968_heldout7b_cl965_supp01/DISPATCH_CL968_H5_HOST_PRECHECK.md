# 派发（CL968 线）：留出 H5 构建前的只读前提——243 的原始数据根、空间与 dev 转换耗时，241 的写入环境

Tier 1 - 只读，可重做；写错的代价是执行方多跑一轮。本件不放行任何构建、传输或留出输入的读取。
Action: run
写于 2026-12-05 16:33，会话「留出线7b」。收件方：一个新开的执行会话，会话名建议「留出H5前提」。交付发给「留出线7b」把关。[N01]

## 0 为什么做

留出 H5 在 7b 批准之后才构建 [C01]。主机安排：场景转换在 243、H5 在 241 写，或整套在 243 加 dev 全量重写比对，正等负责人二选一 [C02]；两种做法里场景转换都在 243，统筹也要这几项读数 [C03]。读数用来写 7b 凭据第 9 项的机器与位置 [C04]。dev 当时的分段是：场景在 243 转换，现行 dev H5 在 241 用绑定写入器写成 [C05][C06]。[N01]

## 1 要读的（全部只读，结果一并报）

1. 243：`df -h` 全部挂载点各一行；CPU 型号与是否有 avx512 标志；操作系统版本。[N02]
2. 243 上 nuPlan 原始数据的根目录：先从本机的 dev 转换与构建记录（CL82 报告、`task_CL75_h5_serial_v4` 的配置与清单、dev 场景清单的出处）查出 dev 场景是从哪个根目录转换的，再在 243 上只读确认它在不在。只报计数：根目录下各一级子目录的文件个数与数据库文件总个数，用计数命令，不打印文件名；若转换记录里存有当时的计数，一并对照。[N02]
3. dev 场景在 243 上的转换耗时：从转换日志或记录读出开始、结束时刻、场景数、转换脚本的路径与 SHA-256、所用环境的 Python 与 numpy 版本。找不到就写明查过哪些位置。[N02]
4. 241：`df -h /home`；CPU 型号与 avx512 标志；CL133 写入时用的环境与源码是否还在、版本是否与 CL133 记录一致（numpy 2.2.6 [C07]，源码目录 `/home/thsxw/cl133/src/` 与 E 包 [C08]），只核摘要与版本，不运行写入器。[N02]

## 2 科学约束（不可改）

1. 7b 批准前不打开、不列、不构建任何留出输入 [C01]。不打开切分清单，不打开名字里含 split、confirmation、heldout、留出、sealed、封存、truth、真值的文件或目录，不按录制逐个列名，不推算哪些录制属于留出集。第 1 节第 2 项只报计数。[N03]
2. 不在 243、241 写任何东西，不传输、不构建、不运行写入器或转换器，不碰别人的进程与目录。[N03]
3. 不打开开发集 H5 与任何标签表。[N03]

## 3 工作约定与交付

T5 = `D:\Codex\2026-10-23\task-5`，文件夹权限只申请这一个；设备端不能删除，已交付的文件不改。受保护名字的规则见统筹交接第 1 节 [C09]。不在 T5 根目录做递归 find、grep 或 ls -R，只在访问块点名的目录里查，加 timeout。SSH 经包装器 [C10]，先只读执行 `nvidia-smi` 与 `free -g` 并记录；只用 CPU，`nice -n 19`；递归计数命令加 timeout，超时就报超时，不重试。[N04]

交付放 `T5\cl968_heldout7b_cl965_supp01\exec_h5pre\`：报告（中文，第 1 节四项的读数、各读数对应的 SSH 记录编号与原始输出行、找不到的项写明查过的位置）、所用脚本及其摘要。报告带声明块并过提交检查。交付后停下。工程问题在第 2 节约束内自行解决并记入报告；看不懂的地方停下问。[N01]

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用的变体，不是取代关系，理由同 CL900、CL949 与 CL966 派发
```access
READ   | pc  | T5\cl968_heldout7b_cl965_supp01\NOTE_02_CL968_H5_HOST_PREMISE.md
READ   | pc  | T5\cl968_heldout7b_cl965_supp01\COORD_REPLY_2026-12-05_1623.txt
READ   | pc  | T5\cl133_dev_to_241_and_783\*
READ   | pc  | T5\cl82_dev_v1_evidence\*
READ   | pc  | T5\cl447_wayformer_train_h5_build\REPORT_CL447_SUPPLEMENT_13.md
READ   | pc  | T5\cl962_keyan2_handoff_heldout_7b_line\HANDOFF_CL962_HELDOUT_7B_LINE.md
READ   | pc  | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | pc  | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\*
READ   | 243 | /mnt/disk1/thsxw
READ   | 241 | /home/thsxw/cl133
FORBID | 241 | /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5
FORBID | 241 | /home/thsxw/cl131/cl183_seed1/table_real
FORBID | 142 | *
FORBID | 118 | *
```
```claims
C01 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 339 | contains "7b 批准前不打开、不列、不构建任何留出输入"
C02 | sha | T5\cl968_heldout7b_cl965_supp01\NOTE_02_CL968_H5_HOST_PREMISE.md | 9f0fcd97e23c73d766f57702a5530bfec416cf7b9b99b8a877301100602e2604
C03 | sha | T5\cl968_heldout7b_cl965_supp01\COORD_REPLY_2026-12-05_1623.txt | d57d65732105aa2c8aaebccc8bfbdcaf4c1144fdd2b63ead3aa359b55f2228e1
C04 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 296 | contains "11.21 的录制到锚点枚举器"
C05 | line | T5\cl133_dev_to_241_and_783\REPORT_CL133.md | 26 | contains "由 241 从 243 拉取"
C06 | line | T5\cl133_dev_to_241_and_783\REPORT_CL133.md | 9 | contains "新 H5 位于 `/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5`"
C07 | line | T5\cl133_dev_to_241_and_783\REPORT_CL133.md | 179 | contains "numpy 2.2.6 会按 CPU 选用排序内核"
C08 | line | T5\cl133_dev_to_241_and_783\REPORT_CL133.md | 203 | contains "E 包 7 个文件 → `/home/thsxw/cl133/E/`"
C09 | line | T5\cl962_keyan2_handoff_heldout_7b_line\HANDOFF_CL962_HELDOUT_7B_LINE.md | 21 | contains "A. 名字里含下列任何一词的文件或文件夹"
C10 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | 派发的背景、收件方与交付要求；不是对代码行为的断言
N02 | nocode | 要读的项目，由执行方写只读脚本
N03 | nocode | 科学约束：对执行方的要求
N04 | nocode | 新会话的工作约定
```
