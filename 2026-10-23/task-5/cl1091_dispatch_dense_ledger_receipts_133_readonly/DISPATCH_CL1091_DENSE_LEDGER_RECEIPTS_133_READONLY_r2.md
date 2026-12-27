# 派发 CL1091：133 上三颗 DenseTNT 正式主账本的回执与整库摘要，只读取回（主线第 1 项的收件）[C01]

Tier 0 - 判错的代价是一轮只读取回要重做；恢复途径：133 上不写任何东西，可以重跑 [N01]。
Action: read-only [C02]

写于 2026-12-13 13:42，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
本件取代同目录未交付的第一版：那一版过门被拒，原因只是一个词的标注，改写一句，要求未变 [N01]。
收件：交付 `DELIVERY_CL1081_DENSE_HOST_DIFF_20261213.md` 的会话（NDPNet 和 DenseTNT 训练准备（2））[C03]。
发送条件：负责人转发即可。本件不含读真值、占卡、写服务器、动 118 上在跑的零幅 N1 的任何授权 [N01]。

## 为什么要这一步

DenseTNT 的第一次主读取是主线第 1 项。读取线戊段回报的输入清单要三样东西才能把三颗账本绑进主读取：回执原件、整库摘要、接受读回的记录 [C04]。这三样都在你这条线手里，都没有标签 [N01]。

## 要做的（只读）

1. 取回三颗的 `receipt.json` 原件，逐字节存到 PC，各自算 SHA-256 [N01]。
2. 在 133 上对三颗 `predictions.sqlite` 各算一次整文件 SHA-256，一次算一颗，`nice -n 19` [N01]。
3. 每颗在算摘要前后各记一次字节数和修改时间 [N01]。
4. 报两处所在卷的可用空间（`df -B1`），以及你已知的 133 到 241 的传输途径（直连还是经 PC 中转）；途径只按现有记录报，不为此新开连接试探 [N01]。
5. 指出三颗各自“接受读回”的记录在 PC 上的路径和摘要；08 的我已知是你的终态交付，06、07 的请给出 [C05][N01]。
6. 08 那颗前向实际用的输入根（历史与名册），按回执或启动记录报，不由检查点位置推断 [N01]。

位置按你自己的交付：06、07 在 `/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/ledger_densetnt_<种子>/`，08 在 `/var/tmp/thsxw_dense08_root_20261211/ledger_densetnt_20261008/` [C06][N01]。

## 要守的性质

| 性质 | 它保护什么 | 必须判不过的情形 |
|---|---|---|
| 回执是原件字节 | 主读取要把回执摘要写进绑定 | 取回后在 PC 上重算的摘要与 133 上算的不同 |
| 整库摘要对应一份没在变的文件 | 传输后要靠它核对 | 算摘要前后字节数或修改时间不同 |
| 回执里记的库字节数等于实际字节数 | 回执与库是一对 | 两者不等时照实报不等，不改写 |
| 133 上零写入 | 133 的空间有别的线在用 | 脚本里出现任何写 133 文件的操作 |

验收计划由你写：每条性质一行，写明检查脚本、用来比对的值从哪里来、一个该过的例子和一个单处改动该不过的例子，计划的摘要先于第一次运行记下 [N01]。

## 不做的

- 不制作 29 GB 的紧凑抽取件，不传库。用哪种格式传、传到哪台机器，等 241 上真值来源核清之后我另行派发 [N01]。
- 不打开库内容，不算任何读数 [N01]。
- 118 上的零幅 N1 照常跑，本件不要求让卡 [N01]。

## 工程与停止

工程问题在上面的性质之内自行解决，事后写进回报。检查脚本自身的毛病修了重跑，保留两次输出。碰到下面任一情形停下来报：某颗库或回执不在上述位置；算摘要前后文件变了；回执字节数与库不符 [N01]。耗时我没有实测依据，不设远端时限；按 29 GB 一颗估，每颗几分钟，这是估计 [N01]。

核对纪律按 `DISCIPLINE_CURRENT`（见 `T5\cl635_skills_release_active\ENVIRONMENT.md`）[N01]。交付后停下 [N01]。

```access
READ   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/ledger_densetnt_20261006
READ   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/ledger_densetnt_20261007
READ   | 133 | /var/tmp/thsxw_dense08_root_20261211/ledger_densetnt_20261008
READ   | pc  | T5\cl1091_dispatch_dense_ledger_receipts_133_readonly
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
```

```claims
C01 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\REPORT_CL1084_G_r2.md | e9d146ef15cfacd93e444613a77bfca90f99435acca69034536bec78f698475b
C02 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\scripts\fetch133_s0_rows_20261008.sh | 3ba236f39fac3b19713f0be1657c98045d1c9e73df9b36129b092d7e98567a88
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1081_DENSE_HOST_DIFF_20261213.md | 8e2da3fea27e833c4eaa47dffb4489bf39ea218d09dcc68ff4df00f4169258ce
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\INPUTS_E7_DENSE.md | 481acc0d0e313f3024b475727eaae21358622aa96e34302de605383079c0aa56
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_DENSE08_LEDGER_FINAL_20261213.md | d80531db763207715ff27e40c1e97b2226409d993a59cfb90064ffdd6fef1dac
C06 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_DENSE08_LEDGER_FINAL_20261213.md | 21 | contains "/var/tmp/thsxw_dense08_root_20261211/ledger_densetnt_20261008/"
N01 | nocode | 统筹的要求、范围、估计与停止条件
```
