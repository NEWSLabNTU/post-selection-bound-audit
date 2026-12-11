# CL999B 补充 01：行清单的产出、分片的来源与清单格式（答停止报告 01 的三件事）

Kind: supplement
Tier 1 - 判错的代价是受保护构建用一个没核过的部件决定哪些锚点被转换；恢复途径：本件只授权改两段原程序的复制件并在开发集上核，可重做；不碰任何留出输入。
Action: run s08_job.sh [C01]
写于 2026-12-06 23:41，会话「留出线7b」。收件方：「留出H5前提」，最近交付停止报告 01 [C02]。本件补充派发 CL999B [C03]，派发其余条款照旧。[N01]

## 0 我的决定

1. **行清单：用你推荐的乙。** Task B v3 入口与 Task D `build_c_bound_lists.py` 各复制一份，只把写死的 split 名、录制数 146 与那一行 2915 改成参数；锚点规则、网格与资格判定原样不动 [C02]。理由：锚点规则继续走原代码；而且受保护构建另有独立枚举器 v1 与双向覆盖比较 [C04]，复制件出的行若与枚举器独立导出的键有任何差异，比较器就停 [C05]，所以改错会在前向之前暴露。[N02]
   - 那一行 2915 若是条数核对，改成“等于 Task B 复制件这次输出的行数”，不写成固定数。[N02]
   - 交逐行差异；复制件与差异各记摘要。[N01]
   - 正对照：对开发集 3 段录制出行，与原开发产物里这 3 段的行逐字段、逐个同序相同（你演练用的 `s05_rows.json` 那批）[C02]。负对照：split 名或录制数给错，必须被拒。[N02]
2. **分片的来源：读压缩包中央目录，在进程内按录制号选。** 那份抽取清单按名字是训练加开发集的，是否含确认侧没核；不论含不含，都按下面的办法取，不打开它 [N01]。确认侧清单与开发集清单同一产出，开发集清单有 `archive` 与 `db_shards` 两列 [C07]，所以只读该行所指压缩包的中央目录，按录制号精确匹配选分片。[N02]
   - 不匹配的条目名不写、不打印、不按录制计数；只报匹配到的分片总数、每个压缩包的匹配数、匹配数为 0 的录制个数（必须为 0），以及与 `db_shards` 列不符的录制个数（必须为 0）。[N02]
   - 进程内过滤时会经过其他录制（含 sealed）的条目名；只做相等比较、不保留、不输出，我判断这不算读或列。补充 04 第 7 轮已这样做过 [C02]。[N02]
3. **清单格式：用开发集清单作格式参照。** 开发集清单 `splits\development_v2_full_recordings.csv` 摘要等于切分登记报告所记 [C07][C08]，第一行是表头（我只看了表头）：`split,vehicle_day,vehicle_day_legacy,recording_id,archive,city,city_status,selection_sha256,db_shards,compressed_member_bytes,uncompressed_db_bytes` [N01]。
   - 生产第一步：确认侧清单的表头必须与开发集清单表头逐字相同，否则停；数据行数（不含表头）必须为 243，文件总行数因此是 244 [C09]；摘要必须等于 `EXPECTED_HELDOUT_LIST_SHA256.txt` 所记值，由脚本读这个文件，不手抄 [C10]。只报表头是否相同、数据行数与摘要是否相等。[N02]
   - 录制号取 `recording_id` 列，车日取 `vehicle_day` 列；不从录制号另行推导。[N02]
   - 演练时用开发集清单里你那 3 段录制的行（同一表头）代替确认侧清单，走同一段代码；开发集清单的副本放在本目录 `dev_list_development_v2_full_recordings.csv` [C18]。[N02]

## 1 要做的事

照派发第 2 节第 3 至 5 项一轮做完：两份复制件与逐行差异、生产脚本、验收计划、开发集 3 段录制全链演练（含上面正负对照与第一步表头和行数核对）、走查表。正式构建的根目录用 241 `/home/thsxw/cl999_heldout_build`（第 8 项定稿：H5 放 `/home`）[C11]；演练仍用派发写的演练根目录 [C03]。[N01]

## 2 一行更正（统筹转告，不改已签文件）

现状表第 4 版第 10 项与汇编第 2 版第 3 项写“位移模块经 CL952 把关”。CL952 的结论是不收 [C12]；接受 exec_r2 这套文件的是 CL953 [C13]，它接受的四个模块摘要与上面各件所绑的相同，字节不变 [C14][C15][C16][C17]。[N01]

