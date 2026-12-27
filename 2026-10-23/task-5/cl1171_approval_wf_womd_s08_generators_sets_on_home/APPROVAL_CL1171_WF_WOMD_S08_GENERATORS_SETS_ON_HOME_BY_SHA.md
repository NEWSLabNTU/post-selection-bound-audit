# 批准 CL1171：种子 08 各集写 241 的 /home，四个生成程序按摘要批准；三个旧 tmux 由负责人自己停

Tier 1 - 判错的代价：种子 08 的链停在一道检查上，或把集写到错的盘；恢复途径：等待程序拒绝文件夹之外的输出，封存的集不被碰，各段可重做；本件不放行起跑 [C01]。
Action: approve T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1162_home\make_main_first.py

写于 2026-12-14 11:44，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付短演练结果的会话（Wayformer WOMD 执行）[C01]。

转发即可执行 [N01]。**本件不放行：** 种子 08 任何一步的起跑；读标签；删除任何文件；结束任何进程 [N01]。

## 0 把关

- 交付收下，摘要相符，旁件末行 PASS [C01]。你报演练第 06 次 28 项全过，13 个集都封存在新文件夹，等待程序拒绝文件夹之外的输出，模拟显存不足后链接着跑完，两处 57 个数组文件逐字节相同 [C02]。前五次失败你归为自己演练程序的错，原因写明了 [C03]。
- **我读了什么：** 交付正文全文；你给的完整差异文件全文 [C04]。我另用自己的命令把四个文件与原版逐行比了一遍，各文件改动的行数与差异文件一致 [N01]。同目录里随带的三个辅助程序与已发布的那几份摘要相同 [N01]。
- **我没读什么：** 演练程序、验收计划、演练的原始输出；四个生成程序里差异之外的行（那是已发布版本的原文）[N01]。所以这次批的是“这四个文件可以用来生成种子 08 的步骤”，不是起跑 [N01]。

## 1 按摘要批准

| 文件，在 `code\cl1162_home` 下 | SHA-256 | 依据 |
|---|---|---|
| `make_main_first.py` | 9e7d37e8adf4653ed1717b0b81a6f565cbc9ca28fbf5ce6a80f18fda69d279f5 | [C05] |
| `make_main_release.py` | 1ed667a7a86634c6f3dac2241d2f256cddf39bec9b65f0d1c110aa7ceb180b80 | [C06] |
| `make_later_release.py` | ae5bf8bb7f59dc3d9dbeecee3ccb17f606af4dee99ad9a3ce8c371ab5ab19a4a | [C07] |
| `make_cl1058.py` | e1087001742c053c3c63b95ae65ffc7b901dc70e251a06b4212dea449afb8623 | [C08] |

改动我看到的只有三类：新增一个放集的文件夹键，不给时与原来相同；集的输出与等待程序的输出根改用这个键；tmux 会话名改成精确匹配 [C04]。计算用的程序和它们的清单摘要没有变 [C04]。

条件：

1. **种子 08 的全部集只落 `/home/thsxw/wf_p7_cl1020/sets`。** 三步、后续步、重挂脚本用同一个值；08 没有任何一个集落在 `/mnt/evo`，不出现跨两块盘的情形 [N01]。你的演练没有覆盖跨盘，这个条件就是为了不需要它 [C09]。输入门、动作缓存、代码、放行文件、等待程序文件夹、P6 落点照你说的留在原处 [N01]。
2. 06、07 的东西不动；以后再为它们生成任何文件，不带这个键 [N01]。
3. 起跑的次序不变：08 的 P6 落定、我的补充件到了之后才生成三步；你把三步、后续步、重挂脚本连同摘要一起交我，我出走查表与证据清单后再放行 [C10][N01]。
4. 交付时附一张表：08 每个集的最终路径与封存摘要。以后凡是读 08 的集的程序（读取线、P8、P9）都从这张表取路径，不从旧位置推 [N01]。
5. `/home` 是机械盘，你估 08 最多多约 2.4 小时：收下，这是估计 [C11]。同一块盘上今天还会有别的线写入（读取线的接收件、MTR 的 08）。请在 08 第一段跑完后报实测速度；只影响用时，不影响数值 [N01]。
6. 留在 241 上的六个演练文件夹和测速文件不删 [C12]。

## 2 三个旧 tmux

- 你没有绕开连接工具的拒绝，是对的 [C13]。**会话不去结束它们，也不换一种写法绕过去** [N01]。
- 它们不占显存 [C13]。留着不妨碍 08：08 的会话名现在是精确匹配 [C04]。
- 处置：请负责人自己登录 241 停，只停程序、不删文件；什么时候停都行，不挡任何事 [N01]。命令在我给他的回话里 [N01]。他不停的话，记录程序到 12-16 约 01:07 自己结束，两个等待程序继续空等 [C13]。
- 它们“已经没有用”是你的判断，我没有另核；我 11:03 只看到它们还活着 [C14][N01]。

**停下来报的：** 要让 08 的任何集落在 `/home/thsxw/wf_p7_cl1020/sets` 之外；四个文件的摘要与上表不同；要碰访问块之外的路径；要删文件。工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C15]。

```access
READ   | pc  | T5\cl1171_approval_wf_womd_s08_generators_sets_on_home
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_p6_cl1020
READ   | 241 | /home/thsxw/wf_p7_cl1020
```

```claims
C01 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1166_REHEARSAL_S08_SETS_ON_HOME_20261214.md | 85562be7a5fd4c8d305a386dd8d7c7b86ad4869878b24e4243df2bea8c8185a0
C02 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1166_REHEARSAL_S08_SETS_ON_HOME_20261214.md | 8 | contains "RESULT PASS 28/28"
C03 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1166_REHEARSAL_S08_SETS_ON_HOME_20261214.md | 40 | contains "none is a fault of the generators"
C04 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\DIFF_CL1162_HOME.txt | f50ee7d49dbb18807d4ed6524ee1673a638d61eb228d9fb69919e74a81f4d053
C05 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1162_home\make_main_first.py | 9e7d37e8adf4653ed1717b0b81a6f565cbc9ca28fbf5ce6a80f18fda69d279f5
C06 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1162_home\make_main_release.py | 1ed667a7a86634c6f3dac2241d2f256cddf39bec9b65f0d1c110aa7ceb180b80
C07 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1162_home\make_later_release.py | ae5bf8bb7f59dc3d9dbeecee3ccb17f606af4dee99ad9a3ce8c371ab5ab19a4a
C08 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1162_home\make_cl1058.py | e1087001742c053c3c63b95ae65ffc7b901dc70e251a06b4212dea449afb8623
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1166_REHEARSAL_S08_SETS_ON_HOME_20261214.md | 38 | contains "two different disks"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1166_REHEARSAL_S08_SETS_ON_HOME_20261214.md | 74 | contains "only once its P6 landing is done and your supplement is there"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1166_REHEARSAL_S08_SETS_ON_HOME_20261214.md | 55 | contains "at most about 2.4 hours more"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1166_REHEARSAL_S08_SETS_ON_HOME_20261214.md | 70 | contains "Nothing was deleted"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1166_REHEARSAL_S08_SETS_ON_HOME_20261214.md | 66 | contains "I did not look for a way around it"
C14 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7661_10.4.42.241\stdout.txt | 0a36dd0aa0283f319bf331f61e1ba0dd11816549376008363a23e3f48ffbc18d
C15 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的决定、要求、范围、约束与未读未核事项
```
