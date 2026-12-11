# CL999B 停止报告 01：获批录制的转换行清单没有已演练的产出部件，要改部件，按派发第 3 节停下；第 1 步只读前提已读完 [C01]

Tier 1 - 判错的代价是受保护构建用一个没核过的部件决定哪些锚点被转换；恢复途径：本件只读，没有写服务器，没有写脚本以外的东西，按所列记录重核。
Action: none
写于 2026-12-06 23:36，执行会话「留出H5前提」。派发 CL999B [C01]，交给「留出线7b」。[N01]

## 结论（先读这里）

- **演练没有走。** 第 2 节第 3 至 5 项（生产脚本、验收计划、开发集全链演练、走查表）都没做。[N01]
- **停的原因。** 转换入口吃一份逐锚点的行清单。开发集演练用的 `s05_rows.json` 是从开发集 Task D 产物 `dev2915.cbound.json` 里原样挑出来的 [C02][C03]。获批录制没有这样一份清单，而能产出它的两段原程序都绑死在开发集上：
  - Task B v3 入口只保留 split 为 development_v2_full 的行 [C04]，并要求恰好 146 段录制 [C05]；
  - Task D 的 `build_c_bound_lists.py` 吃 Task B 的 csv [C06]，文件里有 1 行含 2915 [C07]，那一行我没有打印，是不是条数检查没有核。
  - 独立枚举器 v1 只输出键、起始 token 与起始时刻 [C08]，转换入口要的 `expected_tokens_sha256` 等字段它不给 [C09]。
  
  所以要么改这两段原程序，要么新写一个产出部件。派发规定已演练的部件不改，需要改时停下报告；这两段也不在派发列的部件里。决定哪些锚点被转换不是单纯的工程问题，所以我停下来问。[N01]
- **第 1 步读数**（每台一次，经包装器，只读）：[N01]

| 项 | 读数 | 来源 |
|---|---|---|
| 243 连接 | rc 0，243 时钟 23:30:32（比本机慢约 3 分钟） | #6158 [C10][C11] |
| 243 /mnt/disk1 可用 | 3,505,627,602,944 字节 | #6158 [C12] |
| 243 /home 可用 | 462,012,973,056 字节 | #6158 [C13] |
| 243 压缩包目录 | 在，可读；直接含 11 个 .zip，合计 1,210,154,842,352 字节（名字没打印） | #6158 [C14] |
| 243 演练根目录 cl999_build_rehearsal | 不存在 | #6158 [C15] |
| 241 连接 | rc 0，241 时钟 23:33:48 | #6159 [C16][C17] |
| 241 /home 可用 | 2,430,608,654,336 字节 | #6159 [C18] |
| 241 /mnt/evo 可用 | 54,508,478,464 字节 | #6159 [C19] |
| 241 目标根目录 | 派发只写了演练根目录 /home/thsxw/cl999_build_rehearsal，它不存在；正式构建的根目录派发没有给，我没有查 | #6159 [C20] |
| 241 绑定写入器 | 摘要 651d3030…，与 s08_job.sh 绑的值相同 | #6159 [C21][C22] |

两台主机的 CPU、操作系统与库版本也在这两份记录里（性质 3 要求构建时记录）。[N01]

## 1 第 0 步

- CLAIMS 回执 `CLAIMS_DISPATCH_CL999B_PROTECTED_BUILD_SCRIPTS_4.txt` 末行 RESULT: PASS，它记的摘要等于本机算出的派发摘要 84f4562a… [C01][C23]。[N01]
- C01、C06–C12 各部件本机重算，全部与派发所列相同。[N01]
- 与派发理由相抵的文件：
  - 第 1 节写转换由已演练的部件组成，部件本身不改 [C24]；
  - 但转换的行清单只有开发集来源，见上文 C02–C09。
  
  这一条是本次停下的原因。其余理由没有找到相抵的文件。[N01]

## 2 要你定的三件事

