# CL999H 停下：两份清单与 25 个文件的摘要全部相符；扫描 27 个文件，3 个命中“车辆日名”样式，按派发停下，一个文件也没有取回 [C09][N01]

Tier 1 - 判错的代价是把留出车辆日名带回本机，或取回的字节与封存不一致；恢复途径：本轮在 241 上只读两次、没有写任何字节，本机没有取回任何汇总，可照裁定重做。[N01]
Action: none
写于 2026-12-11 12:45，会话「留出套用连接」。派发为 CL999H（`DISPATCH_CL999H_FETCH_…`，回执写 PASS），为什么不用摘要声明引用见第 5 节。交给「留出线7b」，抄送统筹。[N01]

## 0 结论

- 第 1 步做完：两份清单的摘要已算出。登记清单列 22 个文件，与派发要求的数目相同 [C08]。清单列出的 25 个文件，摘要逐个与清单相符，不符 0 个 [C07][C21]。[N01]
- 第 2 步做完：扫描两份清单与 25 个文件，共 27 个，其中 24 个各类计数为 0，3 个有命中 [C09][C20]。命中的全是“车辆日名”样式（`YYYY.MM.DD_veh-N`），没有 16 位时间戳、录制名或窗口键 [C04]。[N01]
- 派发写明“任一命中不为 0，就停下报告，不取回该文件”。[N01] 所以停在第 3 步之前，24 个为 0 的也没有取回；`exec_glue\cl999h\sealed_summaries\` 没有建。怎么往下走，见第 4 节。[N01]

## 1 两份清单（241 上的私有根，按原字节算）

- 27 个文件（两份清单加 25 个列出的文件）的 64 位摘要都在表 `exec_glue\cl999h\DIGESTS_SCAN_CL999H_241.tsv` 里 [C22]，一行一个文件，带字节数、与清单比对的结果和各类扫描计数。表由脚本从 #6759 的控制台记录逐行转出，没有手抄 [C23][C04]。下面两张表只列字节数与计数。[N01]

| 清单 | 字节 | 条目 | 标签 |
|---|---|---|---|
| `registered_manifest.json` | 2106 | 22 | [C04][C08] |
| `supplementary_manifest.json` | 272 | 3 | [C04] |

- 两份清单都是“相对路径 → 64 位摘要”的扁平表。条目只在 `registered/` 或 `supplementary/` 下，没有列 `mask_reconciliation.json`、`events.jsonl`、`failure.json` [C04][C17]。[N01]

## 2 每个文件的摘要与扫描计数

- 判定列看 ts16、rec、day、veh、wkey 五类之和；frac16、int13、ts16hex 只列出，不参与判定，定义见第 3 节 [C17][C18]。[N01]

| 文件 | 字节 | 与清单 | ts16 | rec | day | veh | wkey | 判定 | frac16 | int13 | ts16hex | 标签 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `registered_manifest.json` | 2106 | 清单本身 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | [C04] |
| `supplementary_manifest.json` | 272 | 清单本身 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | [C04] |
| `registered/action_rates.json` | 2897 | MATCH | 0 | 0 | 0 | 0 | 0 | 0 | 49 | 0 | 0 | [C04] |
| `registered/b1_adjusted.json` | 1042 | MATCH | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | [C04] |
| `registered/b1_cells.json` | 3833 | MATCH | 0 | 0 | 0 | 0 | 0 | 0 | 44 | 0 | 0 | [C04] |
| `registered/b2_auc.json` | 1042 | MATCH | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | [C04] |
| `registered/b3_marginal.json` | 397 | MATCH | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 | [C04] |
| `registered/contrasts_theta.json` | 61441 | MATCH | 0 | 0 | 243 | 243 | 0 | HIT | 508 | 0 | 0 | [C04] |
| `registered/coverage.json` | 405 | MATCH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | [C04] |
| `registered/difficulty.json` | 105742 | MATCH | 0 | 0 | 0 | 0 | 0 | 0 | 669 | 0 | 0 | [C04] |
| `registered/displacement_v11.json` | 23905 | MATCH | 0 | 0 | 243 | 243 | 0 | HIT | 238 | 0 | 0 | [C04] |
| `registered/m2_diagnostics.json` | 284 | MATCH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | [C04] |
| `registered/matching_rates.json` | 1395 | MATCH | 0 | 0 | 0 | 0 | 0 | 0 | 18 | 0 | 0 | [C04] |
| `registered/o10.json` | 560 | MATCH | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | [C04] |
| `registered/o11_totals.json` | 1062 | MATCH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | [C04] |
| `registered/o16.json` | 1538 | MATCH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | [C04] |
| `registered/o18_joint.json` | 2762 | MATCH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | [C04] |
| `registered/o18_marginal.json` | 18296 | MATCH | 0 | 0 | 0 | 0 | 0 | 0 | 60 | 0 | 0 | [C04] |
| `registered/o3_pairs.json` | 708 | MATCH | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | [C04] |
| `registered/o3_selection.json` | 372 | MATCH | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | [C04] |
| `registered/policy.json` | 148422 | MATCH | 0 | 0 | 0 | 0 | 0 | 0 | 1471 | 3 | 0 | [C04] |
| `registered/q9.json` | 2574 | MATCH | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | [C04] |
| `registered/speed.json` | 6310 | MATCH | 0 | 0 | 0 | 0 | 0 | 0 | 55 | 0 | 0 | [C04] |
| `registered/theta_descriptors.json` | 14479 | MATCH | 0 | 0 | 60 | 60 | 0 | HIT | 160 | 0 | 0 | [C04] |
| `supplementary/a.json` | 7175 | MATCH | 0 | 0 | 0 | 0 | 0 | 0 | 82 | 0 | 0 | [C04] |
| `supplementary/b.json` | 17587 | MATCH | 0 | 0 | 0 | 0 | 0 | 0 | 147 | 0 | 0 | [C04] |
| `supplementary/c.json` | 1869 | MATCH | 0 | 0 | 0 | 0 | 0 | 0 | 36 | 0 | 0 | [C04] |

- 三个命中文件的形状（第二次只读调用，只出计数与长度）：[C10][C15][N01]
  - `contrasts_theta.json` 与 `displacement_v11.json`：各 243 处、243 个不同的车辆日名；都出现在值里，不作 JSON 键；所有 `veh-` 命中都在车辆日名之内 [C11][C12]。[N01]
  - `theta_descriptors.json`：60 处、32 个不同的车辆日名；同样只在值里，没有 `veh-` 落在车辆日名以外 [C13]。[N01]
  - `policy.json` 的 3 个 int13 命中都是 15 位整数，不是 16 位 [C14]。[N01]

## 3 扫描怎样定义（我的读法，请核）

- 时间戳：独立的 16 位整数，前面不是数字也不是小数点，后面不是数字（ts16）[C17]。浮点数小数点后 16 位以上的数字串另计为 frac16，我不把它算作时间戳；JSON 写出的浮点数会产生大量这种数字串（例如 `policy.json` 有 1471 处）[C18][C04]。[N01]
- 录制名、车辆日名、窗口键：取 CL999D 名字过滤器里的三种样式。录制名为 `YYYY.MM.DD.hh.mm.ss_veh-N`，车辆日名为 `YYYY.MM.DD_veh-N`，窗口键为两条竖线之间的 16 位时间戳 [C16][C17]。另加一类保底：任何 `veh-` 后跟数字的串（veh）。车辆日名我算在“录制名样式”里，因为它同样标识留出的车辆与日期。[N01]
- 只列出、不判定的两列：int13 是 13 位以上的整数；ts16hex 数 ts16 命中里落在 64 位十六进制摘要里面的个数，本轮全为 0 [C04]。[N01]
- 脚本先在本机的合成替身上测过：埋入的录制名、16 位时间戳、车辆日名都被抓到；摘要不符时在扫描前停；登记少一条时停。[N01]

## 4 要「留出线7b」定的

1. **24 个为 0 的文件是否照第 3 步取回（我推荐取回）。** 这 24 个是 19 个登记文件、3 个补充文件和两份清单。做法：在 241 上再核一次摘要并重扫，以十六进制打印，到本机解码后写进 `exec_glue\cl999h\sealed_summaries\`（保留 `registered\`、`supplementary\` 两级），再核一次摘要。[N01]
2. **三个命中文件怎么办。** [N01]
   - (a) 不取回，留在 241。[N01]
   - (b) 我在 241 上只在内存里把每个车辆日名换成占位符后打印，不在 241 写任何字节；本机存遮蔽副本，报原摘要与遮蔽副本的摘要。遮蔽副本的摘要必然不等于清单里的摘要。占位规则请你定，例如按首次出现顺序编号 D001…。[N01]
   - (c) 你另定的办法。[N01]
3. **请确认第 3 节的读法：** 浮点小数部分的长数字串（frac16）和 `policy.json` 的 3 个 15 位整数，都不算“16 位数字的时间戳”。如果你认为要算，24 个为 0 的文件里有 17 个会改判为命中，取回前我需要新的规则。[C04][N01]
4. **取回的目标文件夹名。** 派发指定的 `exec_glue\cl999h\sealed_summaries\` 名字里有 sealed；闸门遇到这类路径会拒读，取回后的交回件就无法用摘要声明绑定这些文件。请你另给一个文件夹名，或明说照原名、交回件改用别的方式核对。[N01]

## 5 本轮做了什么、没做什么

- 241 上只读了两次，都在派发的读取范围内，两次之前都先跑了 nvidia-smi 与 free -g。第一次核清单、核摘要并扫描；第二次只数命中文件的形状 [C05][C06][C15]。两次都没有在 241 写任何字节，没有读 H5，没有碰访问记录，没有重跑任何程序，没有读 `events.jsonl`、`mask_reconciliation.json`、`failure.json` 或私有根里的其他文件。[N01]
- 我自己的一处错：第一次调用后，我按“最新一条 SSH 记录”去复制，拿到的是同一时刻另一会话的记录 #6758（CL1005 部署与测试的输出），不是我的。它的输出在我的控制台上显示了一次，我随即删掉了误放进 `cl999h\records` 的 4 份副本 [N01]。之后改按请求摘要认领记录：#6759 的请求摘要等于第一个脚本的摘要 [C05][C06]，#6762 的请求摘要等于第二个脚本的摘要 [C15]。[N01]
- 交回的文件：两个只读脚本、造表脚本、摘要表，以及 #6759、#6762 两次调用的记录副本；校验清单见 [C24]。都在 `exec_glue\cl999h\` 下。第一份校验清单写在造表之前，只含脚本与记录 [C19]；以第二份为准。[N01]
- 本件不用摘要声明引用派发与其回执：两者的文件名里有 SEALED，闸门拒读这类路径（第二次过闸的回执里 C01–C03 因此被拒）。派发是你在会话里直接给我的路径，我读了它和回执，回执写 PASS。[N01]
- 本件第一次过闸被拒：表里直接写了 241 上文件的摘要，闸门要求每个摘要都绑定本机文件。我没有改闸门，把摘要移进上面那张有摘要绑定的表 [C22]。[N01]
- 停在这里，等你的裁定。[N01]

SUPERSEDED-OK SHA256SUMS_CL999H_STOP.txt 第一版校验清单，写在造表之前，缺造表脚本与摘要表，由第二版取代

```claims
C04 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6759_stdout.txt | 2a4755cf9e17fd3bf09ee74f90633b18405c36e96aff179bdc99b6fb0a8b417e
C05 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6759_meta.json | 5 | contains "043d5e5127a119301e49b0d8a50ab5c458b6be878c5ca25f0b091ab14f75d8ba"
C06 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\launch\h01_check_scan_241.sh | 043d5e5127a119301e49b0d8a50ab5c458b6be878c5ca25f0b091ab14f75d8ba
C07 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6759_stdout.txt | regex ^FILE .* MATCH$ | exactly 25
C08 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6759_stdout.txt | 12 | contains "REGISTERED_ENTRIES 22 expected 22 MATCH"
C09 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6759_stdout.txt | 67 | contains "SCAN_SUMMARY files 27 zero 24 hit 3"
C10 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6762_stdout.txt | 88e4c28c0588ce8cd91ceb3e59ed52a7dc00ae6a778a2e27eed10d26908f6325
C11 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6762_stdout.txt | 9 | contains "contrasts_theta.json day_hits 243 day_distinct 243 day_as_key 0 veh_outside 0"
C12 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6762_stdout.txt | 10 | contains "displacement_v11.json day_hits 243 day_distinct 243 day_as_key 0 veh_outside 0"
C13 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6762_stdout.txt | 12 | contains "theta_descriptors.json day_hits 60 day_distinct 32 day_as_key 0 veh_outside 0"
C14 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6762_stdout.txt | 11 | contains "int13_lengths 15:3"
C15 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6762_meta.json | 5 | contains "5156ac487fdcc4b5086046e9c599c2f8731bd770181f98b4979827adc5b61b5b"
C16 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\st_main_r2.sh | 12 | contains "<DAY>"
C17 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\launch\h01_check_scan_241.sh | 25 | contains "(?<![0-9.])[0-9]{16}(?![0-9])"
C18 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\launch\h01_check_scan_241.sh | 30 | contains "[0-9]{16,}', False)"
C19 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\SHA256SUMS_CL999H_STOP.txt | 96716b3394135f9739faf0bb39c6b5558833cd055127276adaed3e1f9e1d1bed
C20 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6759_stdout.txt | regex deciding_total [1-9][0-9]* HIT$ | exactly 3
C21 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\records\ssh_6759_stdout.txt | 38 | contains "DIGEST_CHECK files 25 mismatches 0"
C22 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\DIGESTS_SCAN_CL999H_241.tsv | aa262607c76b188fe64f2da10acb6530d74bfb42e049e5193945eb94580a612b
C23 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\tools\make_digest_table.py | 5a9a0895c5e5125ce9d94e10dd7ca2fb67c112685942ea80818087d9fd9ce775
C24 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\SHA256SUMS_CL999H_STOP_02.txt | 5113869ae2d41de1a5cf49f8da7e4380455f562ee5bbc0ac47b9b6e530c02762
N01 | nocode | stop note of CL999H: manifest and file digests, scan counts and hit shapes, the scan definitions, options for 7b, what was and was not done
```
