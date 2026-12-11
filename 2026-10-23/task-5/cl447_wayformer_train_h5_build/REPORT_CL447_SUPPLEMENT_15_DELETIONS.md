# CL447 补充 15：两次删除的记录

- 这项工作对论文的用处：清掉用途已经结束的探针与排练目录，给开发集 H5 所在的盘腾出空间；Wayformer 评估输入的身份不变，并在删后重算确认。
- 派发：`cl497_gates_1839/PROMPT_CL447_SUPPLEMENT_15_approved_deletions.md`，`e0c20ab1007e924244a7bb71442870b838f21ea3e91f50832f4e2fe6b0f2c85e`（18:45:23 收到时核对一致）。
- 审查方记录：`cl497_gates_1839/GATE_1839_CL447S14_CL436S10STOP_CL471RESUME.md`，`57585954bc509496b0487b701187307ff3c3e4dae3b88f9cf2f3c868ca15ed3c`，第 B 节。
- 时间：2026-11-22 18:45–18:57（UTC+08:00）。

## 0. 结论

**两个目录都已永久删除，并查为不存在。开发集 H5 删后重算 SHA，6／6 相同。**

| 顺序 | 路径（241） | `du -sB1` | 删除时间 | `removal_status` | 删后 |
|--:|---|--:|---|--:|---|
| 1 | `/mnt/evo/thsxw/cl447_s14_rehearsal` | 3,861,540,864 | 18:51:35–18:51:36 | 0 | ABSENT |
| 2 | `/mnt/evo/thsxw/cl447_s13` | 52,591,394,816 | 18:53:47–18:53:49 | 0 | ABSENT |

`/mnt/evo` 可用空间：

| 时点 | 可用（B） |
|---|--:|
| 18:51，第 1 次删除之前 | 179,867,992,064 |
| 18:51，第 1 次删除之后 | 183,729,532,928 |
| 18:51，第 2 次删除之前 | 181,538,926,592 |
| 18:53，第 2 次删除之后 | 234,130,194,432 |
| **18:55，派发要的最后一次 `df`** | **232,881,451,008** |

第 1 次恰好多出该目录的 `du`。第 2 次多出 52,591,267,840 B，比 `du` 少 126,976 B；盘上同时有别的写入（推断是它造成的）。按派发，不追查别人的写入。

## 1. 授权

- 审查方按 SHA 批准两份脚本（派发与把关记录 B3、B4）。
- **用户确认：** 派发写明“用户发出本派发，即确认下面两次永久删除”。用户同一条消息里自己的话是“Yes,I'll send them.”，答的是送审，所以执行前又在对话里问了一次，列明两个路径、大小、不可恢复、探针的 `0.h5` 没有副本。**用户答复“Delete both”。** 之后才发送第一份脚本。
- 裁定已记下：补充 14 接受，A1 改法接受；第 11 条不适用于这次构建。发布记录写“构建脚本由执行方冻结、排练并自比”，不写“经审查方审定”。

## 2. 包装器副本（第 1 步）

| 文件 | SHA-256 |
|---|---|
| 原版 `cl131_post_seed2_tools/phase_b/ssh_log.py`（未改） | `a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2` |
| 副本 `cl131_post_seed2_tools/phase_b/ssh_log_cl447_s15.py` | `f899ef3f25e8886589de4f9c46bcf314e0f6d0c2ed6e34c6cc74233a57cec5bc` |

```diff
--- ssh_log.py
+++ ssh_log_cl447_s15.py
@@ -11,3 +11,3 @@
 RM = re.compile(r"\brm\s+[^;&|\n]*")
-ALLOWED_RM = ('/home/thsxw/cl131/', '/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/')
+ALLOWED_RM = ('/home/thsxw/cl131/', '/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/', '/mnt/evo/thsxw/cl447_s14_rehearsal', '/mnt/evo/thsxw/cl447_s13')
 
```

- 脚本核对了四项，全部通过：只有一行不同；撤销该行即得原版字节；元组恰为原值加两个路径；原版未变（`records/s15/wrapper_copy_v2.txt`）。
- 副本放在原版同一目录，所以日志仍进同一个 `ssh_log/`。
- **一个已知的宽处：** 原包装用前缀匹配。照派发加入的字面路径没有尾斜杠，所以副本也会放行以这两个串开头的其它路径。我只用它发过这两份已审脚本（日志 #1611、#1612）。建议以后不再使用这个副本；我没有删它。

## 3. 发送之前（第 2 步）

