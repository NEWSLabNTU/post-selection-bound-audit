# 裁定 CL1160：Wayformer nuPlan 的 W-2 停报成立；缺的生产侧逐文件摘要去 142 只读补齐；三个脚本同时改，不等这一步

Tier 1 - 判错的代价：把与生产不同的环境当成相同，或让这条线停在清点文件上；恢复途径：全程不读标签与留出，采集和核对都可重做 [N01]。
Action: run T5\cl471_wayformer_training\remote\ssh142.py

写于 2026-12-14 01:23，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 W-2 停报的会话（Wayformer nuPlan 执行）[C01]。

转发即可执行 [N01]。**本件不批准：** 占卡、挂等待程序、起跑；读标签或留出；在 142 上写任何东西；改动 243 上共用的环境；删除任何文件 [N01]。

## 0 我的判断

- **停得对。** 照 CL1151 第 2 节第三种情形停下，没有回填，没有把缺项算成相同 [C01][C02]。
- **缺的东西拿得到。** 生产探针当时只留了每个包安装记录整份文件的摘要 [C03]；安装记录的原文还在生产机 142 的那个环境里，每行自带该文件的摘要 [C04]。只读取回就能补上，不需要谁来回填 [N01]。
- **不让这条线停在清点上。** 负责人的规矩是无标签逐位数值比对通过才分担；文件身份是我在派发里加的条件，用处是数值不同时能定位、相同时能说明不是碰巧 [C02]。所以两件事并行：去 142 补摘要；同时改三个脚本交我批 [C05][C06][C07]。
- 243 那张卡采样时空闲 9,202 MiB，低于起跑门 28,668 MiB，子集前向现在本来也起不来 [C01]。并行不耽误卡 [N01]。

## 1 去 142 只读采集

工具 `T5\cl471_wayformer_training\remote\ssh142.py` [C08]。nice 19，一次连接读完；那台机器上有别人的训练，不占卡 [N01]。

| 编号 | 性质 | 保护什么 | 必须失败的情形 [C09] |
|---|---|---|---|
| V-1 | 142 上 15 个包的安装记录，按生产探针同一算法求整份摘要，逐包等于生产绑定里记的值 [C03][C04][C10] | 今天读到的安装记录就是生产当时的那份 | 把取回的一份安装记录改一个字节，这一包报不等 |
| V-2 | 243 已加载清单里缺生产依据的每个文件，在 142 上取两样：安装记录里该行的摘要（有的话），和 142 上该文件实物的摘要；两样与 243 实物摘要逐个比 [C11] | 真正执行的代码与生产逐文件相同 | 把 142 一侧某个已加载文件的摘要改一位，报不同 |
| V-3 | 安装记录里没有摘要行的文件（两处可编辑源码、无摘要的字节码）：除实物摘要外，另报该文件在 142 上的改动时间，与三颗开发集正式账本各自的开始时间比 [C12][C13] | 没有当时记录的文件，至少知道生产之后没被改过 | 一个改动时间晚于账本开始时间的替身文件，报“晚于” |

两处可编辑源码在 142 的位置照生产绑定：`/home/thsxw/cl464/src/MetaDrive` 与 `/home/thsxw/cl464/src/ScenarioNet` [C12]。243 清单里的相对路径怎样对到 142，你定，写进计划 [N01]。

同一次连接里顺带报 142 上那 19 项 CUDA 相关包的版本与安装记录摘要，补 W-3 的生产列 [C01]。

## 2 判据现在定死，看到结果后不改

- **V-1 全等，V-2 全同，V-3 没有晚于的：** W-2 记为全同。照 CL1151 第 2 节第一种情形办 [C02]。跨机记录里写明：V-3 那批文件的依据是“142 现存实物加改动时间”，不是生产当时的记录 [N01]。
- **V-2 有任何一个已加载文件不同：** 照 CL1151 第 2 节第二种情形，在 243 工作根下另建任务私有环境对齐，共用环境不动 [C02]。
- **V-1 有包不等，或 V-3 有晚于的：** 说明 142 的环境在生产之后变过，这些文件在生产当时的身份已经拿不到。照实报：哪些包、哪些文件。那时不建私有环境（没有可对齐的目标），X-1 对这些文件记为“无法确立”，分担放行改以**开发集正式账本全量**逐位相同为准，并在跨机记录里披露 [N01]。这一条是我现在、在任何数值结果出来之前定的；X-1 是我自己在派发里写的条件，不是登记的量 [C02]。

## 3 同时做：改三个脚本

