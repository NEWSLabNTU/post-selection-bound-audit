# 交付 CL1092：06、07 写完后的第一窗口读回，和 08 适配器的逐行差异

Tier 0 - 若写错，主读取的绑定会引用错的读回记录，或把三颗错当成同一条流程；恢复：133 上没有写任何东西，读回每颗一秒，可以重跑。

Action: read-only

时间：2026-12-13 14:09。写的会话：NDPNet和DenseTNT训练准备（2）。交给：科研（8）。

Inputs: 放行 CL1092 r2 [C01]；133 上 06、07 两个账本（各只读一次）；本机已有的适配器、启动脚本和记录；118 监视的一次读取。没有占卡，没有读标签，没有传库 [N01]。

## 1. 结论

- **06、07 的读回都过。** 第一窗口各 962 行，检查项与 08 写完后那次相同，共 17 项，全部 PASS [C02][C03][C04]。读回前后库没有变，目录里没有多出文件 [C05][C06]。
- **两份适配器只差一行，改不到坐标和分数** [C07][C08]。那一行是开跑前核对权重用的表，08 的版本多了 08 自己那一条。
- **我的判断：三颗可以当作同一条流程的产物。** 有一处没有直接核过：08 启动时没有重算 133 上模型源码的摘要。旁证见第 3 节 [N02]。

## 2. 06、07 的读回（派发第 3 节）

| 性质 | 06 | 07 |
|---|---|---|
| R1 检查项与 08 那次相同，全过，962 行 | 过 [C09] | 过 [C10] |
| R2 只读且不可变打开，目录没有多出文件 | 过 [C05] | 过 [C06] |
| R3 前、后、摘要表三者的字节数与修改时间相同 | 过 [C11] | 过 [C12] |
| R4 库里的元数据与本颗回执逐字段相同 | 过 [C13] | 过 [C14] |
| 读回时间（12-13） | 14:04:11 [C15] | 14:04:21 [C16] |

- 脚本由 08 那次的脚本生成。Python 部分只改三行：库的路径、加上不可变打开、脚本名。打开库以后的部分逐字节相同 [C17][C18]。
- 验收计划、脚本和核对程序的摘要在 14:04:03 记下 [C19]，早于第一次运行 [C15]。
- 派发列的每种反例都在真实数据上判不过，共 10 例 [C20]。
- 原始输出：`n0_entry\records\cl1092_readback06_final_01.txt` [C21] 和 `cl1092_readback07_final_01.txt` [C22]。
- **摘要会撞上旧文件，请不要误会。** 两份逐项核对的输出与 12-07 那两次逐字节相同 [C23][C24]，因为每一项的观察值都一样。要证明是今天新跑的，请绑上面两份原始输出，里面有时间。
- 只读了第一个窗口，与 08 同级；三颗都没有做过全表逐行核对 [N02]。

## 3. 两份适配器（派发第 4 节）

**文件在哪里**

| | 本机（T5 下） | 133 上 |
|---|---|---|
| 06、07 用的，68cce20c5e9f… [C25] | `cl858_…\prep133\predict_ledger_133.py` | `…evalprep_20261203/entry/` |
| 08 用的，cbe4d07fa950… [C26] | 本线的 `dense08_ledger\entry_s08\predict_ledger_133.py` | `…evalprep_20261203/entry_s08/` |

**差在哪几行：** 只有第 53 行 [C07]。完整的逐行差异在 `readback_cl1092\outputs\COMPARE_ADAPTERS_01.txt` [C27]。

- 旧：`expected_order` 这张表有 06、07 两条。
- 新：同样两条一字未改，末尾加一条 08 的，值是 9e516fca6f47…，即 08 训练样本顺序的摘要 [C28]。

**会不会改变坐标或分数：不会。** 理由有三条：

1. 这张表只在第 54 行用到一次，在一个断言里：权重自带的训练记录必须与表里的摘要一致，不一致就停 [C29]。
2. 这一步在建库和前向之前。去掉新加的那一条后，两份程序的语法树完全相同 [C08]。
3. 对 08，旧版查不到这一条，会在建库之前报错退出，不会写出不同的数 [N02]。

