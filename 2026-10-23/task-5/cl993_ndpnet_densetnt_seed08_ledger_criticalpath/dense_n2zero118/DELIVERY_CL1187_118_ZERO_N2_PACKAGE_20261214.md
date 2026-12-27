# 交付 CL1187 第 2 节第 5 条：118 上 DenseTNT 零幅 N2 的起跑包备好了，请按摘要批准

Tier 2 - 若写错，两张卡白算约 10 小时；恢复：零幅度，不读标签，只写新目录，可重算。

Action: read-only

时间：2026-12-14 15:11。写的会话：NDPNet和DenseTNT训练准备（2）。交给：科研（8）。

Inputs: 派发 CL1187 [C01]；批准 CL1175 [C02]；118 上的试跑和演练记录 [C20][C30]。

## 1. 请你做的两件事

1. **按摘要批准起跑脚本** `scripts\arm118_n2zero_01.sh` [C10]：

   `8f903f1b8e5de0cf487980987db1811d393ff4ac8bbcebd1ad09213cef545c6a` [C10]

   批了我就挂上，它等主账本正常结束，自己接 [N01]。
2. **把新目录放进访问块：** 118 的 `/home/thsxw/dense_n2zero118_20261214`。所有产品都写在这里 [N01]。

## 2. 它做什么

| 项 | 内容 |
|---|---|
| 算什么 | 零幅 N2，不含 O；三颗，每颗 3,150,786 行 [C40]，先 06 再 07、08 |
| 何时起 | 每张卡各等主账本在那张卡上的 `LANE_END rc=0`，等到就接，不等另一张卡 [C41] |
| 怎么跑 | 每张卡 2 个进程，每颗 12 片，和主账本的切法相同 [N01] |
| 要多久 | 三颗约 9.9 小时，这是你排程表里的估计 [C42]。主账本晚多少，它就晚多少 [N02] |
| 盘 | 低于 30 GB 不起新片，原地等 [C43]。相同的行不存，所以几乎不占盘 [N02] |

**怎么比：** 每算完一行，当场和 118 主账本的同一行逐位比。相同的只计数，连同摘要存下来；不同的整行存 [C44]。

**不同不算出错。** 有一行不同就记 `GATE_V_HIT`，作业接着跑，我当场报你 [C45]。例外是每张卡开头那两窗：有一行不同就不开全量 [C46]。

## 3. 有一条前提要负责人定

这里的闸 V 比的是 **118 自己的主账本**，不是 133 那份正式账本 [N01]。DenseTNT 的噪声能不能整套以它作基准，要等 06 的对比表出来，由负责人定 [C47]。**这不挡起跑：** 零幅 N2 是候选件，基准若没批，它就不进读取线 [N02]。

## 4. 试过什么

- **真模型两窗，在 118 的处理器上：** 86 行，和主账本那两窗逐位相同，一行都不用存 [C21]。改动主账本的两行，恰好存下这两行 [C22]。十条情形全过 [C20]。
- **核对程序会报错的例子：** 跑完以后主账本改一个比特，退 3 [C23]；少一行、种子不对、权重不对，都退 2 [C24]。
- **作业的替身测试：** 39 条全过 [C25]。包括主账本没有正常结束就不起，盘不足就等，让卡后能接着跑。
- **三颗合计的核对：** 6 条全过 [C26]。
- **四个脚本在 118 上整套走了一遍，没有碰卡** [C30]：
  - 清单里一个文件的摘要换掉，拒绝 [C31]。
  - 正常挂上，两窗先过一遍，然后等主账本 [C32]；重复挂，拒绝 [C33]。
  - 让卡，以 9 停 [C34]；让卡文件还在时再起，拒绝 [C35]；拿走以后接着跑，没有重做那两窗 [C36]。

演练换掉的地方列在文件里：作业目录、会话名，以及因目录一行改变的程序摘要 [C37]。