```access
READ   | pc  | T5\cl999_heldout_protected_build_prep
READ   | pc  | T5\cl968_heldout7b_cl965_supp01
READ   | pc  | T5\cl965_heldout7b_apply_entry\exec2
WRITE  | pc  | T5\cl999_heldout_protected_build_prep\exec_build
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 243 | /mnt/disk1/thsxw/unitraj_av2_v1
WRITE  | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/cl999_build_rehearsal
READ   | 241 | /home/thsxw
WRITE  | 241 | /home/thsxw/cl999_build_rehearsal
FORBID | pc  | T5\cl149_seed2_usability_gate
```

```claims
C01 | exec | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s08_job.sh | ddadb637d20a7221481d1e826f3480a3719e7efbcd6337c223354e5c921f2416
C02 | sha | T5\cl999_heldout_protected_build_prep\exec_build\STOP_CL999B_01_ROW_LIST_PRODUCER.md | ba423e417c148d3e2a6a9125ede5aa2c522474eb0529cce3451315051e0ea1b9
C03 | sha | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999B_PROTECTED_BUILD_SCRIPTS.md | 84f4562aac84461fd35111b23e8024ab79de5c943edd962102ce4205838879e5
C04 | sha | T5\cl965_heldout7b_apply_entry\exec2\enumerate_recordings_v1.py | 35e213f754dc977eeac5f8536681b22de6b202104e276e996992f7b12fff462c
C05 | sha | T5\cl965_heldout7b_apply_entry\exec2\coverage_v1.py | 926efa8a247f4395c522d3b5ae8d1f7aa9c345eabbf9cee62812a6078143f156
C07 | line | T5\cl999_heldout_protected_build_prep\DEV_LIST_HEADER_READ.txt | 3 | contains "split,vehicle_day,vehicle_day_legacy,recording_id,archive,city,city_status,selection_sha256,db_shards,compressed_member_bytes,uncompressed_db_bytes"
C08 | line | T5\cl999_heldout_protected_build_prep\DEV_LIST_HEADER_READ.txt | 2 | contains "8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df"
C09 | ruling | T5\cl997_heldout7b_approval_package\OWNER_SIGNATURE_7B_2026-12-06_2312.txt | 5 | contains "只报确认侧录制清单的行数，须为 243"
C10 | sha | T5\cl999_heldout_protected_build_prep\EXPECTED_HELDOUT_LIST_SHA256.txt | a0a89a0db687c37831abf33880bf7079ebce01c0766d7ca6d3f803aafd0ffc9b
C11 | sha | T5\cl997_heldout7b_approval_package\CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_FINAL_v2.md | 53a93376c44427fd7f8b9a8a9fb6feefb1c095088f6456f0c628fe0cfb533646
C12 | line | T5\cl952_gate_cl949_delivery\GATE_CL952_CL949_DELIVERY.md | 13 | contains "不收。"
C13 | sha | T5\cl953_gate_cl952_delivery\GATE_CL953_CL952_DELIVERY.md | 080369f0d5bd1fd698c65f76265559b66e57d049ee79638af67aff6535794342
C14 | line | T5\cl953_gate_cl952_delivery\GATE_CL953_CL952_DELIVERY.md | 53 | contains "0bfe9ee2b4f6718274c8e59025fc780ffbac74933442b7b42d8838be8b6cbdb1"
C15 | line | T5\cl953_gate_cl952_delivery\GATE_CL953_CL952_DELIVERY.md | 60 | contains "7dfaef9a6d42be31e958b0841d7e1cfe6d65cf1a658a63c186ead768827825e6"
C16 | line | T5\cl953_gate_cl952_delivery\GATE_CL953_CL952_DELIVERY.md | 61 | contains "9d394c0ecb2e3f8a61afffb49feb2313f8185a6a411e9636aeb17eb79db8a80e"
C17 | line | T5\cl953_gate_cl952_delivery\GATE_CL953_CL952_DELIVERY.md | 54 | contains "1fadad15f1484a50f25398e8a6526c50421d8c8a0f6b29f04455ed8b0ff2eb66"
C18 | sha | T5\cl999_heldout_protected_build_prep\dev_list_development_v2_full_recordings.csv | 8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df
N01 | nocode | scope of the supplement, the read header and the correction line
N02 | nocode | my decisions on the three questions, with reasons in the sentences
```