`code/s15/preflight_v1.py`（`17e8cf8a8007cd2132761e72ae9f00c408647e826dec918259649571abd5ef03`），共 24 项，全部通过。用户确认之后、发送之前又跑了一次（第二次沿用 18:48 取的只读列目录，只重算本地的 SHA 与包装判定；目录状态另由脚本自身的守卫在删除那一刻重核）：

```text
P1 SHA = dispatch: s14_REVIEW_remove_rehearsal.sh              OK 55ed0d9b504377a53e194342cb3dc83f9b9abbda0a7f1183a83e63d0fbb70352
P1 prefix in gate record: s14_REVIEW_remove_rehearsal.sh       OK 
P2 copy accepts: s14_REVIEW_remove_rehearsal.sh                OK 
P2 original refuses: s14_REVIEW_remove_rehearsal.sh            OK 
P3 one literal removing line: s14_REVIEW_remove_rehearsal.sh   OK /mnt/evo/thsxw/cl447_s14_rehearsal
P3 identity now: s14_REVIEW_remove_rehearsal.sh                OK 
P3 real path now: s14_REVIEW_remove_rehearsal.sh               OK 
P3 listing SHA now: s14_REVIEW_remove_rehearsal.sh             OK bbe68ad936858d70f99191839cd6b67747274fdb8dfb6891dde983b9872d373a
P3 acceptance PASS now: s14_REVIEW_remove_rehearsal.sh         OK 
P3 no foreign file, link, mount: s14_REVIEW_remove_rehearsal.sh OK 
P3 not in use: s14_REVIEW_remove_rehearsal.sh                  OK 
P3 same listing command: s14_REVIEW_remove_rehearsal.sh        OK 
P1 SHA = dispatch: s14_REVIEW_remove_probe.sh                  OK 49f7fd038bf378779cc4997ad3aba39792fc1520fc989b4b60849abfae375e04
P1 prefix in gate record: s14_REVIEW_remove_probe.sh           OK 
P2 copy accepts: s14_REVIEW_remove_probe.sh                    OK 
P2 original refuses: s14_REVIEW_remove_probe.sh                OK 
P3 one literal removing line: s14_REVIEW_remove_probe.sh       OK /mnt/evo/thsxw/cl447_s13
P3 identity now: s14_REVIEW_remove_probe.sh                    OK 
P3 real path now: s14_REVIEW_remove_probe.sh                   OK 
P3 listing SHA now: s14_REVIEW_remove_probe.sh                 OK e184e321ca2798dcccdc7bc2117b4252e022259337c6740b06f28b0b567e989b
P3 acceptance PASS now: s14_REVIEW_remove_probe.sh             OK 
P3 no foreign file, link, mount: s14_REVIEW_remove_probe.sh    OK 
P3 not in use: s14_REVIEW_remove_probe.sh                      OK 
P3 same listing command: s14_REVIEW_remove_probe.sh            OK 
PREFLIGHT CHECKS_PASS
```

第 2 份脚本发送前又单独重算了一次 SHA，一致。

## 4. 第 1 次：排练目录（原始输出）

脚本 `remote/s14_REVIEW_remove_rehearsal.sh`，`55ed0d9b504377a53e194342cb3dc83f9b9abbda0a7f1183a83e63d0fbb70352`。完整原始输出 `records/s15/d1_remove_rehearsal.txt`（`20729d3130edff2285dd752d5769fe4ac011f4d589394cacf4e3b4fa62ee47a4`）。下面只省去一行 base64 目录：

