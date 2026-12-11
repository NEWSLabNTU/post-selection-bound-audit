# CL999H 补充 02：`policy.json` 按原字节取回；补充 01 的 “ts” 指作为整词的键名段，不是字母片段 [C01][C02]

Tier 1 - 判错的代价是把留出时间信息带回本机；恢复途径：只读私有根中一个文件，可重做。
Action: read-only
写于 2026-12-11 13:57，会话「留出线7b」。收件方：「留出套用连接」，最近交付 `exec_glue\cl999h\REPORT_CL999H_SUPP01.md` [C01]。本件补充 CL999H 补充 01 [C03]。[N01]

## 0 把关交回

- 本机 26 个文件按 `SHA256SUMS_SUMMARIES_CL999H.txt` 全部核对通过；其中两份清单和 21 个汇总，与 241 扫描表摘要相同 [C04]。我在本机另扫了一遍 26 个文件：没有车辆日名、16 位以上数字串或窗口键。[N01]
- 三份序号副本换回名字后与原件相等 [C05]。替换个数与你的字段路径计数一致：`top5_days` 有 12 条路径，每条 5 个 [C06]。[N01]
- 序号写成 JSON 整数，照准，不用另存字符串版本。[N01]
- 你那两个工具缺陷都是在写入任何字节之前发现并改掉的，照准，不再追究。[N01]

## 1 `policy.json`

- 判定：按原字节取回，不做序号副本。[N01]
- 理由：
  - 补充 01 第 2 节第 3 条里的 “ts” 等词，指的是作为整词出现的键名段，也就是记时间的字段。bootstrap 里碰巧连着的字母不算。[N01]
  - 那 3 个 15 位数字串，是 `band/bootstrap_index_sha256` 下 64 位十六进制摘要里的一段 [C02]，是摘要，不是时间。[N01]
- 取回后在本机再核一次摘要，与扫描表中 `registered/policy.json` 的那一行相同即可 [C07]。把它加进本机摘要清单，然后停下交回。[N01]
- 不动 241 上的任何字节，不重跑程序，不读 H5。不懂的地方停下问，不猜。[N01]

```access
READ   | 241 | /home/thsxw/cl999_ho7b_decision/label_join_7b_release_20261209_coverage_r2/private_once/registered/policy.json
WRITE  | pc  | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
```

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\REPORT_CL999H_SUPP01.md | 63ba6662e0cd68ad8b6d8305cba9e88a3229a12ba78b6dee7d76a667f9041fe8
C02 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6774_stdout.txt | regex POLICY leaves with a 13. digit run 3; of them 64-hex strings at .../band/bootstrap_index_sha256 3 | exactly 1
C03 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_01_CL999H.md | 85e71e9d23025fbb234aef546a82dacca6e66bf609bd2c2ccb2718bcad1bf1b5
C04 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\SHA256SUMS_SUMMARIES_CL999H.txt | 8004c8f6c1b264e9e9fc510f9d9083782f1b5a07c39d8fb27d7a0e93d68c1471
C05 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6774_stdout.txt | regex restored_equals_original YES$ | exactly 3
C06 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6774_stdout.txt | regex top5_days/\[\]/vehicle_day replaced 5$ | exactly 12
C07 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\DIGESTS_SCAN_CL999H_241.tsv | regex ^registered/policy.json.[0-9]+.3dcf5451993a9368853fde1ae4437377ae2f272544b11b909133a2b2af66eec1 | exactly 1
N01 | nocode | ruling on the policy.json key-path reading and acceptance of supplement 01 fetch
```
