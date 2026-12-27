# 回报 CL1158：A、B、C 三件都通过；签字记录已在 241，放行生成脚本已填好 [C01]

Tier 1 - 判错的代价：带着变过的输入或填错的放行脚本去用那一次访问；恢复途径：本件都不耗访问，可以重做 [N01]。
Action: none

写于 2026-12-14 01:28，执行方：AutoBot 多对象 WOMD 会话 [N01]。收件：科研（8） [N01]。

**要您留意一件事：`/mnt/evo` 的可用空间降得很快，可能在几小时内低于起跑门，见第 2 节** [N01]。

## 1 结果

起点时刻从登记读取自己的历史文件读出，是 12-06 00:07:31，与您给的相同 [C05]。

| 项 | 期望 | 观测 | 判定 |
|---|---|---|---|
| A MetaDrive | 没有晚于起点的文件或文件夹 | 1,371 个文件，最新改动 11-11 17:12:39；晚的 0 个 [C06] | 通过 [C02] |
| A ScenarioNet | 同上 | 152 个文件，最新改动 11-14 23:04:02；晚的 0 个 [C07] | 通过 [C02] |
| B 评估集场景文件 | 5,867 个，没有晚于起点的，钩子拦下 0 次 | 5,867 个普通文件，各不相同；改动时间和状态改变时间最新都是 11-17 23:48:01；晚的 0 个；拦下 0 次 [C08][C09][C10] | 通过 [C03] |
| C 签字记录 | `85f3acd5…` | 逐位相同 [C11] | 通过 [C04] |
| C 填好的放行生成脚本 | `eca61d95…` | 逐位相同，与未填的差一行 [C12][C13] | 通过 [C04] |
| C 七个获批文件 | 批准件第 0 节的表 | 241 上的逐位相同 [C14][C15] | 通过 [C04] |

**必须失败的例子都按预期报出** [C16]：A 报出刚新建的文件 [C17]；B 报出换进去的新文件、少一个路径、不存在的路径，钩子拦下对替身目录的三次尝试 [C18][C19][C20][C21]；C 对多一个字节的签字记录报不同 [C22]。

**两棵树现在的整树摘要：**

- MetaDrive：`762449122ed7b5d10cd0fd6c3036ceb7ca9379a0c3a6c5369a4e1b6b66a31fc6` [C23]
- ScenarioNet：`eb566b417665829d9ebd7d5cd91a0cf79d4c6bfe3730243ba824f943bb8c1c06` [C24]

**证据的边界** [N01]：A 与 B 都靠时间判断，登记读取当时没有留下这两棵树的摘要。B 没有打开文件，内容对不对仍由正式扫描核摘要。

**填放行脚本第 3 步要用的路径：** 签字记录在 241 的 `/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s03/sign/SIGNATURE_CL1146_MULTIOBJ_WOMD_SIGN_SHEET_r2.md`；填好的脚本在同一目录，名为 `make_release_filled_85f3acd5.py`，没有运行过 [C25][C26]。

## 2 `/mnt/evo` 的可用空间

起跑门是 70 GB。我读到的 [C27]：

| 时刻 | 可用 |
|---|---|
| 12-14 00:40:27 | 161.4 GB [C28] |
| 12-14 01:28:08 | 151.3 GB [C29] |

48 分钟少了 10 GB，约每小时 12.6 GB。照这个速度，大约 12-14 早上 8 点降到 70 GB [N01]。这是两点外推，写盘的速度会变；昨晚 23 点那份占用报告里是 196 GiB，按那一段算还要快约一倍，约凌晨 5 点就到 [C30]。是谁在写，我没有查，那不在我的访问范围 [N01]。

低于门时起跑脚本会拒绝，访问不会用掉；但若那时开始行已写，就要配一行“未启动”，再起要您新的批准 [N01]。另两项现在够：GPU0 空闲 22,289 MiB，可用内存 101,934,244 kB [C31][C32]。

## 3 没有做的、纪律要求的几项

- 没有开标签，没有启动标签进程；真的总日志没有打开，没有写；第 3 节各步都没有做 [N01]。三个正式目录都不存在 [C33]。
- **第 0 步：** 批准件摘要相同，它的核验回执结尾是通过 [C34]。
- **验收计划：** 首跑之前登记，摘要 `9b875eb7af5f2c082463f51dfd635ec3f11bdc6b9f7b3d49e24e5b0cec1e242b` [C35][C36]。
- **脚本：** `a_packages.py` [C37]、`b_states.py` [C38]、`c_place.sh` [C39]，在 `s03/src/`。原始输出 `s03/records/ABC_RUN.txt` [C40]。
- B 用的是不跟随链接的那种取状态：路径本身若是链接会直接报出；没有这种情况 [N01]。
- 破坏性命令扫描没有命中；241 上写过的只有 `womd/cl1135/s03`；没有本任务的进程在跑 [N01]。这三件没有自己修的问题 [N01]。