**没试的：** 在卡上真跑。起跑后每张卡先跑两窗，就是试这一步 [N01]。

## 5. 风险

- 主账本那条线若没有正常结束，它一直等到 12-16 12:00，然后自己退出，不会抢卡 [C48]。
- 主账本现在被我的核对拖慢过一段。核对 14:59:31 停了，批准 r7 后会再起，同样会拖慢 N2 [N02]。
- 一片限时 6 小时。失败重试一次，再失败就停下等我，不会接着烧卡 [C49]。

没有读标签，没有删文件，没有动别人的进程 [N01]。

## 6. 文件

| 文件 | 出处 |
|---|---|
| 起跑、再起、让卡、进度四个脚本 | [C10][C11][C12][C13] |
| 作业 `n2zero_job.sh`；入口 r6；和 r4 的差别全文 | [C50][C51][C52] |
| 每片核对 `check_n2.py`；三颗合计 `total_n2.py` | [C53][C54] |
| 验收计划；首次运行前记下的摘要 | [C55][C56] |
| 作业测试、合计测试、演练的原始输出 | [C57][C58][C59] |

入口 r6 只用在零幅 N2 上，和停报里请你批的 r7 无关 [N02]。

```access
READ   | pc  | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet
READ   | pc  | T5\cl1175_approval_118_dense_main_rewrite_ctrain_resume_ndp07_path
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
WRITE  | 118 | /home/thsxw/dense_main118_20261214
READ   | 118 | /home/thsxw/dense_n1zero118_20261213
READ   | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202
READ   | 118 | /mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1
```

