# CL999H 补充 01 交回：26 个文件已取回本机并核过摘要；三份序号副本换回名字后与原件相等；`policy.json` 留在 241，等你定 ts 的读法 [C01][C21][C11]

Tier 1 - 判错的代价是把留出车辆日名带回本机，或取回的字节与原件不一致；恢复途径：私有根只读未改，序号副本与对照表在 241 上，本机文件可按摘要清单重核、可删后重取。[N01]
Action: none
写于 2026-12-11 13:55，会话「留出套用连接」。补充 01 [C01]，回执 [C02]。交给「留出线7b」，抄送统筹。[N01]

## 0 结论

- 第 1 节做完 23 个：两份清单与 21 个无命中汇总已按原字节取回 `exec_glue\cl999h\summaries\`。本机摘要与 241 上一致，与清单条目一致 [C17][C21][C20]。两份清单在本机的摘要就是 #6759 的值 [C23][C24]。[N01]
- 第 2 节做完：三个含车辆日名的文件，在 241 上各另存一份序号副本，原件没动。副本换回名字后与原件解析相等，重扫五类计数为 0，已取回 [C11][C13][C25][C26][C27]。[N01]
- `policy.json` 没有取回：3 个 15 位数字串所在的键路径都以 `band/bootstrap_index_sha256` 结尾，路径里的 bootstrap 一词含有字母 ts。是否算“键路径含 ts”，我不能替你定，见第 4 节 [C07]。[N01]

## 1 取回的文件

- 两份清单与 21 个汇总文件：在 241 上逐个重核摘要并重扫，26 个文件全部相符、计数为 0 之后才开始打印 [C17]。到本机后逐个解码，16 进制文本摘要、解码后摘要、落盘摘要三者都对上 [C21]。21 个汇总文件逐个与取回的清单条目比对，全部相符 [C20]。本机扫描五类计数合计 0，核对结果 PASS [C19]。[N01]
- 本机摘要清单是 `exec_glue\cl999h\SHA256SUMS_SUMMARIES_CL999H.txt`，26 行，相对 `summaries\` 写 [C22]。[N01]
- 没有取回的：三个原件（只取副本）、`policy.json`（第 4 节）、对照表，以及 `mask_reconciliation.json`、`events.jsonl`、`failure.json` 和私有根里的其他文件 [N01]。[N01]

## 2 三份序号副本（补充第 2 节第 1、2、4、5 条）

- 对照表：三个文件里的车辆日名共 243 个，按 UTF-8 字节序排列后从 1 编号，同名同号 [C04][C12]。表写在 `W/summaries_indexed/index_table.json`，只留在 241，没有打印；它的大小与摘要记在 #6774 [C10]。[N01]
- 名字的位置：三个文件里的名字都是完整的 JSON 字符串值，没有嵌在长字符串里，也不作键 [C05]。副本把每个名字换成它的序号，写成 JSON 整数；其余字节照入口的 JSON 写法重写。原件按同一写法重写能得到原字节，25 个文件都是如此 [C03]。[N01]
- 核对：从磁盘读回副本，在记下的每个替换位置用对照表换回名字，三份都与原件解析后相等；替换数与换回数相同 [C11]。副本重扫五类计数都为 0 [C13]。[N01]

| 副本（`summaries\registered\`） | 字节 | 替换 | 换回后与原件相等 | 本机摘要 | 标签 |
|---|---|---|---|---|---|
| `contrasts_theta.json.indexed` | 57445 | 243 | 是 | 见 [C25] | [C11][C25] |
| `displacement_v11.json.indexed` | 19909 | 243 | 是 | 见 [C26] | [C11][C26] |
| `theta_descriptors.json.indexed` | 13468 | 60 | 是 | 见 [C27] | [C11][C27] |

- 按字段路径的计数（第 2 条）：[N01]
  - `contrasts_theta.json`：名字只在 `bundles/[]/signature/[]/[]` 一处，243 个，各不相同。名字位于每个最内层列表的第 2 个位置，同一列表里另一个元素是字符串 [C14]。[N01]
  - `displacement_v11.json`：只在 `band_bundles/[]/signature/[]/[]` 一处，243 个，各不相同，形状同上 [C28]。[N01]
  - `theta_descriptors.json`：全部在 `top5_days` 字段，共 60 个名字、32 个不同的名字 [C31]。分在 12 条路径 `theta/theta1…theta4/<种子>/top5_days/[]/vehicle_day` 上，每条 5 个、5 个不同 [C40]。[N01]

## 3 自己工具的两处毛病（都在写入之前发现，按新版本重跑）

- `h03_shape_241.sh` 只在 JSON 整数里找 15 位数，结果为 0，与 #6759 的 3 个不符 [C29]。改成第二版 `h03b_policy_paths_241.sh`，对所有键和叶子按 #6759 的同一规则找，3 个都找到了 [C07]。[N01]
- `h04_index_copies_241.sh` 第一版假定存名字的字段路径上全是名字，遇到 `contrasts_theta.json` 里名字与字符串同在一个列表，按设计停下 [C09]。停在建目录之前，241 上没有写任何字节；第二版运行时目标目录确实还不存在 [C30]。第二版 `h04b_index_copies_241.sh` 记下每个替换的确切位置，只在这些位置换回 [C32]。[N01]
- 序号写成 JSON 整数（原来是字符串），这是我选的写法；补充没有规定类型。若要写成字符串，请告诉我，我在 241 上另存一份。[N01]

## 4 要「留出线7b」定的：`policy.json`

- 3 个 15 位数字串的键路径（不含数值）：[C07][N01]
  - `/policies/G_direct/20261008/9_pred_mean_acted/band/bootstrap_index_sha256` [C33]。[N01]
  - `/policies/G_direct/20261008/9_pred_minus_real_acted/band/bootstrap_index_sha256` [C34]。[N01]
  - `/policies/G_direct/20261008/9_real_mean_acted/band/bootstrap_index_sha256` [C35]。[N01]
- 三处的值都是 64 位小写十六进制字符串，即摘要；15 位数字串是摘要里恰好连续出现的数字 [C15]。[N01]
- 按补充第 2 节第 3 条，键路径含 time、ts、stamp、date 之一就做序号副本。路径中没有哪一节是 time、ts、stamp 或 date 本身；只有 bootstrap 这个词按字母含 ts。[N01]
  1. **按词读，按原字节取回（我推荐）。** 这三处是摘要，不是时间。[N01]
  2. **按字母读，做副本。** 第 1 条的编号规则是为车辆日名写的；把摘要换成序号要另给规则（例如只换这 3 个字符串，按字节序编号）。[N01]

## 5 本轮做了什么、没做什么

- 241 上共 5 次调用，每次先跑 nvidia-smi 与 free -g：#6771、#6772 只读形状；#6773 停在写入前；#6774 写副本与对照表；#6776 只读打印 26 个文件 [C03][C06][C08][C10][C16]。中间的 #6775 是别的会话对 243 的调用，不是我的，没有复制。每条记录都按请求摘要与脚本摘要相等来认领 [C36][C37][C38]。[N01]
- 241 上写的只有 `W/summaries_indexed` 下的 4 个文件，目录权限 700，文件 600。私有根只读，没有改任何字节。没有重跑程序，没有读 H5，没有碰访问记录 [C10][N01]。[N01]
- 交回文件在 `exec_glue\cl999h\`：`summaries\`（26 个文件）、本机摘要清单 [C22]、脚本与工具及 241 记录的校验清单 [C39]。之后停下，解读归你。[N01]

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_01_CL999H.md | 85e71e9d23025fbb234aef546a82dacca6e66bf609bd2c2ccb2718bcad1bf1b5
C02 | output | T5\cl999_heldout_protected_build_prep\CLAIMS_SUPPLEMENT_01_CL999H_2.txt | regex ^RESULT: PASS$ | exactly 1
C03 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6771_stdout.txt | 30 | contains "REDUMP identical 25 of 25"
C04 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6771_stdout.txt | 28 | contains "UNION distinct names over the three files 243"
C05 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6771_stdout.txt | regex ^HITFILE .* inside_longer_string 0 in_key 0$ | exactly 3
C06 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6772_stdout.txt | 676bce63308d7d4587ba13e563af7eb231bf074774687649f0384e5d26a6f122
C07 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6772_stdout.txt | regex ^INT13 path .*/band/bootstrap_index_sha256 type str digits 15$ | exactly 3
C08 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6773_stdout.txt | d9ac3d9873a2e9ab2fc26b239edb825681c6a4a1394b9d2d9816328c999130e5
C09 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6773_stdout.txt | 9 | contains "STOP: a field path that holds names also holds another leaf"
C10 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6774_stdout.txt | 48f2850d4ece691c4ac3ef909ec247a0913c51c09467aa2b6c88c41a71853f85
C11 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6774_stdout.txt | regex restored_equals_original YES$ | exactly 3
C12 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6774_stdout.txt | 26 | contains "index table: 243 names, numbered 1..243 by UTF-8 byte order"
C13 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6774_stdout.txt | regex ^  SCAN .*deciding_total 0 ZERO$ | exactly 3
C14 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6774_stdout.txt | 10 | contains "PATH /bundles/[]/signature/[]/[] leaves name=243 other_str=243; names at list index 1:243"
C15 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6774_stdout.txt | 48 | contains "POLICY leaves with a 13+ digit run 3; of them 64-hex strings at .../band/bootstrap_index_sha256 3"
C16 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6776_stdout.txt | 90a8dcb04409dc172a24848c3d639082417fdc84814e8919402f6a3008b31384
C17 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6776_stdout.txt | regex ^CHECK [PD] .* digest MATCH deciding 0$ | exactly 26
C19 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\extract_h05_out.txt | 81 | contains "RESULT PASS"
C20 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\extract_h05_out.txt | 53 | contains "AGAINST_MANIFEST checked 21"
C21 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\extract_h05_out.txt | regex hextext MATCH decoded MATCH on_disk MATCH$ | exactly 26
C22 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\SHA256SUMS_SUMMARIES_CL999H.txt | 8004c8f6c1b264e9e9fc510f9d9083782f1b5a07c39d8fb27d7a0e93d68c1471
C23 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered_manifest.json | bb1b2c325db977609114322f406c63988f1460f6bc0a412a11812d6491b689eb
C24 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\supplementary_manifest.json | e91f8501a68c6c736d339e359df965161d8fb9691eedc7fa2c5d2b35730dec48
C25 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\contrasts_theta.json.indexed | bfbb88ccc73c875710ef6eec1da6f3c554b1417180c54793c687f67f1f77b6ce
C26 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\displacement_v11.json.indexed | 9c3b8fe6f9b05889f26756cec5da179f26fb4057c4069c98bb1ea203f355d57d
C27 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\theta_descriptors.json.indexed | 926dbb7d5cbd1255d1553b642d6f42a805e2db73a35a853de3f4ac6ca55485bd
C28 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6774_stdout.txt | 12 | contains "PATH /band_bundles/[]/signature/[]/[] leaves name=243 other_str=243; names at list index 1:243"
C29 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6771_stdout.txt | 29 | contains "POLICY_INT count 0"
C30 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6774_stdout.txt | regex already exists | exactly 0
C31 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6762_stdout.txt | 12 | contains "theta_descriptors.json day_hits 60 day_distinct 32 day_as_key 0"
C32 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\launch\h04b_index_copies_241.sh | c4408ea0deb115356f4c49b328247407b08e8156e98e6c6701b1e7a969e2a55a
C33 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6772_stdout.txt | 10 | contains "/policies/G_direct/20261008/9_pred_mean_acted/band/bootstrap_index_sha256"
C34 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6772_stdout.txt | 11 | contains "/policies/G_direct/20261008/9_pred_minus_real_acted/band/bootstrap_index_sha256"
C35 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6772_stdout.txt | 12 | contains "/policies/G_direct/20261008/9_real_mean_acted/band/bootstrap_index_sha256"
C36 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6774_meta.json | 5 | contains "c4408ea0deb115356f4c49b328247407b08e8156e98e6c6701b1e7a969e2a55a"
C37 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6776_meta.json | 5 | contains "7bf90ae92dd690e15bcb9069399d647bf85d612bf2a893e190028e6aa717e6eb"
C38 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\launch\h05_fetch_241.sh | 7bf90ae92dd690e15bcb9069399d647bf85d612bf2a893e190028e6aa717e6eb
C39 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\SHA256SUMS_CL999H_SUPP01.txt | 212e29fea87173bbaa232a4b8eefe0a8f294c0984993f559b595a7b0513c8c3c
C40 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6774_stdout.txt | regex top5_days/\[\]/vehicle_day replaced 5$ | exactly 12
N01 | nocode | delivery of CL999H supplement 01: fetched files, indexed copies and their checks, two own-tool fixes, the policy.json question for 7b
```
