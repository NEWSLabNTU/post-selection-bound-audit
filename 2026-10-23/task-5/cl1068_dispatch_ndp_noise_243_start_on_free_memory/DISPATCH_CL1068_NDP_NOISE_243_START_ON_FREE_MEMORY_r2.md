# 派发 CL1068：243 上 NDPNet 噪声的起跑不再等别人的进程退出，剩余显存够就起；请做候选等待程序和演练，交回后我放行 [C01]

Tier 1 - 判错的代价：候选程序起错，噪声与 08 主账本抢卡，或者起跑标记被占而噪声没跑；恢复途径：这份件只让你做候选和演练，243 上不部署，部署要等我读过字节后的放行 [N01]。
Action: none

写于 2026-12-13 10:58，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：243 上 NDPNet 噪声这条线的 Codex 会话，即收到 `T5\cl1066_ndp_noise_243_not_started_reading\GATE_CL1066_NDP_NOISE_243_NOT_STARTED.md` 的那个会话 [C01]。
本件取代同目录不带 r2 的那一稿：那一稿过门被拒，没有发出，原因是第 2 节一行少了一个标注，内容没有改 [N01]。
发出这份件不放行任何部署。它取代 CL1066 第 4 节里"备不备由你定"那几条，CL1066 第 3 节的只读回报照旧要 [C01]。

这份件服务的论文句子：NDPNet 在 WOMD 上的噪声对照，三颗种子都要有 [N01]。

## 0 负责人的答复

- 原话："只要剩余显存够就可以启动，没必要等别人的进程退出" [C02]。
- 所以起跑条件要改。现在的条件要求 GPU0 上恰好一个计算进程且是 08 [C03]。

## 1 三件事我这样定

**"显存够"用哪个数。** 不新设数，用程序里已经放行的准入规则 [C04]：
- 空闲显存减去在跑各路还没占满的部分，不低于"一路的峰值加余量" [C04]。
- 峰值在第一段噪声跑完之前用 5,104 MiB [C05]。出处是 12-12 在 243 上读到的两个账本进程各占 5,104 MiB [C06]。
- 余量取峰值的四分之一，最少 1,024 MiB [C05][C07]。第一路因此要 6,380 MiB 空闲，这个数是我手算的 [N01]。
- 第一段跑完以后，峰值换成噪声自己的实测峰值 [C08]。有实测峰值之前只开一路 [C08]。
- 这些字段和这几行代码都不改 [N01]。

**08 的速度下限照旧是硬门槛。** 12.0044 动作/秒，一小时测一次，低了就减一路，减到一路还低就暂停到 08 跑完 [C09][C10]。这一段代码不改 [N01]。
- 同卡以后 08 可能因为别人的进程而低于下限，那时噪声照规则让路。这是要的结果，不算故障 [N01]。

**等待上限和 08 先跑完。**
- 新条件下 07 已经结束、08 在跑，候选程序一起动就该进入准入判断，等待上限基本用不上。配置不改，上限仍是 172,800 秒，从候选程序自己起动算起 [C11]。
- 08 先跑完的情形要能起：07、08 两份结束文件都合格、卡上没有 08 进程时，直接按"08 已跑完"起跑。现在的程序在这里报错退出 [C12]，起跑以后的代码本来就支持 08 已跑完 [C13]。
- 两个旧等待程序不停、不动。候选程序起跑后它们各自按 CL1031 第 4 节列的方式结束，属于正常 [C14]。起跑标记是排他建的，不会起两套 [C15]。

## 2 要你做的

1. 候选等待程序：只改起跑前那一段循环 [C03][C12]。新条件是：
   - 07 的结束文件合格，这一条不变 [N01]；
   - 而且下面两种之一：恰好匹配到一个 08 账本进程，卡上别的进程不看；或者 08 的结束文件合格 [C03][N01]。
   - 匹配到两个以上 08 进程：不起，继续等 [N01]。
   - 08 的结束文件在但不合格：照现在的断言停下，不建起跑标记 [N01]。
2. 起跑以后的全部代码逐字节不变，用差异文件证明 [N01]。
3. 配置不改，仍用 CL1031 那一份 [C11]。
4. 演练用已有的演练脚本的办法，在 PC 或 243 的 CPU 上做，不占 GPU0，不碰 `runtime` 目录 [C16]。
5. 交回：候选程序、差异、演练脚本和输出、各自的摘要，一份验收计划 [N01]。
6. 同一次交回里附 243 的只读读数，就是 CL1066 第 3 节那四项，再加 GPU0 此刻的空闲显存 [C01]。

## 3 验收要的性质

每条请给一个该过的例子和一个只改一处就该不过的例子，期望值在跑之前写进计划 [N01]。

| 性质 | 它保的是什么 | 该不过的情形 |
|---|---|---|
| 卡上有别人的进程、恰好一个 08 进程、07 合格时起跑 | 负责人的答复 [C02] | 08 进程匹配到两个，或一个也没有且 08 没结束 |
| 起跑后第一路只在空闲显存够时才开，不够就等，不停 | 准入规则 [C04] | 空闲比要的少 1 MiB |
| 07、08 都合格且没有 08 进程时，按 08 已跑完起跑，三颗种子都可领 | 08 先跑完的情形 [C13] | 08 的回执有一个字段不对 |
| 起跑以后的代码不变，08 的速度下限照旧起作用 | 08 是主线 [C10] | 差异里出现起跑循环以外的行 |
| 起跑标记已存在时不再起 | 不起两套 [C15] | 标记不存在 |
| 读显存进程表时遇到别的用户的进程行不出错 | 现在的程序逐行解析进程表 [C17] | 无 |

