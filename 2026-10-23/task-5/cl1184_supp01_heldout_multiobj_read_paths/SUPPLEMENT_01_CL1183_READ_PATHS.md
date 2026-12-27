# 补充 01（对派发 CL1183）：补批 241 上 8 处只读路径，从第 2 步接着做

Tier 1 - 判错的代价：读到另一套模型或环境，无标签前向与账本对不上，要重做；恢复途径：全部只读、不用标签，可重做 [N01]。
Action: read-only

写于 2026-12-14 13:30，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付停报 01 的会话（AutoBot 多对象，留出集准备）[C01]。

SUPERSEDED-OK ssh_log.py 同目录的 ssh_log_cl447_s15.py 是已退役的副本，连接照用原件 [C02]

转发即可执行。收到后直接从派发的第 2 步接着做，不用再等我 [N01]。

## 统筹的差错

派发 CL1183 第 3 步要求用真实模型 [C03]，访问块却漏了模型、环境和绑定文件。停报是对的 [N01]。

## 1 批准

第 1 步收货：停报第 2 节的结果我接受 [C01]。下面 8 行补进派发的访问块，全部只读 [N01]。我把它们和建账本的脚本逐行对过 [C04]：

| 路径 | 建账本时用的 | 结果 |
|---|---|---|
| Python 环境 | 脚本第 26 行 [C05] | 同一处 |
| UniTraj 源码 | 脚本第 27 行 [C06] | 同一处 |
| 三颗检查点 | 脚本第 64–66 行的文件名和摘要 [C07][C08][C09]，第 73 行的目录 [C10] | 同一处；账本头里的摘要也相同 [C11][C12][C13] |
| 三份 `bound_seed2.json` | 脚本用的是自己代码目录里的拷贝 [C14]；拷贝来自 20261007 的代码目录 [C15][C16] | 路径不同，内容相同：开发集多对象配置里三颗登记的是同一个摘要 [C17][C18][C19]，等于拷贝时核的摘要 [C20] |

加载前各算一次摘要：检查点对上表的登记值，三份绑定文件对 f8ef0dcb [C20]；不同就停下报 [N01]。

## 2 免得再为同类事停一次

- 往后还缺**只读的代码或 Python 环境**，而它已经写在建账本脚本 [C04] 或 `code_r3` 的程序里：直接读，在交付里列出路径和出处行，不用停 [N01]。
- 这一条**不包括**：任何含标签的文件、留出 H5 的内容、场景文件、派发访问块里的 FORBID 行 [N01]。碰到这些照旧停下 [N01]。
- 环境和源码目录里不写任何东西：Python 一律带 `-B`，缓存目录指到你自己的根 [N01]。

## 3 时间

你估的 12-15 10:00 我接受 [C21]。其余条款（性质 Q-1 到 Q-10、停下来报的情形、检查纪律 v4 [C22]、交付位置）照派发 CL1183 [C03][N01]。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。

```access
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
READ   | 241 | /home/thsxw/cl131/formal_s20261006/ckpt/epoch=100-b067089d59cd14d7d.ckpt
READ   | 241 | /home/thsxw/cl131/formal_s20261007/ckpt/epoch=100-b32f9d9371c094e85.ckpt
READ   | 241 | /home/thsxw/cl131/formal_s20261008/ckpt/epoch=100-b64f61b32ff894cdf.ckpt
READ   | 241 | /home/thsxw/cl131/formal_s20261006/code/bound_seed2.json
READ   | 241 | /home/thsxw/cl131/formal_s20261007/code/bound_seed2.json
READ   | 241 | /home/thsxw/cl131/formal_s20261008/code/bound_seed2.json
```

```claims
C01 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\STOP01_CL1183_ACCESS_PATHS.md | df51a34d781197618b753779556a1bd3be446f4cdd28c4a1b46884daf41f0a54
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C03 | sha | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\DISPATCH_CL1183_MULTIOBJ_HELDOUT_LABEL_FREE_PREP.md | 697fc48ce8a478c0bc860790f77d0abc9b285650ad746f1ce9129200b01b0374
C04 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\s4_241_main.sh | f0c0d73afa8075d17105248c9efa09bbc1f3b16a54238541cc12081811707fd3
C05 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\s4_241_main.sh | 26 | contains "PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python"
C06 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\s4_241_main.sh | 27 | contains "U=/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch"
C07 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\s4_241_main.sh | 64 | contains "epoch=100-b067089d59cd14d7d.ckpt 84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70"
C08 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\s4_241_main.sh | 65 | contains "epoch=100-b32f9d9371c094e85.ckpt e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645"
C09 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\s4_241_main.sh | 66 | contains "epoch=100-b64f61b32ff894cdf.ckpt 2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381"
C10 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\s4_241_main.sh | 73 | contains "$B/formal_s$s/ckpt/$1"
C11 | line | T5\cl1005_multi_object_autobot_dev\heldout_port\records\H1_READONLY.txt | 42 | contains "84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70"
C12 | line | T5\cl1005_multi_object_autobot_dev\heldout_port\records\H1_READONLY.txt | 43 | contains "e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645"
C13 | line | T5\cl1005_multi_object_autobot_dev\heldout_port\records\H1_READONLY.txt | 44 | contains "2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381"
C14 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\s4_241_main.sh | 72 | contains "--bound-json bound_seed2.json"
C15 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\s1_241_stage.sh.in | 15 | contains "F=/home/thsxw/cl131/formal_s20261007/code"
C16 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\s1_241_stage.sh.in | 41 | contains "$F/bound_seed2.json"
C17 | line | T5\cl1005_multi_object_autobot_dev\code\config_real.json | 42 | contains "f8ef0dcbeb9ed7c8e9edf39d649e6940afca32f4212139b81ed92e97bcd1c0b6"
C18 | line | T5\cl1005_multi_object_autobot_dev\code\config_real.json | 58 | contains "f8ef0dcbeb9ed7c8e9edf39d649e6940afca32f4212139b81ed92e97bcd1c0b6"
C19 | line | T5\cl1005_multi_object_autobot_dev\code\config_real.json | 74 | contains "f8ef0dcbeb9ed7c8e9edf39d649e6940afca32f4212139b81ed92e97bcd1c0b6"
C20 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\s1_241_stage.sh.in | 58 | contains "f8ef0dcbeb9ed7c8e9edf39d649e6940afca32f4212139b81ed92e97bcd1c0b6 bound_seed2.json"
C21 | line | T5\cl1005_multi_object_autobot_dev\heldout_port\STOP01_CL1183_ACCESS_PATHS.md | 46 | contains "预计 12-15 10:00 交付"
C22 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的批准、要求、约束与推断
```
