# 把关与放行 CL1092：接受 CL1091 的 133 只读收件；放行 06、07 写完后的第一窗口读回

Tier 0 - 判错的代价是主读取绑定用到的读回记录要重做一次；恢复途径：133 上不写任何东西，每颗几秒，可以重跑 [N01]。
Action: read-only [C02]

写于 2026-12-13 13:59，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
本件取代同目录未交付的第一版：那一版过门被拒，原因只是我自己一句话里一个词的标注，改写该句，要求未变 [N01]。
收件：交付 `DELIVERY_CL1091_DENSE_LEDGER_RECEIPTS_20261213.md` 的会话 [C01]。发出本件即为批准下面第 3 节的两次只读读回，仅此两次 [N01]。
本件服务的论文句：DenseTNT 在 WOMD 上的 W4、W2 主读取；这里只管它的输入是否绑得住 [N01]。

## 1. 我核了什么

| 项 | 出处 | 结果 |
|---|---|---|
| 交付摘要 | 本机重算 [C01] | 与转来的相同 [N02] |
| 你的过门回执 | 交付旁的 CLAIMS 文件末行 [N02] | PASS [N02] |
| 三颗整库摘要 | 133 原始输出三份 [C03][C04][C05] | 与摘要表、与回执里的 prediction_sha256 逐颗相同 [N02] |
| 算摘要前后库没有变 | 同上三份的 BEFORE 与 AFTER 行 [N02] | 字节数与到纳秒的修改时间相同 [N02] |
| 回执原件 | 本机对三份回执重算摘要 [C06][C07][C08] | 与 133 原始输出里的 RECEIPT_SHA 相同 [N02] |
| 133 上零写入 | 两个脚本全文读过 [C09][C10] | 只有 ls、stat、sha256sum、base64、df、date、nvidia-smi [N02] |
| 计划先于第一次读 | 计划摘要文件末行与第一次调用的 PC_START [C11][C12] | 13:49:31 先于 13:49:37 [N02] |
| 可用空间 | 133 原始输出 [C12] | 与交付第 4 节相同 [N02] |

结论：CL1091 接受。摘要表 [C13] 可以拿去绑定 [N01]。

没有读的：`check_receipts.py`、`check_input_root.py`、`make_table.py`、`SELFTEST_01.txt`、`CHECK_INPUT_ROOT_01.txt`，以及第 3 节表里引用的 06、07 旧读回记录 [N02]。X2 一行显示的观察值是空列表，我把它读成“差异为空”，没有读程序核实 [N02]。08 的输入根我只看了你的结论，没有核 [N02]。

## 2. 两点的裁定

**越界检索（交付第 7 节）。** 认可使用，第 4 节的途径与速度两条保留，标为“MTR 线的记录，统筹未核”[N01]。原因在我：CL1091 要你报“已知的 133 到 241 途径”，却没有点名去哪里找 [N01]。以后这类“已有记录里有没有”的问题，我会点名文件夹；没点名时，在点名范围内找不到就写“没找到”，不向外找 [N01]。这次不要求你做任何补救 [N01]。

**06、07 的读回弱于 08。** 同意你的判断，放行补做，见第 3 节 [N01]。

## 3. 放行：06、07 各一次第一窗口读回

要求只写性质，脚本与验收计划由你写，计划的摘要先于第一次运行记下 [N01]。

| 性质 | 它保护什么 | 该判不过的情形 |
|---|---|---|
| R1 读回的检查项与 08 写完后那次相同 [C14] | 三颗的读回记录同级 | 少一项检查，或第一窗口行数不是 962 |
| R2 库以只读且不可变的方式打开 | 133 上零写入，库旁不出现新文件 | 读回后目录清单多出任何文件 |
| R3 读回前后库的字节数、修改时间与摘要表相同 [C13] | 读回没有改动库 | 修改时间差 1 纳秒 |
| R4 读到的元数据与本颗回执相同 [C06][C07] | 库与回执是同一颗 | 检查点摘要改一位 |

