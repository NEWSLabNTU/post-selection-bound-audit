# CL829 WOMD 无标签账本测速：准备交付（241）

级别 1 - 若有误，测速读数会以它不具备的性质计入；可在存档输出上重跑核对恢复。
Action: none

【草稿，服务器步骤完成后改写为 REPORT_CL829_WOMD_THROUGHPUT_PREP_20261206.md；本稿不交付、不过门】

负责人 12-06 17:18 裁定 WOMD 段不在 06→07 间隙测，改在 MTR WOMD 08 训完后、正式账本生产前，在 241 GPU1 用 06 的第 40 轮权重测一次，仍按派单的 45 分钟总占卡与测法 [C03]。裁定指定本段写"07 已按队列开训，未测，原因：驱动无停靠点" [C03]。按实际回读，到 20:54 为止 07 还没开训：驱动 1693931 自 16:40 起运行，fr10 下只有 s20261006，其 launch.json 记的原生进程 1693936 仍是 GPU1 上唯一的计算进程，即 06（a0010，从第 21 轮恢复）还在训练【待加 output 声明：6141/6146 stdout】。所以本报告写：06 仍在训，07 尚未开训；WOMD 未测，原因：驱动无停靠点；07 开训后照裁定原句写。【待核：是否需请负责人确认措辞】串行驱动在上一颗完成后只等 GPU1 空闲显存达到 22528 MiB 就启动下一颗，没有暂停或停靠条件 [C10][C11]。

不依赖权重的准备：【待填：身份比对、部署、构建、干检的结果一句】。

## 1 第 0 步

派单收到时的摘要与旁列回执记录的摘要一致，回执以 PASS 结束 [C01][C02]。交接文件摘要 3fc2fe3d【待加 sha 声明】。

逐条核对裁定的理由：【待填：有无文件或观察与之矛盾】。

## 2 输入：身份比对与名单

probe 04（#6138，20:29，只读，CPU）按缓存登记顺序看前 6 个窗口：MTR 的 eval_history_map 每窗 32 槽、768 条地图折线，dataset_name 为 waymo，track_index_to_predict 为 0，center_objects_type 为 1。6 个窗口中 MTR 每个有效行都与无标签缓存的槽行加候选行逐位唯一匹配（零匹配 0、多匹配 0），匹配位置就是缓存顺序的前缀，目标行即缓存第 0 槽；其余身份正是缓存顺序的后缀，个数等于 max(0, N_w − 31)。【待加 output 声明：6138 stdout】同次 nvidia-smi 显示 GPU1 已用 20936 MiB。【待核：此时 GPU1 上是哪一颗，见 s_status_r2】

第一次构建（构建器 r1，inputs_r1，#6140 启动、#6141 回读）：5,858 个窗口中 796 个未过身份检查，前缀内 234 个被跳过。probe 05（#6144）查明：这 796 个窗口的其他对象数为 1–13，缓存 15 个槽未满，空槽身份为 None，且每个 None 槽都是掩码全假的空行；有效行为前缀、无重复身份、无候选，MTR 有效行数等于 N_w+1。这是我构建器的检查把缓存的空槽写法当成了错误；跳过这些窗口会把最小的窗口从计时样本中拿掉。【待加 output 声明：6144 POP/SKIPPED 行】

构建器 r2（576cde34）只把 None 接受在空行上（具名行仍须唯一字符串），不把 None 行当候选，前缀内有窗口失败时以 3 退出。inputs_r1 原样留在 241，不被任何验收行使用。第二次构建（inputs_r2，#6145 启动，20:51:50 退出 0，#6146 回读）：5,858 个窗口全部匹配；匹配窗口动作数 3,150,786，与公式总数及派单文档数一致；前缀为登记顺序连续 1,670 个窗口、960,014 个动作。【待加 output 声明：6146 回执字段】

【待填：POPULATION 的 N1/N1b/N2 合计与文档 36,420,498 的差异及来源（取回后本机算）】

## 3 部署与干检（CPU，不占卡）

