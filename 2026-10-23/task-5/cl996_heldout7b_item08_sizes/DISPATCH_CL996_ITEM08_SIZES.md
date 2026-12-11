# 派发 CL996：7b 第 8 项实测（241、243 上 dev 同类文件的字节数）与 GitHub 收到 e552bae0 的时刻

Tier 0 - 只读；写错的代价是 7b 第 8 项预算定错，或多花一次 SSH；恢复途径：重读一次。不改任何服务器状态。
Action: read-only ssh_log.py [C01]
写于 2026-12-06 21:47，会话「留出线7b」。收件方：执行了 CL995 推送、交付 `T5\cl995_push_blindfit_seals\REPORT_CL995_PUSH.md` 的执行会话 [C02]。依据：第 8 项草稿把几项大小留到 7b 实测，由执行方读 dev 同类文件的字节数（无标签元数据）[C03]。负责人 21:41 原话：“241，243 已恢复，SSH 次数尽量少”，并要“顺带从远端读一次 GitHub 收到 e552bae0 的时间” [C10]。

输入：下列路径的元数据。写出：本机一份报告与两份 SSH 记录。下游：第 8 项定稿与 7b 批准包。花费：每台主机一次 SSH，无 GPU，不读任何标签或真值内容。[N01]

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用的变体，不是取代关系，理由同 CL984 派发

```access
READ   | pc  | T5\cl996_heldout7b_item08_sizes
READ   | pc  | T5\cl972_heldout7b_blindfit_prelaunch\CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_DRAFT.md
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | pc  | T5\cl996_heldout7b_item08_sizes\exec\*
READ   | 241 | /home/thsxw/cl131/formal_s20261006/ledger
READ   | 241 | /home/thsxw/cl131/formal_s20261007/ledger
READ   | 241 | /home/thsxw/cl131/formal_s20261008/ledger
READ   | 241 | /home/thsxw/cl131/formal_s20261007/cache_v2
READ   | 241 | /home/thsxw/cl131/policy_pipeline_v1_0/features
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1
READ   | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/task_D_dev_anchors_2026-10-23_v1
READ   | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/cl968_rehearsal/out_h0_a
```

## 1 要读的量

每台主机只连一次，经包装器 [C01]。先执行 `nvidia-smi` 与 `free -g`，然后在同一次连接里读完下表。只用 `du -sb`、`find <目录> -type f | wc -l`、`df -B1`，以及读账本自己头文件里的行数字段；不列文件名，不打开任何数据内容。[N01]

| 草稿表 # | 主机 | 路径 | 要的量 |
|---|---|---|---|
| #1 留出场景 | 243 | dev 场景目录 [C04] | 总字节、文件数、所含录制数（目录结构能直接给出时才报，给不出写“未得”） |
| #1 留出场景 | 243 | 演练转换输出（3 个录制、55 个键；已有记录 224,799,773 字节 [C11]，复读一次核对）[C05] | 总字节、文件数 |
| #2 留出 H5 | 241 | dev H5 目录 [C06] | 总字节、文件数 |
| #3 决策时缓存与 F0 | 241 | 缓存目录与特征目录 [C07][C08] | 各自总字节 |
| #4 无标签动作账本 | 241 | 三个系统的账本目录 [C09] | 各自总字节；各自的动作行数（取账本头文件里记的行数，不数数据文件） |
| 预算 | 241、243 | `/home`、`/mnt/evo`、`/mnt/disk1` | `df -B1` 的大小、已用、可用 |

草稿表里的 #5 至 #8 不用读：#5 已有交接物字节数，#6 至 #8 由我按动作行数与窗口数推算 [C03]。

## 2 GitHub 收到时刻

在本机，只有当 `gh` 已经装好并已登录时，执行 `gh api repos/YatmingLuk/agent-selection-audit-registrations/activity`，取其中 after 为 `e552bae008d7974fd07dac318ab85fe31464300f` 那一条的时刻，原样记下。也报 f21c9935 与 ef4f62c8 两条（它们是 7b 第 5 项要引用的 MTR 两次推送）。`gh` 不在或未登录：写“未得”，不另想办法。不新建 token，不读凭据存储，不把凭据写进任何文件或输出。[N01]

## 3 约束

- 只读。不在服务器上写任何文件，不改权限，不碰别人的进程与 MPS 服务，不用 sudo。[N01]
- 不打开、不列出名字含 truth、真值、sealed、封存、confirmation、judgement 的路径；不读留出集的任何文件；不打开开发集访问日志；不进盲终拟合的封存目录。[N01]
- 一次连接没读完（超时、断线）：可以再连一次补读缺的量，报告里写明。SSH 失败两次即停，报告已得的部分。[N01]
- 看不懂就经负责人问，不要猜。[N01]

## 4 交付

`T5\cl996_heldout7b_item08_sizes\exec\REPORT_CL996.md`：最前面一张表，列第 1 节每个量的数值、命令、SSH 记录号与读数时刻；第 2 节的时刻或“未得”；两份 SSH 记录的路径。[N01]

```claims
C01 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C02 | sha | T5\cl995_push_blindfit_seals\REPORT_CL995_PUSH.md | 9505dcd425fa683ee2ec2ce1d44a5913647fce92e83ed61d9cf47c41dc249257
C03 | sha | T5\cl972_heldout7b_blindfit_prelaunch\CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_DRAFT.md | 863a0451304b9313aaeb2c0a06ad27edf9b7eb91e5dff6aa44863356e6a885a7
C04 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 226 | contains "task_D_dev_anchors_2026-10-23_v1"
C05 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r17_243_console.txt | 41 | contains "cl968_rehearsal/out_h0_a/"
C06 | line | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261006.json | 103 | contains "/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5"
C07 | line | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261006.json | 76 | contains "/home/thsxw/cl131/formal_s20261007/cache_v2"
C08 | line | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261006.json | 82 | contains "/home/thsxw/cl131/policy_pipeline_v1_0/features"
C09 | line | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261006.json | 96 | contains "/home/thsxw/cl131/formal_s20261006/ledger"
C10 | ruling | T5\cl996_heldout7b_item08_sizes\OWNER_MESSAGE_2026-12-06_2141.txt | 2 | contains "241，243 已恢复，SSH 次数尽量少"
C11 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP06.md | 41 | contains "out_h0_a 与 out_h0_b 各 224799773 字节"
N01 | nocode | scope, steps and constraints of a read-only metadata reading; the SSH wrapper carries the exec claim
```