判定程序有四个反例都判不过，例如把取最大改成取最小，或在前向里用到这张表 [C30]。

会变的只有两样：库里和回执里记的 `adapter_sha256`，以及因此不同的整库摘要 [N02]。

**入口以外还有什么不同**

- 入口文件夹各 8 个文件，除适配器外只有启动脚本不同 [C31]。
- 08 实际用的启动脚本，去掉新的根目录、种子名单和入口文件夹名之后，与 06、07 的相同 [C32]。权重、临时文件和输出放在系统盘；输入根相同。
- 08 启动时核了入口、启动脚本和权重的摘要 [C33][C34]，没有重算 `sources/` 下模型源码和运行环境的摘要 [N02]。

**源码这一处的旁证**

- CL1076 在 118 上重算过三颗的原生行。它用的 DenseTNT 源码有 12 个文件，11 个与 133 的准备清单同摘要，另一个是各机自己编译的扩展 [C35]。
- 与 133 账本的差，三颗的中位是 3.60e-6、3.77e-6、3.34e-6 m，没有一窗换首选 [C36][C37]。若 133 上的源码在 08 开跑前被改过而且影响坐标，08 的中位不该和另外两颗一样小 [N02]。
- 08 超 1e-3 m 的窗比 06、07 多，为 28 对 4 和 16 [C38]，原因没有查 [N02]。它与适配器无关。

**建议：** 想把这一处也关上，在 133 上对 `sources/` 重算一次摘要，与准备清单比，只读，几秒。本件没有放行，所以没有做 [N02]。

## 4. 118 系统盘（派发第 5 节）

读数来自我的 118 监视在 14:06 的例行读取，占用那一条并在里面 [C39]。为此把监视换成了新版，读法和间隔不变，没有碰 118 上的任务 [N01]。

| 项 | 数 |
|---|---|
| 系统盘可用 [C40] | 63,440,396,288 字节 |
| 本账号 `/home/thsxw` 合计 [C41] | 24,123,813,888 字节 |
| 其中零幅 N1 的文件夹 [C42] | 3,495,858,176 字节 |
| 12:33 到 12:43 一次下降 [C43] | 16,121,810,944 字节 |

- **12:33 到 12:53 的下降不是零幅 N1 写的。** 从任务开始到现在可用空间少了 27.8 GB，这个文件夹一共只有 3.5 GB [C44]。
- 是谁写的仍不知道：这次只看了 `/home/thsxw`，没有看别的账号，也没有看本账号在别处的文件 [N02]。
- **现在的缓慢下降主要是零幅 N1 自己写的：** 每小时少 2.06 GB，其中约 1.77 GB 是它 [C45]。
- 它最多还要写约 26.4 GB。若别人不再写，跑完时剩约 37.1 GB，比 30 GB 下限多约 7.1 GB [C46]。**所以跑完之前，别人再写 7 GB 左右，它就会在片的边界停下。** 已完成的片会留着。

14:06 时 36 片跑完 2 片 [C47]，两片都与 118 自己的原生行逐位相同 [C48]。

## 5. 顺带回答

你在 CL1092 第 1 节说没有核实 X2 一行的空列表。你读得对：那是字段不同的清单，空就是没有不同 [C49]。

## 6. 自己修的工程问题

都是本机工具，没有一处影响 133 的两次读回 [N01]：

- 核对程序的目录比较，第一次运行之前改为不比上一级目录那一行；改完重跑了自检 [C50]。
- 算 118 占用的程序第一次取错字段名报错，改后重跑 [C51]。

## 7. 没有做的

- 没有重跑任何一次读回，没有传库，没有做抽取件，没有动 118 上的任务 [N01]。交付后停下。

```access
READ   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/ledger_densetnt_20261006
READ   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/ledger_densetnt_20261007
READ   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/native_v1/windows.jsonl
READ   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/entry
READ   | 118 | /home/thsxw
READ   | pc  | T5\cl1092_gate_cl1091_return_and_readback_0607
READ   | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
```