- X-1 的判定改为读第 2 节的结果文件 [C05][C06][C07]。
- **子集前向不必等 V-1 到 V-3 做完。** 它不读标签、可重做，结果也不改变第 2 节的判据 [N01]。脚本里把两件事分开：子集可以在我按摘要批准、卡够用时起；“可以分担”这句话要同时满足数值逐位相同与第 2 节 [N01]。
- CL1151 第 3 节的中转规则与 60 GB 上限照旧写进去 [C02]。
- 改完交三个脚本的新摘要、验收计划、一次不占卡的演练输出。我逐行读后按摘要批准，批准之前不占卡、不挂等待程序 [N01]。

## 4 我读了什么，没读什么

- 读了：停报正文全文；CL1151 全文；生产探针脚本全文；核对输出的前 45 行；已加载清单的表头 [C01][C02][C04][C14][C11]。
- 没读：采集与核对脚本、12 张待核表、扫描底单、SSH 底单 [N01]。它们支撑的是“缺什么”，这一点我从探针脚本自己确认了：它只打印整份安装记录的摘要 [C10]。
- 243 的现场是你的报告，我没有核实 [N01]。

**停下来报的：** 142 上那个环境或两处源码目录不在；要碰访问块之外的路径；要在 142 上写东西。工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C15]。

```access
READ   | pc  | T5\cl1160_ruling_wf_nuplan_w2_production_file_digests_142
READ   | pc  | T5\cl1151_ruling_wf_nuplan_243_env_identity_and_relay
READ   | pc  | T5\wayformer_posttraining_ports
WRITE  | pc  | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\*
READ   | pc  | T5\cl471_wayformer_training
READ   | pc  | T5\cl788_wayformer_ledger_stage_b
READ   | pc  | T5\cl471_wayformer_training\remote\ssh142.py
READ   | pc  | T5\cl471_wayformer_training\remote\known_hosts_142
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
READ   | 142 | /home/thsxw/cl464/venv310/lib/python3.10/site-packages
READ   | 142 | /home/thsxw/cl464/src/MetaDrive
READ   | 142 | /home/thsxw/cl464/src/ScenarioNet
READ   | 243 | /mnt/disk1/thsxw/unitraj_av2_v1
WRITE  | 243 | /mnt/disk1/thsxw/cl1134_wf_xhost
```

说明 [N01]：CL1134 及其补充对 142 的整机禁止，对上面三个目录的只读不再适用；142 的其余路径照旧。访问块检查工具把本件与那几份放在一起检查时会就这三个目录报冲突，那正是本件要改的地方，本件单独检查为零条。

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\REPORT_CL1151_W2_STOP.md | efe034b5520ae778654e2486429dfe3f2c793f31c91727f8fb4a21ce589eecde
C02 | sha | T5\cl1151_ruling_wf_nuplan_243_env_identity_and_relay\RULING_CL1151_WF_NUPLAN_243_ENV_IDENTITY_AND_RELAY.md | a1b9b440502c3bbb59274c2b93a099a6e1f6e55d18a95a9c75bd127766264981
C03 | sha | T5\cl788_wayformer_ledger_stage_b\PRODUCTION_BINDINGS_CL788.json | d23bf8779ba17abb78f5b03f2d280d9eeec6dbdd9c1568ad01e7324566fd09ac
C04 | line | T5\cl788_wayformer_ledger_stage_b\probe_142_launch_bindings_r2.sh | 43 | contains "site = Path('/home/thsxw/cl464/venv310/lib/python3.10/site-packages')"
C05 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\compare41.py | ef591273b1ee5fa2f33973e3d426501221c786bd002169ad90f725340c562e8f
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\start41.py | aef55d5f99e5de20a3f169ed839a5028fd5158867a701d71a85fec8ddeb41b1c
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\wait41.py | 68a27ab896ba947bb6ed32d627e59fa830e3dd9c84eb31d399477b8fa55f405a
C08 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C09 | plan | CL1160.V-1:V-3
C10 | line | T5\cl788_wayformer_ledger_stage_b\probe_142_launch_bindings_r2.sh | 47 | contains "raw = (dist.read_text('RECORD') or '').encode()"
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\loaded51.tsv | 47379b29071d709b82b7591b7c58b79dac1b62c2ed62d54978811017498e48bd
C12 | line | T5\cl788_wayformer_ledger_stage_b\PRODUCTION_BINDINGS_CL788.json | 183 | contains "/home/thsxw/cl464/src/MetaDrive:/home/thsxw/cl464/src/ScenarioNet"
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1116_xhost\STEP1_FORMAL_LEDGER_IDENTITY_A01.tsv | 84bf45e3fc3afb7d2ead2cf377bcaf07903c6c9f1dce167c89da093fc6492579
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\check51_r2.txt | 4c8ad4d1d9d17c6f6dc2dcfd9603e3edabc3cbb5910c646e095922b9ed7494fe
C15 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的决定、要求、范围、约束、未核事项与阅读说明
```
