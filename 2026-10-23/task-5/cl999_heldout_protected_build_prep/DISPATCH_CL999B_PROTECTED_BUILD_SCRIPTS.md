# 派发 CL999B：留出集受保护构建的生产脚本（写好、用开发集 3 段录制走一遍全链、交走查表；不碰留出输入）

Tier 1 - 写错的代价是受保护构建的生产链没走通就上留出集；恢复途径：本件只写脚本与开发集演练，可重做；不碰任何留出输入。
Action: run s08_job.sh [C01]
写于 2026-12-06 23:25，会话「留出线7b」。收件方：执行会话「留出H5前提」，最近交付 `T5\cl996_heldout7b_item08_sizes\exec\REPORT_CL996.md` [C02]。依据：负责人已签 7b [C03]；已签批准记录规定受保护构建只建哈希选中的 243 段录制、第一步核封存切分清单摘要、构建后的实际输入清单摘要追加 [C04]；负责人 23:17 要求出受保护构建的走查与证据清单并写受保护构建派发 [C05]。走查要按将要运行的生产代码写，所以先要有生产脚本。[N01]

## 1 要写的东西

一套受保护构建的生产脚本，由你已经演练过的部件组成，部件本身不改：243 上从压缩包解出获批录制的数据库分片、按固定 `PYTHONHASHSEED=0` 与复制地图转换场景 [C06][C01]；第二阶段的独立枚举器、读者完成回执与删除脚本 [C07][C08][C09]；241 上用绑定写入器建 H5 并同机重建逐字节相同 [C10]；第二阶段的覆盖比较与受保护资格核对，只输出安全键与资格标志 [C11][C12]。[N01]

要守的性质（实现由你定）：[N01]

1. 第一步只读：算封存切分清单（确认侧录制清单）的 SHA-256 并只报行数；摘要必须等于已签批准记录所列值，行数必须为 243，任一不符即停，不解压、不转换 [C04][C13]。清单内容（录制名）不打印、不写日志。[N01]
2. 只处理清单里的 243 段录制；另 631 段不碰，失败的录制不替补 [C14]。[N01]
3. 整次构建只用一台机器写 H5，允许同机按录制续跑；记录主机、CPU、操作系统与库版本 [C14]。[N01]
4. 期望键由枚举器从获批录制独立导出，不从 H5 反推；覆盖比较两个方向都核，前向之前出具比较器回执 [C14]。[N01]
5. 受保护进程只输出聚合计数与安全键投影；不输出轨迹坐标、逐窗掩码、误差或评分 [C11]。[N01]
6. 删除只删本批解出的数据库文件，在同批枚举与转换都成功退出、读者回执写出之后 [C08][C09]。[N01]
7. 断线或中断后可续跑，不重做已完成且已核的录制；出故障时只修不涉及标签的构建故障，同机整份重建 [C14]。[N01]

## 2 要做的事

1. 第 0 步：本派发旁的 CLAIMS 回执末行 PASS 且摘要等于你收到的字节；部件摘要与 C01、C06–C12 相符。不符即停。[N01]
2. 第 1 步只读前提（经包装器，每台主机一次）：243 与 241 都能连上；两台的可用空间；243 上压缩包目录在；241 上目标根目录不存在。只报这些，不打开清单。[N01]
3. 写生产脚本与它们的验收计划（每条性质一行，含一个必须通过与一个单字段违规应当被拒的情形；违规情形没被拒的那一行不接受），计划摘要在第一次运行前记下。[N02]
4. 用生产脚本、生产的启动方式与进程布局，在一次性目录里把开发集 3 段录制（55 个锚点，你演练过的那批 [C06]）从解压走到安全键投影；第一步的清单用一份你写的 3 行开发集清单代替，摘要与行数核对按同一代码走。核对结果与你此前的演练一致 [C10][C15]。[N01]
5. 写走查表：真实运行时每一步跑什么（文件:行）、在哪台主机哪个进程、读什么、留下什么状态、能在哪里失败、失败时丢什么、能否续跑；哪些步骤本次演练没有走到。[N01]

## 3 约束

- 不碰任何留出输入：不打开封存切分清单，不读、不列、不解压任何留出录制；sealed 始终禁读禁列 [C16]。[N01]
- 已演练的部件不改；需要改时停下报告。工程问题在这些约束内自行解决，记进报告。[N01]
- 不碰别人的进程与 MPS 服务，不用 sudo；GPU 不用。不打开名字含 truth、真值、sealed、封存、confirmation、judgement 的路径，不打开开发集访问日志。看不懂就经负责人问，不要猜。[N01]