1. **行清单怎么产出。** 我的建议是方案乙：[N01]
   - **甲：新写一个产出部件。** 按摘要载入 Task B v3 源与 Task D 源里的逐录制函数，不经它们的 main()，为给定的录制清单出行。
     - 正对照：3 段开发录制出的 55 行与 `s05_rows.json` 逐字段、逐个同序相同。
     - 风险：Task B 的逐录制循环写在 main() 里，不是函数。甲等于把这段循环再实现一遍，枚举器 v1 已经实现过一遍 [C08]。
   - **乙：两段原程序各复制一份，只改硬写的部分。** 改的是 split 名、录制数 146、Task D 里那一行 2915，改成参数；差异逐行交审，复制件记摘要。
     - 正对照：用改后的复制件对 3 段开发录制出行，要与原开发产物里这 3 段的行逐字段相同。
     - 负对照：参数给错，必须被拒。
     - 好处：锚点规则仍走原代码。
2. **获批录制的数据库分片从哪里来。** Task B 吃的分配清单（`train_development_full_db_extraction_allowlist.csv`）是否含确认侧的行，我没有打开，不知道。不含的话，只能读 11 个压缩包的中央目录，在进程内按录制前缀选分片，只报个数。[N01]
   - 补充 04 第 7 轮读过同样的中央目录，那次在进程内碰到全部条目名，但不打印。
   - 演练时，这一步在内存里同样会碰到留出录制的条目名。[N01]
3. **确认侧清单的格式。** 我没有打开清单。要定的是：
   - 有没有表头。有表头的话，文件是 244 行，数据是 243 行；
   - 录制号在哪一列；
   - 有没有 Task B 需要的车日等列。
   
   这几点决定第一步怎么数行，也决定行清单的输入怎么接。能否由你按切分登记报告告诉我，我不去打开？[N01]

三件事有答复后，我一轮做完第 2 节第 3 至 5 项。[N01]

## 3 范围与写入

- 服务器上没有写任何文件，也没有删除任何文件。#6158 与 #6159 都只读：
  - 243 读的是 Task D 代码目录的文件名、各 .py 的摘要与几行代码；
  - 没有读数据文件，也没有打开任何清单。[N01]