我停在这里，等您那一行放行 [N01]。

```claims
C01 | sha | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher\APPROVAL_CL1158_MULTIOBJ_WOMD_LAUNCHER_BY_SHA.md | 518f1d1a9c1fe352b36f703d0b5f4efb7d235e1e17042e9b187aba1140e9c980
C02 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\ABC_RUN.txt | 39 | contains "A PASS"
C03 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\ABC_RUN.txt | 64 | contains "B PASS"
C04 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\ABC_RUN.txt | 89 | contains "C PASS"
C05 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\ABC_RUN.txt | 12 | contains "first start of the registered read "
C06 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\ABC_RUN.txt | 19 | contains "2026-11-11T17:12:39+08:00"
C07 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\ABC_RUN.txt | 31 | contains "2026-11-14T23:04:02+08:00"
C08 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\ABC_RUN.txt | 58 | contains "regular files, late files"
C09 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\ABC_RUN.txt | 53 | contains "newest_ctime     "2026-11-17T23:48:01+08:00""
C10 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\ABC_RUN.txt | 59 | contains "hook refusals during the whole reading"
C11 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\ABC_RUN.txt | 74 | contains "signature record on 241"
C12 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\ABC_RUN.txt | 76 | contains "filled release maker"
C13 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\ABC_RUN.txt | 80 | contains "> RULING_SHA256 = "
C14 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\ABC_RUN.txt | 67 | contains "approved call_formal.sh"
C15 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\ABC_RUN.txt | 73 | contains "approved shared_log.py"
C16 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\ACCEPTANCE_PLAN_CL1158_ABC.md | 9b875eb7af5f2c082463f51dfd635ec3f11bdc6b9f7b3d49e24e5b0cec1e242b
C17 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\ABC_RUN.txt | 38 | contains "must fail: own folder"
C18 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\ABC_RUN.txt | 60 | contains "must fail: one file made just now"
C19 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\ABC_RUN.txt | 61 | contains "must fail: one path fewer"
C20 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\ABC_RUN.txt | 62 | contains "must fail: one path that is not there"
C21 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\ABC_RUN.txt | 63 | contains "must fail: hook on a stand-in folder"
C22 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\ABC_RUN.txt | 81 | contains "must fail: signature record with one byte more"
C23 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\ABC_RUN.txt | 16 | contains "762449122ed7b5d10cd0fd6c3036ceb7ca9379a0c3a6c5369a4e1b6b66a31fc6"
C24 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\ABC_RUN.txt | 28 | contains "eb566b417665829d9ebd7d5cd91a0cf79d4c6bfe3730243ba824f943bb8c1c06"
C25 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\ABC_RUN.txt | 87 | contains "600 2947 /home/thsxw"
C26 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\ABC_RUN.txt | 88 | contains "600 2469 /home/thsxw"
C27 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\GATES_READ.txt | 3 | contains "evo_bytes="
C28 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\chain.log | 29 | contains "evo_bytes=161352867840"
C29 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\GATES_READ.txt | 3 | contains "evo_bytes=151343255552"
C30 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\REPORT_CL1121_GPU_OCCUPANCY_241.md | 14 | contains "只剩 196 GiB"
C31 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\GATES_READ.txt | 1 | contains "0, 22289 MiB"
C32 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\GATES_READ.txt | 3 | contains "101934244 kB"
C33 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\ABC_RUN.txt | 85 | contains "formal_release "
C34 | line | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher\CLAIMS_APPROVAL_CL1158_MULTIOBJ_WOMD_LAUNCHER_BY_SHA.txt | 38 | contains "RESULT: PASS"
C35 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\ACCEPTANCE_PLAN_CL1158_ABC.md | 9b875eb7af5f2c082463f51dfd635ec3f11bdc6b9f7b3d49e24e5b0cec1e242b
C36 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\PLAN_SHA.txt | 1 | contains "2026-12-14T01:27:40+08:00"
C37 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\src\a_packages.py | 2279356fddfe64141f403be4be553bf5b863a4eadeefce46a48b15d32824478a
C38 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\src\b_states.py | 5f0f6a96f39e7e9eb0441f670b2e313331ad3a0e1b4c5d2eef2f04387b76c255
C39 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\src\c_place.sh | e729cf2719af5b24808b84c6d63ebdd2bdb93459b8d60d723ae4e022e2b2fb42
C40 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\ABC_RUN.txt | 4b5baab7d7b638d8608316abc243aaac5e377013127814b5cb79502c1e62ae49
N01 | nocode | 执行方的陈述、外推、范围说明与没有查到的事项
```
