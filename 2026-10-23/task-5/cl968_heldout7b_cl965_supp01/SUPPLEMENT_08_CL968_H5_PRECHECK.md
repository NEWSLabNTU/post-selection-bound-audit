# 补充 08（CL968 前提）：同一批场景在 241 再写一遍 H5 并比较两份；本机演练删除步骤；只读查压缩包有无第二份

Tier 1 - 只在 241 /home 的演练目录和本机任务目录里写，可重做；写错的代价是 7b 第 9 项“同机重建”一句没有依据，或者删除步骤带着缺陷进入留出生产；恢复途径是按记录重跑。本件不放行任何留出输入，也不在服务器上删除任何东西。[N01]
Action: run
写于 2026-12-05 21:55，会话「留出线7b」。收件方：交付了 `T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP07.md` 的会话「留出H5前提」[C01]，补充 07 的把关记录见 [C02]。本件补充派发与补充 01 至 07 [C03][C04]，其余不变。三件事互不依赖，按下面的顺序做。负责人 21:52 的答复由统筹转告，原文存档于 [C05]。[N01]

## 1 同机再写一遍 H5（负责人同意，见 [C06]）

1. 输入用补充 07 已经拉到 241 的同一批场景 `/home/thsxw/cl968_h5rehearsal/scenes/`，不重新拉取。用同一个作业 `s07_job.sh`（摘要 88b93ab0 [C07]）、同一个写入器与环境，输出写到新目录 `/home/thsxw/cl968_h5rehearsal/h5_b/`，不覆盖补充 07 的 `h5/`。[N02]
2. 两份 H5 先逐字节比。不同时，再按键按字段比，用 `s07_compare.py`（摘要 a4c28e8b [C08]）的同一套配对与逐元素比较。报出：
   - 字节是否相同；
   - 键的双向遗漏、多余与重复；
   - 字段差异的计数与路径。
   本节不比 dev H5，不读 dev 标签。[N02]

## 2 本机演练删除步骤（负责人认为删错路径是很大的风险，见 [C09]）

写一个删除脚本，供 7b 后留出生产使用；本件只在本机的合成目录里演练，不在任何服务器上运行。脚本要满足以下性质：[N02]
- 只按解开日志里的确切文件清单逐个删，不对目录整体删除，不用通配符。[N02]
- 每个待删路径先核实两点：在留出转换自己的目录之内（真实路径比较，跟随符号链接后判断）；是普通文件。任何一条不满足就整批不删，退出非零。[N02]
- 脚本拒绝的路径：压缩包目录、地图目录、两个演练目录（`cl968_rehearsal/`、`cl968_h5rehearsal/`）及其下的任何路径。[N02]
- 开始与结束各记一次压缩包目录的文件数与各文件大小，两次必须相同，不同则报错。[N02]
- 只在“该批数据库的全部读取方都已完成”之后才可运行。这个前提由调用方传入完成回执，脚本核对回执存在。读取方有哪些，等第 2 阶段绑定 11.21 的四项时再定 [C09]。[N02]

## 3 只读查压缩包有无第二份（不为此停下）

在 241、142、118 上，以及 lab drive 上，只读查有没有与 243 上 11 个压缩包同名的文件。243 上 11 个包的名单与大小见补充 04 交付 [C10]。有的话，报出主机、路径和大小，并说明是否与 243 的大小一致；不算摘要，不复制。查找限定在数据目录与本账户目录内，不在根目录做递归查找。查不到或某处无权限，照实报告，接着做别的。[N02]

## 4 验收性质（写进验收计划，摘要在第一次运行前记下）

- P1 两份 H5 用的是同一批输入与同一写入器：两遍运行时读到的场景文件摘要表相同，写入器摘要都是 651d3030。应失败的情形：第二遍换掉一个场景文件 [C11]。[N03]
- P2 删除脚本只删清单内、目录内的普通文件：合成目录里，合规清单的文件全部删除、其他文件全部还在。应失败的情形：清单里混进一条目录外的路径，整批不删且退出非零 [C12]。[N03]
- P3 删除脚本守护压缩包：合成的“压缩包目录”开始与结束的文件数与大小相同。应失败的情形：演练中改动一个“压缩包”文件的大小，脚本报错 [C13]。[N03]

## 5 约束

1. 241 上的写入只在 `/home/thsxw/cl968_h5rehearsal/` 之内；现行 dev H5 与 CL133 目录只读；不动其他线的进程、文件与 GPU；不用 sudo。[N04]
2. 任何服务器上都不运行删除脚本，不删除任何文件。[N04]
3. 不打开切分清单，不解开任何压缩包成员；输出经录制名过滤 [C03]。[N04]
4. SSH 经包装器 [C14]，每次先执行 `nvidia-smi` 与 `free -g`。142、118 只做第 3 节的只读查找。[N04]

交付：报告带声明块并过提交检查，放 `exec_h5pre\`，交付后停下。工程问题在第 5 节约束内自行解决，记进报告。两份 H5 是否相同属于结果，照实报告。[N01]

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用的变体，不是取代关系，理由同补充 05
```access
READ   | pc  | T5\cl968_heldout7b_cl965_supp01\*
READ   | pc  | T5\cl133_dev_to_241_and_783\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | pc  | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\*
READ   | 241 | /home/thsxw
READ   | 241 | /mnt
WRITE  | 241 | /home/thsxw/cl968_h5rehearsal
READ   | 243 | /mnt/disk1/thsxw
READ   | 142 | /mnt
READ   | 142 | /home/thsxw
READ   | 118 | /mnt
READ   | 118 | /home/thsxw
```
```claims
C01 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP07.md | 9fde82156b833081dc5ae06a1b41253e46e3a933ac1ef5d669181140a8dc03e6
C02 | line | T5\cl968_heldout7b_cl965_supp01\GATE_CL968_SUPP07.md | 1 | contains "补充 07 交付"
C03 | sha | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_01_CL968_H5_PRECHECK.md | eeca5674399e4ea62673f2c488cdad15b843d573044db61884bf293e56466b0a
C04 | line | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_07_CL968_H5_PRECHECK.md | 1 | contains "补充 07"
C05 | line | T5\cl968_heldout7b_cl965_supp01\COORD_RELAY_2026-12-05_2152.txt | 1 | contains "负责人 2026-12-05 21:53 转来的统筹转告"
C06 | line | T5\cl968_heldout7b_cl965_supp01\COORD_RELAY_2026-12-05_2152.txt | 7 | contains "负责人“同意”在 55 个锚点上用同一批场景再写一遍 H5"
C07 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s07_job.sh | 88b93ab0d9418e9c24666e4a632084e563b0df839eb1616f5da2e3fa57a6e24a
C08 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s07_compare.py | a4c28e8bea1ffe17c39cf2e3355f53aac9412b78bb5304166fcb8abd2aba7e0a
C09 | line | T5\cl968_heldout7b_cl965_supp01\COORD_RELAY_2026-12-05_2152.txt | 5 | contains "是的，这是很大的风险"
C10 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP04.md | 68cd9c7db1335c85b24e16e7dd874902092ca46f5d94b481976fcd778004b5cc
C11 | plan | CL968S08.P1
C12 | plan | CL968S08.P2
C13 | plan | CL968S08.P3
C14 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | 本会话的安排、理由与交付要求；不是对代码行为的断言
N02 | nocode | 要做的步骤与性质，由执行方写脚本
N03 | nocode | 验收性质，由执行方的验收计划落实
N04 | nocode | 约束
```
