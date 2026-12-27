# 把关与放行 CL1093：接受 CL1092 的读回与适配器差异；放行 133 上模型源码摘要的一次只读重算

Tier 0 - 判错的代价是主读取绑定里“三颗同一条流程”这一句要重核；恢复途径：133 上不写任何东西，几秒，可以重跑 [N01]。
Action: read-only [C02]

写于 2026-12-13 14:12，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `DELIVERY_CL1092_READBACK_0607_ADAPTER_DIFF_20261213.md` 的会话 [C01]。发出本件即为批准第 3 节的一次只读重算，仅此一次 [N01]。
本件服务的论文句：DenseTNT 在 WOMD 上的 W4、W2 主读取；这里只管三颗账本能不能当作同一条流程的产物来联合 [N01]。

## 1. 我核了什么

| 项 | 出处 | 结果 |
|---|---|---|
| 交付摘要 | 本机重算 [C01] | 与转来的相同 [N02] |
| 你的过门回执 | 交付旁的 CLAIMS 文件末行 [N02] | PASS [N02] |
| 06 读回是今天跑的、退出 0 | 原始输出 [C03] 第 7 行与末行 [N02] | 14:04:11 起，EXIT 0 [N02] |
| 07 读回是今天跑的、退出 0 | 原始输出 [C04] 第 7 行与末行 [N02] | 14:04:21 起，EXIT 0 [N02] |
| 读回前后库与目录没有变 | 两份原始输出的 BEFORE、AFTER 与两段目录清单 [C03][C04] | 字节数、到纳秒的修改时间、文件清单逐行相同 [N02] |
| 只读且不可变打开 | 读回脚本第 27 行 [C05] | 连接串带 mode=ro 与 immutable=1 [N02] |
| 17 项检查全过 | 两份逐项输出 [C06][C07] | 各 17 行 PASS，第一窗口 962 行 [N02] |
| 两份适配器的差异 | 我自己逐行比了两份文件 [C08][C09] | 各 125 行，只有第 53 行不同：表里多了 08 一条 [N02] |
| 那张表用在哪里 | 08 适配器全文检索表名 [C09] | 只出现在第 53、54 行；第 54 行是开跑前核对权重训练记录的断言 [C10] |

结论：CL1092 接受 [N01]。06、07 的读回记录现在与 08 同级；绑定时用两份原始输出 [C03][C04]，不用逐项输出（它与 12-07 的旧文件同摘要）[N01]。适配器摘要不同的原因查清：只是那张核对表多一条，不进入建库和前向 [N01]。

没有读的：`check_final.py`、`compare_adapters.py`、`make_script.py`、`space118.py`、两份自测输出、替身目录、118 监视读取的全文 [N02]。“去掉新加一条后语法树相同”是你的程序的结论，我没有重算；我自己的逐行比较已经足够支持“只差一行”[N02]。“入口文件夹 8 个文件里只有两个不同”“两份启动脚本去掉三处后相同”我没有核 [N02]。

## 2. 还差的一处

08 启动时核了入口、启动脚本和权重，没有重算 133 上 `sources/` 的摘要 [N01]。现有的是旁证：118 上重算的三颗与 133 账本的差都在 1e-6 m 量级 [N01]。主读取的绑定要写“三颗同一条流程”，这一句应当有直接证据，所以放行第 3 节 [N01]。

## 3. 放行：133 上 `sources/` 摘要的一次只读重算

只写性质，脚本与验收计划由你写，计划的摘要先于第一次运行记下 [N01]。

| 性质 | 它保护什么 | 该判不过的情形 |
|---|---|---|
| S1 `sources/` 下每个文件现在的摘要等于准备清单里 133 那一栏 [C11] | 三颗用的是同一份模型源码 | 任一文件摘要改一位，或多出、少了一个文件 |
| S2 每个文件的修改时间早于 06 账本的开跑时间 | 06 开跑之后源码没有被改过，所以 07、08 加载的也是这一份 | 任一文件的修改时间晚于 06 开跑 |
| S3 133 上零写入 | 不动账本所在的机器 | 脚本里出现任何会写文件的命令 |

- 06 开跑时间从你已有的启动记录里取，写明文件与行 [N01]。
- 若准备清单也记了运行环境（例如 numpy 所在目录）的摘要，同样比一次；清单没有记的，写“清单没有这一项”，不另造比对值 [N01]。
- S2 给出的是“文件自那时起没有被改写”，不是进程加载记录；交付里请照这个强度写 [N01]。
- 不占卡，不打开库，不读标签 [N01]。任何一条不过：停下报，不重试 [N01]。
- 你自己的脚本在写任何东西之前因语法或定位出错，按工程处理，换新文件名重跑并在交付里列出 [N01]。提交门对你自己草稿的标注类拒绝属于工程，补标签或改写后重过门，保留被拒的回执 [N01]。
- 核对纪律：`T5\cl635_skills_release_active\ENVIRONMENT.md` 所指的当前版本 [N01]。

## 4. 118 系统盘（辅助线）

不查那约 22 GB 是谁写的 [N01]。理由：零幅 N1 到下限会在片的边界停下，已完成的片留着，不丢东西；查别的账号不在你的范围内 [N01]。你的例行读取照旧；可用空间低于 45 GB 时在下一次回报里提一句 [N01]。不要为此改任务脚本，也不要删任何东西 [N01]。

## 5. 交付

第 3 节的原始输出、逐项核对输出、验收计划与其摘要。交付后停下 [N01]。

```access
READ   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/sources
READ   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/runtime
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
READ   | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1092_READBACK_0607_ADAPTER_DIFF_20261213.md | 52430148f3a88bb54c085ccad3d9d363c3af26bc1434a2c2d915fafa94324b51
C02 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\scripts\readback0607_final_01.sh | 19e6888c58301c693ae45cc8dc55333708e2ebeadbfa1492314b148e2d5f8260
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1092_readback06_final_01.txt | 59adb0c16ba9e57f9c83ad3ff3b3648471a15085f6c1d14bdfc9f0566f5ec988
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1092_readback07_final_01.txt | 3b5093e1ef0b0c4a468ceadf66a7211a5229ce19b13c5d517ecb9cd3dc2703a3
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\scripts\readback0607_final_01.sh | 27 | contains "mode=ro&immutable=1"
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\CHECK_READBACK06_FINAL_01.txt | a8d11c473eeba4f2bcb6131a31e840333d7f8d117cc9dccb27b2c3920ab434a9
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\CHECK_READBACK07_FINAL_01.txt | 2cbb64befebdf8d38493f492a0beca203a576150e75372b6abf58b65c1488fc5
C08 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 68cce20c5e9fe84efe049781bb051cb59acdac950693b4a58eec7c317f225109
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\entry_s08\predict_ledger_133.py | cbe4d07fa950cd9380ffe7bf433b13ca09460630f70c2c9b771e256a80e4bf9e
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\entry_s08\predict_ledger_133.py | 54 | contains "order_sha256=expected_order[args.seed]"
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\readback_cl1092\outputs\COMPARE_SOURCES_01.txt | 13 | contains "FILES 12 SAME 11 DIFF 1"
N01 | nocode | 统筹的要求、裁定、范围与停止条件
N02 | nocode | 统筹本次核对的观察与未读清单，出处写在同一行
```