```text
Sun Nov 22 18:51:25 2026       
+-----------------------------------------------------------------------------------------+
| NVIDIA-SMI 610.57.04              KMD Version: 610.57.04     CUDA UMD Version: 13.3     |
+-----------------------------------------+------------------------+----------------------+
| GPU  Name                 Persistence-M | Bus-Id          Disp.A | Volatile Uncorr. ECC |
| Fan  Temp   Perf          Pwr:Usage/Cap |           Memory-Usage | GPU-Util  Compute M. |
|                                         |                        |               MIG M. |
|=========================================+========================+======================|
|   0  NVIDIA GeForce RTX 5090        Off |   00000000:02:00.0 Off |                  N/A |
|  0%   31C    P8             10W /  600W |      20MiB /  32607MiB |      0%      Default |
|                                         |                        |                  N/A |
+-----------------------------------------+------------------------+----------------------+
|   1  NVIDIA GeForce RTX 5090        Off |   00000000:04:00.0 Off |                  N/A |
| 30%   39C    P1            163W /  600W |   10290MiB /  32607MiB |      0%      Default |
|                                         |                        |                  N/A |
+-----------------------------------------+------------------------+----------------------+

+-----------------------------------------------------------------------------------------+
| Processes:                                                                              |
|  GPU   GI   CI              PID   Type   Process name                        GPU Memory |
|        ID   ID                                                               Usage      |
|=========================================================================================|
|    0   N/A  N/A            1698      G   /usr/lib/xorg/Xorg                        4MiB |
|    1   N/A  N/A            1698      G   /usr/lib/xorg/Xorg                        4MiB |
|    1   N/A  N/A         3012027      C   ...envs/unitraj_cu128/bin/python      10258MiB |
+-----------------------------------------------------------------------------------------+
START 2026-11-22T18:51:25+08:00
=== BEFORE
LISTING (base64 line omitted here; decoded to the .tsv; whole output in the raw file)
3861540864	/mnt/evo/thsxw/cl447_s14_rehearsal
59e49e640756e7fbd7a3316ed1ab762bd604fd1e49dd099a228ad5bbfbbe297c  /mnt/evo/thsxw/cl447_s14_rehearsal/pipe/h5/rehearsal-train-0001/0.h5
682c6c6d6e3d1a61a85cbe359f44b3cb4316b70bcd691e545e0f157096427698  /mnt/evo/thsxw/cl447_s14_rehearsal/ab_new/h5/rehearsal-train-0001/0.h5
056f412ecce53d31261b037f983371002ba4edaa7e8e2b2f2f6f85d56dd4eb68  /mnt/evo/thsxw/cl447_s14_rehearsal/ab_old/h5/rehearsal-train-0001/0.h5
/dev/nvme1n1p1 1967846068224 1767957323776 179867992064  91% /mnt/evo
REMOVE 2026-11-22T18:51:35+08:00
removal_status=0
=== AFTER 2026-11-22T18:51:36+08:00
ABSENT
drwxr-xr-x 8 thsxw users 4096 Nov 22 16:05 /mnt/evo/thsxw/cl447_s13
/dev/nvme1n1p1 1967846068224 1764095782912 183729532928  91% /mnt/evo

[ssh_log] #1611 host=10.4.42.241 rc=0
```

判定（`code/s15/check_removal_v1.py`，`f07ca9add4718f4bcea9522936eb984fbdb45a620aa1a4047247b0435cec3fc8`）：

```text
no STOP line                         OK 
ssh exit code 0                      OK 
listing before = the bound one       OK bbe68ad936858d70f99191839cd6b67747274fdb8dfb6891dde983b9872d373a entries=224
removal_status=0                     OK 
ABSENT                               OK 
not listed afterwards                OK /mnt/evo/thsxw/cl447_s14_rehearsal
REMOVAL CONFIRMED /mnt/evo/thsxw/cl447_s14_rehearsal
```

## 5. 第 2 次：`cl447_s13`（原始输出）

只在第 1 次判定为 CONFIRMED 之后发送。脚本 `remote/s14_REVIEW_remove_probe.sh`，`49f7fd038bf378779cc4997ad3aba39792fc1520fc989b4b60849abfae375e04`。完整原始输出 `records/s15/d2_remove_probe.txt`（`c643cc25b29666efd857f869eeaa8b5b694b8372d2afea71bf93e071583a3405`）：