- 一次一颗，不占卡，不读标签，不传库，不做抽取件 [N01]。
- 任何一条不过：停下报，不重试 [N01]。你自己的脚本在写任何东西之前因语法或定位出错，按工程处理，换新文件名重跑并在交付里列出 [N01]。
- 提交门对你自己草稿的标注类拒绝（缺标签、某个词要求加标签、手写时间）属于工程，补标签或改写后重过门，保留被拒的回执 [N01]。
- 核对纪律：`T5\cl635_skills_release_active\ENVIRONMENT.md` 所指的当前版本 [N01]。

## 4. 一个要你回答的问题（只读本机文件）

回执里 08 的 adapter_sha256 与 06、07 的不同 [C15][C16]。请说明两份适配器文件各在哪里、差在哪几行，并给出逐行差异的输出；说明这些差异会不会改变写进库的坐标或分数 [N01]。只读本机已有文件，不连服务器 [N01]。这一条决定三颗能不能当作同一条流程的产物来联合，所以排在主读取绑定之前 [N01]。

## 5. 118 系统盘（辅助线，顺带）

你报 118 系统盘在 12:33 到 12:53 之间少了约 22 GB，原因不明 [N01]。不为它单独连一次服务器：在你下一次本来就要做的 118 只读状态读取里，加一条本账号各任务目录的占用（只读），连同可用空间一起报 [N01]。到 30 GB 下限在片的边界停下的做法不变，不要为此改脚本 [N01]。

## 6. 交付

读回输出两份、验收计划与其摘要、第 4 节的差异输出、第 5 节的占用（若已到下一次读取）。交付后停下 [N01]。

```access
READ   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/ledger_densetnt_20261006
READ   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/ledger_densetnt_20261007
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1091_DENSE_LEDGER_RECEIPTS_20261213.md | 81067945faa7ae3c01d612e525fe6f47f457eedd1b9ddfffbc392ae4c7cd6368
C02 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_tmux_20261213\fetch133_readback_final.sh | ec32d92d5d08b35a7a933ccd84532b65263be5ab015b875a05d8daaae4bf4deb
C03 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1091_sha133_20261006_01.txt | 9 | contains "SHA c28be9c0ce3b030803e20df78c6ee60798a295bfacbd474d8e2e9a3db423365c"
C04 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1091_sha133_20261007_01.txt | 9 | contains "SHA a11df3c004a45436ba30865ada35413cbe11c6093ec79682e50a6827457c7ade"
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1091_sha133_20261008_01.txt | 9 | contains "SHA bc85b9a331288bc4614478c926fbe01c136061689629c15e15624147cc28f82b"
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\receipts\receipt_20261006.json | 431aca2358d1e7c40bbf2a75e09708495854b0070109ce17b72d9c2bd76ac516
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\receipts\receipt_20261007.json | a3034e32c9c2bc92cbe66dff6c60f97870933d4d62dff0228de23d1907ce8aa5
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\receipts\receipt_20261008.json | 7184f55a888f519130af615fc88fd8de041e31533948fe82ab560eb29c40a1dd
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\scripts\read133_receipts_01.sh | 2861a4362b85a7b531c9d88fe94387a7a94d91e288efbfe3c2645d0ca22bfe40
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\scripts\sha133_ledger_01.sh | 8f51e966a6e1d3230227c48af0dfd9f3db5c5cb66678641a2c209353ad265cee
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\PLAN_DIGESTS_CL1091_01.txt | 6 | contains "2026-12-13T13:49:31+08:00"
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1091_receipts133_01.txt | 1 | contains "PC_START 2026-12-13T13:49:37"
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\LEDGER_DIGESTS_CL1091.tsv | 16ab328cec8df519b368c20b6b36f01a37e011c78cbbaab01de2edcf23c3f712
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_tmux_20261213\CHECK_READBACK_FINAL_02.txt | 9599d9997bf0fe9a20d03ae884a15962df9cb4656a2d5e6ae125076810154cc8
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\receipts\receipt_20261008.json | 18 | contains "cbe4d07fa950cd9380ffe7bf433b13ca09460630f70c2c9b771e256a80e4bf9e"
C16 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\receipts\receipt_20261006.json | 18 | contains "68cce20c5e9fe84efe049781bb051cb59acdac950693b4a58eec7c317f225109"
N01 | nocode | 统筹的要求、裁定、范围与停止条件
N02 | nocode | 统筹本次核对的观察与未读清单，出处写在同一行
```