## 4 交付

`T5\cl999_heldout_protected_build_prep\exec_build\`：生产脚本与摘要、验收计划与摘要、第 1 步只读前提的读数、开发集全链演练记录与比对、走查表、报告 `REPORT_CL999B.md`（最前面写演练是否全链走通、没有走到的步骤、第 1 步读数）。交付后停下，由「留出线7b」把关；把关后再写受保护构建的走查与证据清单和运行派发。[N01]

```access
READ   | pc  | T5\cl968_heldout7b_cl965_supp01
READ   | pc  | T5\cl965_heldout7b_apply_entry\exec2
READ   | pc  | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_DRAFT_v3.md
WRITE  | pc  | T5\cl999_heldout_protected_build_prep\exec_build
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 243 | /mnt/disk1/thsxw/unitraj_av2_v1
WRITE  | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/cl999_build_rehearsal
READ   | 241 | /home/thsxw
WRITE  | 241 | /home/thsxw/cl999_build_rehearsal
FORBID | pc  | T5\cl149_seed2_usability_gate
```

```claims
C01 | exec | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s08_job.sh | ddadb637d20a7221481d1e826f3480a3719e7efbcd6337c223354e5c921f2416
C02 | sha | T5\cl996_heldout7b_item08_sizes\exec\REPORT_CL996.md | 7ec7e12c170237960c378fd599650ba7b4a5b343c1468d9848ef5c346c8e4492
C03 | sha | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_SIGNED.md | 14ecc30ad46600b984a77e89b26554b3bd3d8b1878e371c6709e08e9adb04e8a
C04 | sha | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_DRAFT_v3.md | 816d8a181895559d414bc02c273c9560529da8ec8d71855f975a89e69a49e11f
C05 | ruling | T5\cl998_push_7b_approval\OWNER_MESSAGE_2026-12-06_2317.txt | 2 | contains "出受保护构建的 WALK 和 EVIDENCE"
C06 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s06_job.sh | fa669d8a78ec8118288d24b7e1434ef38afa46caae5d7fdd6f8c7b6515bd2d99
C07 | sha | T5\cl965_heldout7b_apply_entry\exec2\enumerate_recordings_v1.py | 35e213f754dc977eeac5f8536681b22de6b202104e276e996992f7b12fff462c
C08 | sha | T5\cl965_heldout7b_apply_entry\exec2\readers_done.py | 120f1f6f719a74d2decdf35007f1217eb53031ad3b9ab261863ab592271f1711
C09 | sha | T5\cl965_heldout7b_apply_entry\exec2\cl965_delete_extracted.py | 4eb518acd82e39e207b706fe8ca5de595c8bd2bb4add825416920f1117f529e2
C10 | sha | T5\cl968_heldout7b_cl965_supp01\GATE_CL968_SUPP08.md | b8058b155b4499457f3968f86f4a17d9bb53c56601c8cc8142b92924e0a4b220
C11 | sha | T5\cl965_heldout7b_apply_entry\exec2\protected_eligibility.py | ecf79acd8b19a201a417cc59d4c33a97ff8d441f27e4eac84aee097ecd64424e
C12 | sha | T5\cl965_heldout7b_apply_entry\exec2\coverage_v1.py | 926efa8a247f4395c522d3b5ae8d1f7aa9c345eabbf9cee62812a6078143f156
C13 | ruling | T5\cl997_heldout7b_approval_package\OWNER_SIGNATURE_7B_2026-12-06_2312.txt | 5 | contains "受保护构建派发里加一句：只报确认侧录制清单的行数，须为 243。"
C14 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 339 | contains "另 631 段未选录制不构建，不拿来替补失败录制。整次构建只用一台机器"
C15 | sha | T5\cl965_heldout7b_apply_entry\GATE_CL965_STAGE2_DELIVERY.md | 02286de389a81ce12e79d797c2341e23bf27a6548c8c0d868198b3cdca220654
C16 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 27 | contains "sealed 始终禁读禁列"
N02 | nonacceptance | the failing cases belong to the executor's own acceptance plan; this dispatch names no failing case itself
N01 | nocode | scope, properties and constraints of the script-writing and dev rehearsal task; the rehearsed job carries the exec claim
```
