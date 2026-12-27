# 补充 CL1017-16：DenseTNT 08 的“等回执—传权重—开跑”搬到服务器上的 tmux；门槛改 4,927 MiB [C01]

Tier 2 - 判错的代价是本机断网、黑屏或重启时 08 主账本迟迟起不来，或者两边各起一次；恢复途径：开跑前的五项核对和“输出目录不存在”守住重复开跑，不读标签，数值不变 [N01]。
Action: run [C02]

写于 2026-12-11 23:56，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1017_12_DENSE08_CORUN_MTR_PREP_20261211.md` 的会话 [C01]（「NDPNet 和 DenseTNT 训练准备（2）」）。

## 1 为什么

- 负责人问：接续任务是否都靠本机轮询唤醒、是否该搬到服务器的 tmux 上 [C03]。
- 现在 08 的整条链都靠本机：
  - 等待器 `wait08_r3.py` 跑在本机，回执出现前每 60 分钟查一次 [C04]；
  - 权重由 `transfer08_root.py` 从 118 `cat` 到本机，再写到 133 [C05]。
- 本机一断，08 就起不来 [N01]。

## 2 你问的两件事

- **门槛：** 改成 4,927 MiB，照你的推法 [C06]。这是工程上的数，你定即可 [N01]。
- **轮询间隔：** 改用下面的服务器端等待，间隔不超过 5 分钟。本机这边不再需要缩短间隔 [N01]。

## 3 做法（性质，路线由你定）

1. **118 端：** 在 118 的 tmux 里起一个等待程序，等完训回执出现，核对回执各项 [C07]：
   - 退出码；
   - 轮数；
   - 最大步；
   - 顺序摘要；
   - 权重摘要与字节数。
   核过后，把权重和回执连同摘要放到 133 拿得到的地方。可选两条路，第一步只读查哪条通：
   - 118 直连 133；
   - 经 NAS。133 上 NAS 挂载在 [C08]；118 上 lab drive 是否还挂着要查。
   两条都不通，就保留本机中转，但本机等待间隔改为 5 分钟。
2. **133 端：** 在 133 的 tmux 里起一个等待程序，每 5 分钟看一次权重和回执是否到了，再做以下各项：
   - 在 133 上重算摘要，与 118 的回执逐项对；
   - 过五项核对，空闲显存不少于 4,927 MiB；
   - 开跑，并照答复 11、补充 12 写 `RATE_1H.json` [C09]。
3. **不许重复开跑：** 开跑前原子地建一个只能建一次的锁，例如输出目录本身。已存在就不起 [N01]。
4. **本机等待器：** 服务器端两个等待程序起好、核过之后，把本机的改成只读观察，不再传文件、不再开跑 [N01]。
5. **tmux 程序的要求** [N01]：
   - 有上限时间（12-14 12:00）；
   - 有日志；
   - SSH 断开不影响它；
   - 不碰别人的进程。

## 4 交付前演练（CPU，替身，不占卡）

- 必须过：回执齐全时开跑一次 [N01]。
- 必须失败，各列入你的验收计划 [C10]：
  - 回执中权重摘要改一个字符时不开跑；
  - 锁已存在时不开跑第二次；
  - 空闲显存低于门槛时不开跑。

```access
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211
READ   | pc  | T5\cl635_skills_release_active
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1017_12_DENSE08_CORUN_MTR_PREP_20261211.md | e58762a451bc78e7aa226aea098c1fece8c4de736d319b3d3f065aa24eec555f
C02 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\wait08_r3.py | c3a51caddb842b61579113e1def6a9a56ec3d3924b5c972635aa2955d10b7289
C03 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_2353_SERVER_TMUX.md | 3 | contains "是否考虑换到服务器的tmux上面"
C04 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\wait08_r3.py | 106 | contains "time.sleep(1800 if receipt is not None else 3600)"
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\transfer08_root.py | 66 | contains "ssh('118', ['cat', path])"
C06 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1017_12_DENSE08_CORUN_MTR_PREP_20261211.md | 62 | contains "4,927 MiB"
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1017_02_WITHDRAW_08LEDGER_R3_20261211.md | 83 | contains "回执按 `receipt_check08.py` 核"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\STEP0_SUPP07_20261211.md | 28 | contains "NAS 挂载在"
C09 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_12_DENSE08_CORUN_MTR.md | 4bca06108e55a5d69d4ca9d629dfb23808c06df3ba905c36ea3239cf244e0f0f
C10 | plan | S16.A4-mustfail
N01 | nocode | 统筹对 DenseTNT 08 等待链搬到服务器的安排
```