```claims
C01 | sha | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\DISPATCH_CL1187_118_SCHEDULE_DENSETNT_THEN_NDPNET.md | fa4418c23fe80ddf2b3f06d17a79e57df4eb5af71de76f64faad28247d30067c
C02 | sha | T5\cl1175_approval_118_dense_main_rewrite_ctrain_resume_ndp07_path\APPROVAL_CL1175_118_DENSE_MAIN_REWRITE_AND_CTRAIN_RESUME_BY_SHA.md | fc6d94226aa1e913df24b96b9a24d343d4641f46038710cc5df9530b07872723
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\scripts\arm118_n2zero_01.sh | 8f903f1b8e5de0cf487980987db1811d393ff4ac8bbcebd1ad09213cef545c6a
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\scripts\again118_n2zero_01.sh | a55e6a3e52b376c9990a1e033b17f02846b92bcdd5cf949b59675b423b59f42b
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\scripts\yield118_n2zero_01.sh | b68522f7b1abdb876a83d5196aa7921aa3268c1be64f5913f1ee0a0812575fb9
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\scripts\progress118_n2zero_01.sh | 89bf8e7365e90ef380c53ea2f5d4b27237e237c68c204599b279943efd5691e5
C20 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1175_n2prep_test_01 | regex ^cases 10 failed 0 RESULT PASS | exactly 1
C21 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1175_n2prep_test_01 | regex ^PASS real model: | exactly 2
C22 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1175_n2prep_test_01 | regex ^PASS two rows of the main file changed: exactly these two are stored, | exactly 1
C23 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1175_n2prep_test_01 | regex ^PASS one bit of the main file changed after the run: the digest tells, exit 3 3$ | exactly 1
C24 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1175_n2prep_test_01 | regex ^PASS (one row less counted)?(checked as another seed)?(checked with another weight)?: exit 2 2$ | exactly 3
C25 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\outputs\test_n2_job_04.txt | regex ^PASS \d\d | exactly 39
C26 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\outputs\TEST_TOTAL_N2_01.txt | regex ^PASS \w+ exit [02] | exactly 6
C30 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_n2zero_rehearsal_01 | regex ^PC_END .* EXIT 0$ | exactly 1
C31 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_n2zero_rehearsal_01 | regex ^/home/thsxw/dense_n1zero118_20261213/shards/s01\.txt: FAILED$ | exactly 1
C32 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_n2zero_rehearsal_01 | regex ^DIGESTS_OK 42 files$ | exactly 1
C33 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_n2zero_rehearsal_01 | regex ^REFUSED: session n2zero_reh exists$ | exactly 1
C34 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_n2zero_rehearsal_01 | regex ^2026-12-14T14:58:14\+08:00 JOB_END lanes rc 9 9 shards done 0 of 36 | exactly 3
C35 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_n2zero_rehearsal_01 | regex ^REFUSED: YIELD exists$ | exactly 1
C36 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_n2zero_rehearsal_01 | regex ^2026-12-14T14:59:16\+08:00 JOB_END lanes rc 9 9 | exactly 1
C37 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\outputs\REHEARSAL_01_REPLACED.txt | d613741990785be6bfd9864f793d4e369d4c4eabeea1c3ef8439ffd0128fcf55
C40 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\noise118_readiness\HOURS118_20261213.txt | regex ^FORWARDS windows 5858 main_with_O 3299254 N2_without_O 3150786 | exactly 1
C41 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\code\n2zero_job.sh | 17 | contains "lane_over() {"
C42 | output | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\SCHEDULE_118.txt | regex ^ZERO_N2 three seeds, both cards, 9\.9 h, | exactly 1
C43 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\code\n2zero_job.sh | 13 | contains "LINE=30000000000"
C44 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\code\n0_ledger_r6.py | 513 | contains "if base.get(key) == made:"
C45 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\code\n2zero_job.sh | 45 | contains "GATE_V_HIT $tag rows not bitwise equal"
C46 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\code\n2zero_job.sh | 76 | contains "&& rc=6;"
C47 | line | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\DISPATCH_CL1187_118_SCHEDULE_DENSETNT_THEN_NDPNET.md | 84 | contains "DenseTNT 噪声整套以 118 的主账本作基准"
C48 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\code\n2zero_job.sh | 14 | contains "CAP=$(date -d '2026-12-16T12:00:00+08:00' +%s)"
C49 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\code\n2zero_job.sh | 13 | contains "LIMIT=21600"
C50 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\code\n2zero_job.sh | 55b8152904dd68109d14a469046af5e422a5a5f59d33f2bb7119d94daf9d4f86
C51 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\code\n0_ledger_r6.py | 48bd192fa1072181bb70ec4ede916c0228ef768810e05c067a80ab73d317f60a
C52 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\outputs\R6_DIFF.txt | eabbfa38eb04f35f05c27980acc5d4df225d1dce022dedbc6b54093fb2a8cff8
C53 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\code\check_n2.py | ae4c6a52f406444a02c79f295e2dd2724e9904e8eb19f687bb1c307537886f95
C54 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\code\total_n2.py | 13d039ef6216df661ecdbc4c338cd7267e5f275207f1de01a5c77a91429385ba
C55 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\ACCEPTANCE_PLAN_CL1175_N2ZERO.md | 52e4ab40e097d9bc08e8358237f858336da09a59aadf6f881ba24d15bfcf80c2
C56 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\PLAN_DIGESTS_ARM_01.txt | ccb1daecc41ea77f1c889e5aa4bedf779ac85394124c4b7e8740546e1697c458
C57 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\outputs\test_n2_job_04.txt | cfdfe825434577d6bcced585697c4beee8f2d25287e37ed4fabd383ac9779e4c
C58 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\outputs\TEST_TOTAL_N2_01.txt | b56fbd6acc96a6f40c41779c9fb56462b56958863c8d207ba05907241c095a6d
C59 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_n2zero_rehearsal_01 | 5e9192b09240371972f88f4d2c88729536d9a45b2a46c1b39c59d990744069f5
N01 | nocode | 本会话的设计、动作和打算；如实列出
N02 | nocode | 由上面几行和脚本推出的判断
```