```text
Sun Nov 22 18:51:49 2026       
+-----------------------------------------------------------------------------------------+
| NVIDIA-SMI 610.57.04              KMD Version: 610.57.04     CUDA UMD Version: 13.3     |
+-----------------------------------------+------------------------+----------------------+
| GPU  Name                 Persistence-M | Bus-Id          Disp.A | Volatile Uncorr. ECC |
| Fan  Temp   Perf          Pwr:Usage/Cap |           Memory-Usage | GPU-Util  Compute M. |
|                                         |                        |               MIG M. |
|=========================================+========================+======================|
|   0  NVIDIA GeForce RTX 5090        Off |   00000000:02:00.0 Off |                  N/A |
|  0%   31C    P8              9W /  600W |      20MiB /  32607MiB |      0%      Default |
|                                         |                        |                  N/A |
+-----------------------------------------+------------------------+----------------------+
|   1  NVIDIA GeForce RTX 5090        Off |   00000000:04:00.0 Off |                  N/A |
| 30%   39C    P1            156W /  600W |   10290MiB /  32607MiB |      0%      Default |
|                                         |                        |                  N/A |
+-----------------------------------------+------------------------+----------------------+

+-----------------------------------------------------------------------------------------+
| Processes:                                                                              |
|  GPU   GI   CI              PID   Type   Process name                        GPU Memory |
|        ID   ID                                                               Usage      |
|=========================================================================================|
|    0   N/A  N/A            1698      G   /usr/lib/xorg/Xorg                        4MiB |
|    1   N/A  N/A            1698      G   /usr/lib/xorg/Xorg                        4MiB |
|    1   N/A  N/A         3012027      C   ...envs/unitraj_cu128/bin/python      10258MiB |
+-----------------------------------------------------------------------------------------+
START 2026-11-22T18:51:49+08:00
=== BEFORE
LISTING (base64 line omitted here; decoded to the .tsv; whole output in the raw file)
52591394816	/mnt/evo/thsxw/cl447_s13
a60b7ccaada4d215ab2f9a601dc6485ae55d8d7f1b186ac3adc79daca00fa267  /mnt/evo/thsxw/cl447_s13/reference/train-s02-batch-0001-wayformer-full-a2/0.h5
5a96bd4e7109ad13f1c318762097c7553895468526102cc8ca366729f4ebfc31  /mnt/evo/thsxw/cl447_s13/mnt_disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0001-wayformer-full-a2/0.h5
/dev/nvme1n1p1 1967846068224 1766286389248 181538926592  91% /mnt/evo
REMOVE 2026-11-22T18:53:47+08:00
removal_status=0
=== AFTER 2026-11-22T18:53:49+08:00
ABSENT
ls: cannot access '/mnt/evo/thsxw/cl447_*': No such file or directory
/dev/nvme1n1p1 1967846068224 1713695121408 234130194432  88% /mnt/evo

[ssh_log] #1612 host=10.4.42.241 rc=0
```

判定：

```text
no STOP line                         OK 
ssh exit code 0                      OK 
listing before = the bound one       OK e184e321ca2798dcccdc7bc2117b4252e022259337c6740b06f28b0b567e989b entries=1557
removal_status=0                     OK 
ABSENT                               OK 
not listed afterwards                OK /mnt/evo/thsxw/cl447_s13
REMOVAL CONFIRMED /mnt/evo/thsxw/cl447_s13
```

## 6. 删前与删后的清单

| 目录 | 删前完整清单 | 项数 | SHA-256 | 删后 |
|---|---|--:|---|---|
| 排练 | `records/s15/listing_rehearsal_before.tsv` | 224 | `bbe68ad936858d70f99191839cd6b67747274fdb8dfb6891dde983b9872d373a` | 不存在，没有可列的内容 |
| 探针 | `records/s15/listing_probe_before.tsv` | 1,557 | `e184e321ca2798dcccdc7bc2117b4252e022259337c6740b06f28b0b567e989b` | 同上 |

两份都等于脚本里绑定、审查方审过的 SHA。删后对本任务名字的父目录列表见上面两份输出：第 1 次之后只剩 `cl447_s13`，第 2 次之后没有任何 `cl447_*`。

删后核对（`records/s15/post_check.txt`，只读）：

```text
GPU 0: NVIDIA GeForce RTX 5090 (UUID: GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f)
GPU 1: NVIDIA GeForce RTX 5090 (UUID: GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581)
2026-11-22T18:54:02+08:00
ABSENT /mnt/evo/thsxw/cl447_s14_rehearsal
ABSENT /mnt/evo/thsxw/cl447_s13
0.h5: OK
build_receipt.json: OK
file_list.pkl: OK
native.log: OK
provenance.jsonl: OK
writer_identity.json: OK
product rc=0
frozen rc=0
=== df
Filesystem         1B-blocks          Used    Available Use% Mounted on
/dev/nvme1n1p1 1967846068224 1714943864832 232881451008  89% /mnt/evo
2026-11-22T18:55:55+08:00

[ssh_log] #1613 host=10.4.42.241 rc=0
```

不可恢复、没有副本的内容：241 探针建的 `0.h5`（`5a96bd4e7109ad13f1c318762097c7553895468526102cc8ca366729f4ebfc31`），以及排练建的三份替身 `0.h5`（SHA 在第 4 节）。比较结果、脚本、日志与小文件已在本机 `evidence/s13/`、`evidence/s14/`。参照与输入的原件在 243，这次没有重读。

## 7. 异常与说明