可以另加至多三条你认为漏掉的性质，写明它防的损失 [N01]。

## 4 我已经知道的风险

- 同卡以后别人的进程再涨，噪声的一路可能因显存不足失败。程序会停下整套噪声并打印原因 [C18]。那时报我，不重起 [N01]。
- 08 现在离速度下限有多远我不知道，所以要第 2 节第 6 项的读数 [N01]。

## 5 授权和边界

- 工程问题在上面的约束之内自己解决，事后写进交付 [N01]。
- 243 上只读。不停任何进程，不发信号，不删文件，不读标签，不部署候选程序 [N01]。
- 你自己草稿过把关工具时只是缺标注的拒绝，属于工程，补上重过即可 [N01]。
- 拿不准是否碰到停止条件时，停下来问 [N01]。
- 检查纪律照现行的 v4，从 `---` 那一行到末尾 [C19]。
- 子代理可以用；它的结论要用存下来的脚本重新得出才能写进交付 [N01]。

## 6 交回以后

我在收到的那一轮读候选程序全文和差异，写走查和证据清单，放行件里给新的放行 JSON。新 JSON 要绑定候选程序的摘要，程序起动时会核这一项 [C20]。

## 7 我读了什么

- 全文读了：等待程序 r36 [C21]；放行 CL1031 [C14]。
- 配置读了窗口切片以外的字段 [C11]。
- 没有读：演练脚本 R2 的正文、入口和两个核对程序。它们不在这次要改的范围里 [C16][N01]。
- 243 我没有连 [N01]。

```access
READ   | pc  | T5\cl1068_dispatch_ndp_noise_243_start_on_free_memory
READ   | pc  | T5\cl1066_ndp_noise_243_not_started_reading
READ   | pc  | T5\cl1031_ndp_noise_wait_limit
READ   | pc  | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md
READ   | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger
WRITE  | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 243 | /home/thsxw/ndpnet_noise_CL1017_33_a01
READ   | 243 | /home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210
READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211
```

SUPERSEDED-OK ssh_log.py 本线 243 的记录包装；ssh_log_cl447_s15.py 是 CL447 专用变体

```claims
C01 | sha | T5\cl1066_ndp_noise_243_not_started_reading\GATE_CL1066_NDP_NOISE_243_NOT_STARTED.md | eeb68306e965e77f5ead2c945943e89d52a1a5c30808cdffc3f58ef1797a248c
C02 | line | T5\cl1068_dispatch_ndp_noise_243_start_on_free_memory\USER_INSTRUCTION_20261213_1055_243_SHARE_CARD.md | 5 | contains "只要剩余显存够就可以启动，没必要等别人的进程退出"
C03 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py | 220 | contains "len(mem)==1 and len(own)==1"
C04 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py | 301 | contains "free-reserved>=model_peak+margin"
C05 | line | T5\cl1031_ndp_noise_wait_limit\CONFIG_NDP_NOISE_CL1031_WAIT172800.json | 1 | contains ""ledger_proxy_mib":5104,"margin_fraction":0.25,"min_margin_mib":1024"
C06 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\DELIVERY_CL1017_34_NDP_NOISE_PARALLEL_20261212.md | 20 | contains "each 5,104 MiB"
C07 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py | 297 | contains "margin_fraction"
C08 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py | 300 | contains "Require completed real-noise peak evidence"
C09 | line | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1017_34_NDP_NOISE_PARALLEL_WORKERS.md | 42 | contains "12.0044 动作/秒"
C10 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py | 277 | contains "floor08"
C11 | sha | T5\cl1031_ndp_noise_wait_limit\CONFIG_NDP_NOISE_CL1031_WAIT172800.json | 5e5ea03aa26c669f6d341e49e8ee7ce3d2dc8ee3aa3c9dcb8e006e0419f0f242
C12 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py | 223 | contains "08 terminal before authorized handoff"
C13 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py | 295 | contains "if done08 or identify(worker08"
C14 | sha | T5\cl1031_ndp_noise_wait_limit\RELEASE_CL1031_NDP_NOISE_SECOND_WAITER.md | a957ebaa6c027de870424ecd1f5dfa6c1e0f91fd0d7630858eee87e27125582d
C15 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py | 229 | contains "start_token"
C16 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\REHEARSAL_NDP_NOISE_CL1017_34_R2.py | 26ad3f23124568ad5aff6569d16879ee60819714f43289d3d1c65490eb4314b1
C17 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py | 116 | contains "map(int,line.split"
C18 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py | 253 | contains "segment failed"
C19 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C20 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py | 202 | contains "supervisor_sha256"
C21 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py | 061bd8efd110913e466b93ee7cee49951ad6821443e265e79859a53d4b23ef4c
N01 | nocode | 统筹的判断、范围、约束与阅读说明
```
