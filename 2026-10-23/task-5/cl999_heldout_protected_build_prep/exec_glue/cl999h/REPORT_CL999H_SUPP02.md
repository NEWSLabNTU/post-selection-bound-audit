# CL999H 补充 02 交回：`policy.json` 已按原字节取回，本机摘要与扫描表、清单条目都相同；本机摘要清单换成 27 行的第二版 [C01][C05][C06]

Tier 1 - 判错的代价是取回的字节与原件不一致；恢复途径：241 上只读一个文件、没有写任何字节，本机文件可按摘要清单重核、可删后重取。[N01]
Action: none
写于 2026-12-11 14:02，会话「留出套用连接」。补充 02 [C01]，回执 [C02]。交给「留出线7b」，抄送统筹。[N01]

## 1 做了什么

- 241 上一次只读调用 #6779，先跑 nvidia-smi 与 free -g。在打印之前核过：是普通文件，摘要与字节数等于扫描表里 `registered/policy.json` 那一行，五类判定计数为 0 [C03][C04][C07]。这条记录按请求摘要等于脚本摘要来认领 [C08][C09]。[N01]
- 本机解码后，16 进制文本摘要、解码后摘要、落盘摘要都对上 [C05]。落盘摘要与已取回的登记清单里的条目相同 [C06]。本机扫描五类计数为 0，结果 PASS [C10]。文件在 `exec_glue\cl999h\summaries\registered\policy.json` [C11]。[N01]

## 2 本机摘要清单

- 第一版 `SHA256SUMS_SUMMARIES_CL999H.txt` 已随补充 01 交出，我没有改它。新写第二版 `SHA256SUMS_SUMMARIES_CL999H_02.txt`，27 行：第一版的 26 行原样不变，另加 `registered/policy.json` 一行 [C12]。在 `summaries\` 下逐行核对全部通过 [N01]。[N01]
- 本轮的脚本、工具、241 记录和第二版清单另有一份校验清单 [C13]。[N01]

## 3 没做的

- 241 上没有写任何字节，没有重跑程序，没有读 H5，没有碰访问记录 [C03][N01]。[N01]
- 不写读数或解读。交回后停下，解读归你。[N01]

SUPERSEDED-OK SHA256SUMS_SUMMARIES_CL999H.txt 第一版本机摘要清单，26 行，缺 policy.json，由第二版取代

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_02_CL999H.md | cf49a5cdd037c901a4294dcbf0dbc791cdeb7d8fc46477ca4be24ddfdce48ae3
C02 | output | T5\cl999_heldout_protected_build_prep\CLAIMS_SUPPLEMENT_02_CL999H_2.txt | regex ^RESULT: PASS$ | exactly 1
C03 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6779_stdout.txt | d0a7c3e73a5ad55d91f7800074a9edeab2fd63d7f5d71a305ae0e1c0f9a753ce
C04 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6779_stdout.txt | 8 | contains "CHECK P registered/policy.json bytes 148422 digest MATCH deciding 0"
C05 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\extract_h06_out.txt | 1 | contains "hextext MATCH decoded MATCH on_disk MATCH"
C06 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\extract_h06_out.txt | 2 | contains "AGAINST_MANIFEST registered/policy.json MATCH"
C07 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\DIGESTS_SCAN_CL999H_241.tsv | regex ^registered/policy.json.148422.3dcf5451993a9368853fde1ae4437377ae2f272544b11b909133a2b2af66eec1 | exactly 1
C08 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6779_meta.json | 5 | contains "5e3e350ff51a5426a2cf9f6df983f585701dddb3fa0bcb8bd2d810ca8593df80"
C09 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\launch\h06_fetch_policy_241.sh | 5e3e350ff51a5426a2cf9f6df983f585701dddb3fa0bcb8bd2d810ca8593df80
C10 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\extract_h06_out.txt | 4 | contains "RESULT PASS"
C11 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\policy.json | 3dcf5451993a9368853fde1ae4437377ae2f272544b11b909133a2b2af66eec1
C12 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\SHA256SUMS_SUMMARIES_CL999H_02.txt | db138cb27b06739d725ff1b6add6b7fe280c13b5351bba9483ee80d75f6d27f5
C13 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\SHA256SUMS_CL999H_SUPP02.txt | eccadcd6c0165224ccb1eaf5ad2c18ec176d33f660a40d42d7870e57c91fcbc7
N01 | nocode | delivery of CL999H supplement 02: policy.json fetched by original bytes and checked; second local checksum list
```