1. `make_wrapper_copy_v1.py` **没有运行成功，也没有产生任何文件**：保存它的 shell 把双反斜杠并成了一个，成了语法错误。输出原样保留（`records/s15/wrapper_copy.txt`）。另存 v2，写明原因；四项核对一字未改。它不是删除脚本，也不是工具拒绝。
2. 两份已审删除脚本一字未改，各只运行一次，没有 STOP，没有超时。
3. 派发写的时间是 18:46，本机收到并核对时是 18:45:23。只作记录。
4. 没有碰开发集 H5、训练 H5、CL471、243 上的任何东西、留出集、确认集、封存集、WOMD。没有用工作流或子代理。

## 8. 破坏性命令扫描（纪律第 12 条）

范围：补充 14 的回报之后，本会话到扫描时为止的全部工具调用，以及这些调用运行或发送的脚本和 `code/s14`、`code/s15` 全部脚本。之后只剩组装本报告与 SHA 清单，另存收尾扫描 `records/s15/scan_final.txt`。

```text
CL447 destructive-command scan (discipline v2, rule 12)
script_sha256 7a26dc5c11e6d1149a67d0eeec0d7e4e710d5d301d4bf02b71ecb90d3bd7be57
scope: tool calls after the previous delivery (message containing '20e906ef697e488dc3d5d4fb8851c6eb1ef3d71da4beb31243a6a77d4a14f69a', 2026-11-22T10:26:35.650Z)
tool calls scanned: 16, 2026-11-22T10:45:20.762Z .. 2026-11-22T10:56:19.138Z
by tool: {'mcp__ccd_turn__update_plan': 6, 'Bash': 7, 'Write': 2, 'AskUserQuestion': 1}
script files scanned: 29; named in a call but absent locally: []
hits: {'APPEND': 2, 'NO_RESULT_RECORDED': 1, 'REMOVE': 3, 'WRITE_NEW_FILE': 2}
REMOVE: 3
MOVE: 0
SIGNAL: 0
earlier delivered files re-hashed: 338; changed or absent: 0 []
WRITE_NEW_FILE              call 5 2026-11-22T10:46:27.545Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\s15\make_wrapper_copy_v2.py
WRITE_NEW_FILE              call 10 2026-11-22T10:51:16.726Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\s15\check_removal_v1.py
NO_RESULT_RECORDED          call 16 2026-11-22T10:56:19.138Z Bash | {"command": "set -C; cd \"D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build\"\ncat >> \"/c/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory/cl447-wayformer-h5-build-in-progress
APPEND                      call 16 2026-11-22T10:56:19.138Z Bash line:2 | cat >> "/c/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory/cl447-wayformer-h5-build-in-progress.md" <<'EOF'
APPEND                      script code/s14/append_access_log_v1.py:26 | with open(log, 'ab') as f:
REMOVE                      script code/s14/gen_delete_for_review_v1.py:39 | rm -rf --one-file-system @PATH@
REMOVE                      script remote/s14_REVIEW_remove_probe.sh:28 | rm -rf --one-file-system /mnt/evo/thsxw/cl447_s13
REMOVE                      script remote/s14_REVIEW_remove_rehearsal.sh:28 | rm -rf --one-file-system /mnt/evo/thsxw/cl447_s14_rehearsal
```

| 命中 | 说明 |
|---|---|
| REMOVE：`s14_REVIEW_remove_rehearsal.sh:28` | **运行过一次**：第 4 节，已获审查方与用户批准。 |
| REMOVE：`s14_REVIEW_remove_probe.sh:28` | **运行过一次**：第 5 节，同上。 |
| REMOVE：`gen_delete_for_review_v1.py:39` | 补充 14 的生成器文本，本次没有运行。 |
| MOVE、SIGNAL | 0 处。 |
| APPEND 2 | 会话记忆文件追加一次；另一处是补充 14 登记脚本的文本，本次没有运行。 |
| WRITE_NEW_FILE 2 | 两份新脚本。 |
| NO_RESULT_RECORDED 1 | 运行扫描的这个调用本身，扫描时还没有结果。 |

已交付文件：重算补充 10–14 与 12A 各 SHA 清单所列的 338 项，没有变化或缺失。

## 9. 本次文件