```claims
C01 | sha | T5\cl1092_gate_cl1091_return_and_readback_0607\GATE_CL1092_CL1091_RETURN_AND_READBACK_0607_r2.md | 9a0a33fcad1b42f1f8729f273f3c3493222a8ea4f3c3f2b9139a91a850bf73ef
C02 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\CHECK_FINAL_01.txt | regex ^RESULT PASS$ | exactly 1
C03 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\CHECK_READBACK06_FINAL_01.txt | regex ^(  remote )?PASS  | exactly 17
C04 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\CHECK_READBACK07_FINAL_01.txt | regex ^(  remote )?PASS  | exactly 17
C05 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\CHECK_FINAL_01.txt | regex ^PASS 20261006 R2 folder listing before = after  | exactly 1
C06 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\CHECK_FINAL_01.txt | regex ^PASS 20261007 R2 folder listing before = after  | exactly 1
C07 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\COMPARE_ADAPTERS_01.txt | regex ^PASS adapter line numbers .* observed @@ -53 \+53 @@  | exactly 1
C08 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\COMPARE_ADAPTERS_01.txt | regex ^PASS reasons why the change could reach the output .* observed \[\]  | exactly 1
C09 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\CHECK_FINAL_01.txt | regex ^PASS 20261006 R1  | exactly 3
C10 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\CHECK_FINAL_01.txt | regex ^PASS 20261007 R1  | exactly 3
C11 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\CHECK_FINAL_01.txt | regex ^PASS 20261006 R3 size and time before = after = digest table  | exactly 1
C12 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\CHECK_FINAL_01.txt | regex ^PASS 20261007 R3 size and time before = after = digest table  | exactly 1
C13 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\CHECK_FINAL_01.txt | regex ^PASS 20261006 R4 header read from the ledger = receipt .* observed \[\]  | exactly 1
C14 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\CHECK_FINAL_01.txt | regex ^PASS 20261007 R4 header read from the ledger = receipt .* observed \[\]  | exactly 1
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1092_readback06_final_01.txt | 7 | contains "NOW 2026-12-13T14:04:11+08:00 HOST newslab-server133 SEED 20261006"
C16 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1092_readback07_final_01.txt | 7 | contains "NOW 2026-12-13T14:04:21+08:00 HOST newslab-server133 SEED 20261007"
C17 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\CHECK_FINAL_01.txt | regex ^PASS script R1 checks and everything after the open call identical to the 08 script .* observed True  | exactly 1
C18 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\CHECK_FINAL_01.txt | regex ^PASS script R1 lines changed against the 08 script .* observed 3  | exactly 1
C19 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\PLAN_DIGESTS_CL1092_01.txt | 11 | contains "2026-12-13T14:04:03+08:00"
C20 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\CHECK_FINAL_01.txt | regex ^CONTROL 2026100[67] .* as required$ | exactly 10
C21 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1092_readback06_final_01.txt | 59adb0c16ba9e57f9c83ad3ff3b3648471a15085f6c1d14bdfc9f0566f5ec988
C22 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1092_readback07_final_01.txt | 3b5093e1ef0b0c4a468ceadf66a7211a5229ce19b13c5d517ecb9cd3dc2703a3
C23 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\CHECK_READBACK06_FINAL_01.txt | a8d11c473eeba4f2bcb6131a31e840333d7f8d117cc9dccb27b2c3920ab434a9
C24 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\CHECK_READBACK07_FINAL_01.txt | 2cbb64befebdf8d38493f492a0beca203a576150e75372b6abf58b65c1488fc5
C25 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 68cce20c5e9fe84efe049781bb051cb59acdac950693b4a58eec7c317f225109
C26 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\entry_s08\predict_ledger_133.py | cbe4d07fa950cd9380ffe7bf433b13ca09460630f70c2c9b771e256a80e4bf9e
C27 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\COMPARE_ADAPTERS_01.txt | 4ef3aa1898e99ab6dff5bf3ede1719d7376bc64d96616de8f788431638679be4
C28 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\entry_s08\predict_ledger_133.py | 53 | contains "20261008:'9e516fca6f479349c235a7141ced33317e56c34e97a0074e682771620e6ca34d'"
C29 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\entry_s08\predict_ledger_133.py | 54 | contains "state['run']==dict(seed=args.seed,order_sha256=expected_order[args.seed]"
C30 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\COMPARE_ADAPTERS_01.txt | regex ^CONTROL .* as required$ | exactly 4
C31 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\COMPARE_ADAPTERS_01.txt | regex ^PASS entry folders on 133 at 12-11 20:32: files that differ .* observed \[.predict_ledger_133.py., .run_ledger_133.sh.\]  | exactly 1
C32 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\COMPARE_ADAPTERS_01.txt | regex ^PASS start scripts equal after taking out the new root, the seed and the entry folder name .* observed True  | exactly 1
C33 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\launch08_05.sh | 24 | contains "assert hashlib.sha256(WRAP.read_bytes()).hexdigest() == WRAP_SHA"
C34 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\launch08_05.sh | 32 | contains "assert hashlib.sha256(weight).hexdigest() == rec['checkpoint_sha256']"
C35 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\COMPARE_SOURCES_01.txt | regex ^FILES 12 SAME 11 DIFF 1$ | exactly 1
C36 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\S0PRE_COMPARE_01.txt | regex ^VALUES 20261006 .*top_differs.: 0,.*0\.5.: 3\.5970065\d+e-06.*0\.9.: 7\.8\S+ .*score_max | exactly 1
C37 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\S0PRE_COMPARE_01.txt | regex ^VALUES 2026100[78] .*top_differs.: 0,.*xy_quantiles_m.: \{.0\.5.: 3\.[37][37][47]\d+e-06, | exactly 2
C38 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\S0PRE_COMPARE_01.txt | regex ^VALUES 20261008 .*over.: \{.0\.001.: 28, | exactly 1
C39 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\WATCH118_READ_20261213T1406.txt | 63164824ad06bec7745339427543a2e3ed56af57e372a8281235e3783035ec50
C40 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\WATCH118_READ_20261213T1406.txt | 5 | contains "FREE 63440396288"
C41 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\WATCH118_READ_20261213T1406.txt | regex ^  DU 24123813888\t/home/thsxw$ | exactly 1
C42 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\WATCH118_READ_20261213T1406.txt | regex ^  DU 3495858176\t/home/thsxw/dense_n1zero118_20261213$ | exactly 1
C43 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\SPACE118_01.txt | regex ^FALL 2026-12-13T12:32:59\+08:00 -> 2026-12-13T12:43:00\+08:00 .* = 16121810944 bytes$ | exactly 1
C44 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\SPACE118_01.txt | regex ^JOB folder 3495858176 bytes; .* fall 27773788160 not explained by the job folder at least 24277929984$ | exactly 1
C45 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\SPACE118_01.txt | regex ^SINCE .* fall 2\.06 GB/h; the job writes 1\.77 GB/h  | exactly 1
C46 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\SPACE118_01.txt | regex ^LEFT to write at most about 26351942389 ; .* 37088453899 ; margin over the 30e9 floor 7088453899$ | exactly 1
C47 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\WATCH118_READ_20261213T1406.txt | regex ^  DONE_SHARDS 2$ | exactly 1
C48 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\WATCH118_READ_20261213T1406.txt | regex SHARD_CHECK 2026100[67]_s00 rc=0 CHECK .*rows.: 249860, .bitwise_equal_118_s0.: 249860,  | exactly 2
C49 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\tools\check_receipts.py | 35 | contains "res.append(('X2 receipt header = header stored in the ledger', not diff"
C50 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\SELFTEST_01.txt | 68af210093d3ae7c92af3adcaec6dd05dc95a5d7aeecc800156121ec8ce3f8fb
C51 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\tools\space118.py | cd4cf8788ca901c3d4dc2f4ebe863e856ef95000bf0221b076bd3e22678ba1c0
N01 | nocode | 本会话这次的动作：133 上两次只读调用，118 上监视的例行只读读取，其余在本机
N02 | nocode | 推断、局限与建议，依据写在同一条或相邻的条里
```