- 两份输出各有 0 行被过滤器挡下，0 行出现录制号形状的名字 [C25][C26]。[N01]
- 想在本机读切分登记报告的摘录 `SPLIT_REPORT_LINES_EXCERPT.txt` 时，被本机权限分类器拒了。我没有绕开，没有读到它。[N01]
- 本机只写了 `exec_build\` 下的两份脚本、两份控制台记录、`sent_scripts_sha.txt` 与本报告，以及包装器自己的 `ssh_log\6158_10.4.42.243\`、`6159_10.4.42.241\`。[N01]
- 每份 `meta.json` 记的请求摘要等于所发脚本的摘要 [C27][C28][C29][C30]。[N01]

## 4 前提清单

| 文件 | 角色 | 支撑 |
|---|---|---|
| 派发与 CLAIMS 回执 | 前提 | 第 1 节 [N01] |
| `ssh_log\5953_10.4.42.243\stdout.txt`（CL965 读的 Task B v3 源） | 前提 | 停的原因 [N01] |
| `exec2\enumerate_recordings_v1.py`、`readers_done.py`、`coverage_v1.py`、`anchor_keys_v1.py`、`anchor_grid_v1.json`、`assemble_dev_recordings.py`、`run_a1_243.sh` 部分行、`INTERFACE_CL965_STAGE2.md`、`REPORT_CL965_STAGE2.md`、`SOURCE_BINDINGS_CL965_STAGE2.txt` | 前提 | 部件接口 [N01] |
| `exec_h5pre\scripts\s06_job.sh`、`s08_job.sh`、`s05_extract.py`、`s05_drive.py` 前 60 行、`s05_rows.json` 前 1500 字节（录制号已遮）、`select_s05.py` 前 12 行、`r7_243_zips.sh.in` 前 80 行 | 前提 | 已演练部件的输入 [N01] |
| `GATE_CL965_STAGE2_DELIVERY.md`、`GATE_CL968_SUPP08.md`、`APPROVAL_RECORD_7B_DRAFT_v3.md` | 前提 | 派发依据 [N01] |
| `ssh_log\6158_10.4.42.243\`、`6159_10.4.42.241\` | 前提 | 第 1 步读数 [N01] |

没读的：派发绑定的 C03、C05、C13、C14 四份原件；C14、C16 所在的冻结登记，按我的规矩不打开那个目录。[N01]

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999B_PROTECTED_BUILD_SCRIPTS.md | 84f4562aac84461fd35111b23e8024ab79de5c943edd962102ce4205838879e5
C02 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s06_job.sh | 99 | contains "$I5/s05_rows.json"
C03 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\select_s05.py | 7 | contains "usage: python -I -B select_s05.py <dev2915.cbound.json>"
C04 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\5953_10.4.42.243\stdout.txt | 244 | contains "development_v2_full"
C05 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\5953_10.4.42.243\stdout.txt | 253 | contains "if len(dev_ids) != 146:"
C06 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6158_10.4.42.243\stdout.txt | 70 | contains "--task-b-csv"
C07 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6158_10.4.42.243\stdout.txt | 62 | contains "with 2915: 1"
C08 | line | T5\cl965_heldout7b_apply_entry\exec2\enumerate_recordings_v1.py | 73 | contains "rows[actual] = {'key': key(recording, actual"
C09 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s05_rows.json | 8 | contains "expected_tokens_sha256"
C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6158_10.4.42.243\stdout.txt | 5 | contains "SELFTEST PASS"
C11 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6158_10.4.42.243\stdout.txt | 7 | contains "2026-12-06 23:30:32 +0800"
C12 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6158_10.4.42.243\stdout.txt | 24 | contains "3505627602944  78% /mnt/disk1"
C13 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6158_10.4.42.243\stdout.txt | 25 | contains "462012973056  89% /home"
C14 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6158_10.4.42.243\stdout.txt | 28 | contains "regular .zip files directly inside: 11, total bytes 1210154842352"
C15 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6158_10.4.42.243\stdout.txt | 29 | contains "cl999_build_rehearsal: exists no"
C16 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6159_10.4.42.241\stdout.txt | 5 | contains "SELFTEST PASS"
C17 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6159_10.4.42.241\stdout.txt | 7 | contains "2026-12-06 23:33:48 +0800"
C18 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6159_10.4.42.241\stdout.txt | 25 | contains "2430608654336  70% /home"
C19 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6159_10.4.42.241\stdout.txt | 26 | contains "54508478464  98% /mnt/evo"
C20 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6159_10.4.42.241\stdout.txt | 27 | contains "cl999_build_rehearsal: exists no"
C21 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6159_10.4.42.241\stdout.txt | 31 | contains "base_dataset_provenance_cl133.py: 651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7"
C22 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s08_job.sh | 29 | contains "WRITER_SHA=651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7"
C23 | output | T5\cl999_heldout_protected_build_prep\CLAIMS_DISPATCH_CL999B_PROTECTED_BUILD_SCRIPTS_4.txt | regex ^RESULT: PASS$ | exactly 1
C24 | line | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999B_PROTECTED_BUILD_SCRIPTS.md | 9 | contains "由你已经演练过的部件组成，部件本身不改"
C25 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6158_10.4.42.243\stdout.txt | regex dropped 0 protected-word lines; masked recording ids on 0 lines | exactly 1
C26 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6159_10.4.42.241\stdout.txt | regex dropped 0 protected-word lines; masked recording ids on 0 lines | exactly 1
C27 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6158_10.4.42.243\meta.json | 5 | contains "399d6ffe614b813845556b779489b42803bfc4ae89ce6f085b01212605641886"
C28 | sha | T5\cl999_heldout_protected_build_prep\exec_build\scripts\p1_243.sh | 399d6ffe614b813845556b779489b42803bfc4ae89ce6f085b01212605641886
C29 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6159_10.4.42.241\meta.json | 5 | contains "4a441b9abc1c73252561406961360d72e1fa60aaba16a485aedd258fae2b71a6"
C30 | sha | T5\cl999_heldout_protected_build_prep\exec_build\scripts\p1_241.sh | 4a441b9abc1c73252561406961360d72e1fa60aaba16a485aedd258fae2b71a6
N01 | nocode | executor stop report: step 0 and step 1 readings, the reason for stopping, and the three questions for the reviewer
```