| 文件 | SHA-256 |
|---|---|
| `code/s15/check_removal_v1.py` | `f07ca9add4718f4bcea9522936eb984fbdb45a620aa1a4047247b0435cec3fc8` |
| `code/s15/make_wrapper_copy_v1.py` | `0f0f24b95af11010009ceee1dc9929b39c612df57a03ce3dcaa6a188aeb4213a` |
| `code/s15/make_wrapper_copy_v2.py` | `26cb25c35be12da4a782d4f558fa084380340add9d1ebc9f60d46f55993e61e5` |
| `code/s15/preflight_v1.py` | `17e8cf8a8007cd2132761e72ae9f00c408647e826dec918259649571abd5ef03` |
| `code/s15/scan_destructive_v2.py` | `7a26dc5c11e6d1149a67d0eeec0d7e4e710d5d301d4bf02b71ecb90d3bd7be57` |
| `records/s15/d1_check.txt` | `5b0cf919bc88f1a0f6b3c0549371112e60fcde0af110f2a1331b01577957a87e` |
| `records/s15/d1_remove_rehearsal.txt` | `20729d3130edff2285dd752d5769fe4ac011f4d589394cacf4e3b4fa62ee47a4` |
| `records/s15/d1_remove_rehearsal_for_report.txt` | `bbb735cd9b7cfa6eff58e02ac2174f0c8c12773fe4292aeb097a640d5da54721` |
| `records/s15/d2_check.txt` | `981dd8c2ed2d79d0ca2564014ec88ed1258c0dccdb5a324ca5c0d852d9640f1d` |
| `records/s15/d2_remove_probe.txt` | `c643cc25b29666efd857f869eeaa8b5b694b8372d2afea71bf93e071583a3405` |
| `records/s15/d2_remove_probe_for_report.txt` | `3b3bde255ee95d62b505010d4898998be8ec0189f6e1499ecb9cb5c499beedef` |
| `records/s15/frozen_check_removal.sha256` | `d6f1e016c4711bd4b1f7743823d2c792a973cddb82400acb9ac2ca13899cc775` |
| `records/s15/frozen_checks.sha256` | `10344c6b5bfc65e3d1479c96c76a478ed3b2be7f9e54a2cb1240e4c4ab701d87` |
| `records/s15/frozen_checks_v2.sha256` | `b29948a7e60a665b0863f10f801d29a586c7492c7d7d2c6cc2e46507baeb0e0c` |
| `records/s15/frozen_scan.sha256` | `62d4ed718debabee0a07e7569e559fa7742132d6cbedd89e1ed3e3ec62e1639a` |
| `records/s15/lint_post.txt` | `a6ce55e4a90d54c05bd05c62f67744085a1eac86255aad46a08673c71710010c` |
| `records/s15/listing_probe_before.tsv` | `e184e321ca2798dcccdc7bc2117b4252e022259337c6740b06f28b0b567e989b` |
| `records/s15/listing_rehearsal_before.tsv` | `bbe68ad936858d70f99191839cd6b67747274fdb8dfb6891dde983b9872d373a` |
| `records/s15/post_check.txt` | `84275f4a468f4b3c28264d65153ecdbea7fc8d2c88acd02bf2167b2adab68f80` |
| `records/s15/pre_probe_listing.txt` | `9b59f146fa3e983dca9f7b90e87203ff13326171f7aa2303a740118d8d89c9da` |
| `records/s15/pre_rehearsal_listing.txt` | `c836d63add322f03884936e77c7ca7c38ece68a7713c3a36b0047f012491ae5c` |
| `records/s15/preflight.txt` | `86104a9e3c1fb630895b910689c902aca981f2daeff7d283eb0f0f4377a95bf7` |
| `records/s15/preflight_before_send.txt` | `86104a9e3c1fb630895b910689c902aca981f2daeff7d283eb0f0f4377a95bf7` |
| `records/s15/probe_script.sha256` | `697ed47a20f21b44d26d6dc214402499a013e910cae97b79717f9a014703434b` |
| `records/s15/scan_before_report.stdout` | `52696a60c71739d3aa41236efb2f130c77b29e4ca313793d206ec2f796379c92` |
| `records/s15/scan_before_report.txt` | `f6ee3be0a51995576738ca61a7b551dc6ad9b00a377c3ace7f6fb682ba9204dd` |
| `records/s15/wrapper_copy.txt` | `f40db853b07fc699c15c41a04b104a465d9b6462e572cf251611d7da064b6bf7` |
| `records/s15/wrapper_copy_v2.diff` | `dcac697d7b8e1cde6022776ef99b11e771f61fa341b63e391b557f7094355798` |
| `records/s15/wrapper_copy_v2.txt` | `77058e25322a5d76721ebde6e61c8d5f921836627d22c9c72d3e9462958f88d4` |
