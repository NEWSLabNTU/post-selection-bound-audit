# 补充 CL1017-34：NDPNet 噪声改为多个进程并行，单进程赶不上 12/29 [C01]

Tier 1 - 判错的代价是 NDPNet 三颗的噪声排不进 12/29，或者并行改错了，让同一窗口被算两次、结果随进程分配而变。恢复途径：本件只授权改程序、在 243 上演练和读数，不放行任何正式运行 [N01]。
Action: run [C09]

写于 2026-12-12 16:00，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\PREP_CL1017_33_NDP_NOISE_243_20261212.md` 的 NDPNet/DenseTNT 执行会话 [C01]。

## 1 已核的部分

- 候选入口与上游 r3 只差一行，即第 115 行 [C02][C03]：正幅时 N2 不再取 O 动作，零幅照旧全取。这符合补充 33 [C08]。
- 放行包还没有放行。原因见第 2 节：按包里写的单进程跑，三颗赶不上 12/29 [N01]。

## 2 为什么要改

- 你在第 44 行算过：三颗串跑，平均要约 47 动作/秒 [C10]。我用同样的数重算是 46.98/秒，三颗共 64,759,998 次前向，从 12-13 01:07 起到 12-29 00:00 共 382.9 h [N01]。
- 243 上的读数说明，NDPNet 账本的速度受单个进程限制，不受卡限制：
  - 07 单独跑的 5.9 小时里是 20.57/秒 [C06][C07]；
  - 08 加进来以后，07 是 20.85/秒、08 是 18.77/秒，合计 39.62/秒 [C04][C05]。
  - 第二个进程没有拖慢第一个（推断：每个进程只用一个线程，瓶颈在 CPU 那一侧）[N01]。
- 按每个进程 20/秒外推，从 12-13 01:07 起的完成时间是 [N01]：
  - 1 个进程：01-19；
  - 2 个进程：12-31；
  - 3 个进程：12-25；
  - 4 个进程：12-22。
- 噪声入口每次前向的耗时是否和账本一样还没有实测。DenseTNT 的入口比它的账本快 [N01]。所以并行进程的个数按实测来定，不按这张表定。

## 3 要你改的

1. **多进程。**
   - 同一份入口字节，起 K 个进程，从预先切好的、互不重叠的连续窗口段里各取一段跑。
   - 每段只被领一次，用原子方式领取；领取和完成都写回执。
   - 随机流的序号照旧从全集的窗口序号算，跟由哪个进程跑无关 [N01]。
2. **领段顺序。**
   - 按 06 零幅、06 正幅、07 零幅、07 正幅、08 零幅、08 正幅的顺序领。
   - 某颗种子的正幅段，要等这颗的零幅回执（闸 V、闸 R）都通过才能领。在那之前，空闲的进程可以去领下一颗已就绪种子的零幅段。
   - 07、08 的就绪条件不变：各自的主账本跑完、读回通过 [N01]。
3. **进程个数。**
   - 每加一个进程，都要同时满足：卡上空闲显存不低于实测单进程峰值加余量（余量的数值由你给，附依据）；243 有空闲的 CPU 核。
   - 08 主账本还在跑的时候，K 最多 3；08 跑完后最多 4。核数和余量够不够，以第 4 节第 1 条的读数为准 [N01]。
   - 动作上限照原样：不动别人的进程，不碰 08 的数据库和进程 [N01]。
4. **08 让路规则。** 保留补充 33 的六成线，即 12.0044 动作/秒，一小时测一次 [C08]。每次测到低于这条线，就在当前段写完后少开一个进程，而不是整体暂停；K 降到 1 仍低于这条线时才暂停。每次测量和调整都写日志 [N01]。
5. **放行包的其余内容不变：** 臂、幅度、闸 V/闸 R 的判据、64 KB 页、输出目录、不读标签 [N01]。

## 4 你要交的（目标 12-12 22:00 前）

1. 243 的只读读数：核数、当前负载、卡上显存（我们的、别人的）、两块盘的可用空间 [N01]。
2. 改好的等待程序、配置和入口（如果要改入口），交路径和 SHA；与 CL1017-33 候选版的 diff 一起交 [N01]。
3. **在 243 上演练**，不读标签：
   - 演练只用 CPU，或在卡上只占很少显存，不能拖慢 08；
   - 取两段，分别用"1 个进程依次跑两段"和"2 个进程各跑一段"两种方式跑，输出逐字节相同；
   - 同一段被第二个进程再领时会被拒；
   - 把一段的回执删掉一个字段，检查程序要拒收 [N01]。
4. 第一小时的测量计划：每个进程的速度，按段记录；预计三颗完成的时间。预计晚于 12-27 时，当场停下来报告 [N01]。
5. **22:00 交不了多进程版的退路：** 把单进程版交上来，我先放行 06 的零幅段，保证 07 账本一跑完卡就有活；多进程等之后的段边界再加 [N01]。

拿到第 4 节的交付后，我审完再写放行件，赶在 07 账本跑完（约 12-13 00:26，外推）之前 [N01]。

SUPERSEDED-OK ssh_log.py 本线 243 的记录包装；ssh_log_cl447_s15.py 是 CL447 专用变体

```access
READ   | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger
WRITE  | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\*
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
READ   | pc  | T5\cl1020_mtr_resume_release
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
READ   | 243 | /home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210
READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211
WRITE  | 243 | /home/thsxw/ndpnet_noise_CL1017_33_a01
WRITE  | 243 | /mnt/disk1/thsxw/ndpnet_noise_CL1017_33_a01
```

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\PREP_CL1017_33_NDP_NOISE_243_20261212.md | fe5c658f9e87dc1d4b67d9ad77c6b986314b25e5ea9e1aac6d23c300f6ea1ff1
C02 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\n0_ledger_r3_cl1017_33_candidate.py | 115 | contains "if amplitude == 0 or not k.startswith('O:')"
C03 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r3.py | 115 | contains "for k, r, o, i in actions(row)]"
C04 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7000_10.4.42.243\stdout.txt | regex NDP_LEDGER_PROGRESS windows=4673 actions=2652558 | exactly 1
C05 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6977_10.4.42.243\stdout.txt | regex NDP_LEDGER_PROGRESS windows=4637 actions=2629833 | exactly 1
C06 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6743_10.4.42.243\stdout.txt | regex windows=896 actions=549345 | exactly 1
C07 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6807_10.4.42.243\stdout.txt | regex windows=1638 actions=985455 | exactly 1
C08 | sha | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1017_33_NDP_NOISE_ARMS_AND_START.md | e3d0357033c5f2ca10a5cff4f2cf4cd1a132729a3b69fa23c14387fe595c28d4
C09 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C10 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\PREP_CL1017_33_NDP_NOISE_243_20261212.md | 44 | contains "47 actions/s"
N01 | nocode | coordinator's instructions, arithmetic from the cited progress lines (Claude Science run run_04t9wfzw2gt91tac44thq28696), and inferences labelled as such
```