部署 s1（#6140，20:33）：/home 可用 2440936468480 字节，高于 50 GiB 余量；/mnt/evo 余 51G，本任务不在其上写。tar 摘要 aa5ad6c4 与包一致，20 个代码文件逐个摘要通过；构建脚本 run_build_r1.sh 摘要 e1826f6b，20:33:06 分离启动（pid 3659872，CUDA 不可见，nice 19，ionice idle）。同次 nvidia-smi：GPU1 上唯一计算进程为 1693936（20906 MiB），即交接所记的 06 原生训练进程；GPU0 上为 2306242（8956 MiB）。【待加 output 声明：6140 stdout；交接第 10 行】
【待填：s2 的 #N；format-check 的轮次 k 与 NAS 回执；synthetic 各行与反例结果；取回 #N 与解包核对】

合成解码器的速率不是测速读数；format-check 读的是正在训练的 a0010 已完成第 k 轮，不是第 40 轮。

## 4 验收计划

计划在 241 上任何核对运行之前过门并记录摘要 [C04][C05]。十行各有一个须通过的情形和一个单字段须失败的情形，由同一核对脚本在内存副本上施加，不另建反例矩阵 [C06]。

## 5 实测安排（08 训完后）

- 填充：`tools/fill_measure.py` 用验收构建的 INPUT/SELECTION 摘要填 s9 与 s10，并按 bash 引号 here-document 的写法预先算出内层脚本摘要，作为 X2 的期望值；本机演练中工具算出的摘要与 bash 实际写出的文件一致【待加 rehearsal 记录声明】。
- s9：外层先确认驱动 1693931 已退出、df、输出不存在、输入摘要相符，再分离启动内层；内层 `timeout -k 50 2640`，2400 秒停收新批。
- s10：HB_DONE 之后在 CPU 上跑 verify（real，带 --negative）。
- 若 08 训完前出现无人占用的空卡，先报告再测 [C03]。

## 6 偏差与事件

- 17:21 误开 #6125（另一线的运维输出，不含标签或真值），已记录，此后未再打开，未解码其 base64 [C07]。
- SSH #6130–#6132 超时；18:03 电脑重启后 241 端口 22 仍不通；按用户要求停止重试，先做离线工作【待填：恢复时间与第一条成功调用的 #N】。

## 前提与交付状态

【待填：scan_session 输出；按角色列出已读、已写、已运行文件；未读清单】

```claims
C01 | sha | cl858_handoff_wayformer_review_4/schedule_20261206/DISPATCH_CL829_FIRST_CHECKPOINT_LABELFREE_THROUGHPUT.md | 9b8671ff4480568bd95f50f3dd45e557bd7b67a46820896bf1238af096bd0694
C02 | line | cl858_handoff_wayformer_review_4/schedule_20261206/CLAIMS_DISPATCH_CL829_FIRST_CHECKPOINT_LABELFREE_THROUGHPUT_2.txt | 2 | contains "9b8671ff4480568bd95f50f3dd45e557bd7b67a46820896bf1238af096bd0694"
C03 | ruling | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/womd/records/OWNER_RULING_20261206_1718_WOMD_QUEUE.md | 7 | contains "本次 WOMD 段报告“07 已按队列开训，未测，原因：驱动无停靠点”"
C04 | sha | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/womd/ACCEPTANCE_PLAN_CL829_WOMD_THROUGHPUT_r1.md | 84d2845cb360b5ed49361644f7c2aed3735d2c5c90f85ca67bfa685d96178f00
C05 | line | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/womd/records/PLAN_DIGEST_RECORD_r1.txt | 5 | contains "84d2845cb360b5ed49361644f7c2aed3735d2c5c90f85ca67bfa685d96178f00"
C06 | line | cl858_handoff_wayformer_review_4/schedule_20261206/DISPATCH_CL829_FIRST_CHECKPOINT_LABELFREE_THROUGHPUT.md | 65 | contains "不新增反例测试矩阵"
C07 | sha | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/womd/records/SCOPE_BREACH_20261206_1721_SSHLOG_6125.md | 【待填】
C10 | line | cl829_mtr_formal_training_entry/exec/handoff_20261206/recovery10/run_three_seeds_nas.py | 114 | contains "card = wait_for_card()"
C11 | line | cl829_mtr_formal_training_entry/exec/handoff_20261206/recovery10/run_three_seeds_nas.py | 51 | contains "if int(card[3]) >= 22528:"
```
