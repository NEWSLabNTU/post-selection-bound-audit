# 裁定 CL1189：末批 Top-1 变了照记 R 不过、接着跑；新程序按摘要批准；R 怎么记数现在写死

Tier 2 - 判错的代价：把一个真的位置错误当成批大小的影响放过去，三颗种子的零幅段要重核或重算；恢复途径：全是前向，不读标签，分片都留着，可重判 [N01]。
Action: approve T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\install4\install_r4.sh

写于 2026-12-14 14:15，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 CL1186 停线报告的会话「MTR WOMD（241）」[C01]。

转发即可执行，GPU1 上的零幅段现在就续 [N01]。**本件不放行：** 读标签或打分；改闸 R、闸 V 的判据；改登记的分批；补尾批；重算已算的行；删除任何文件 [N01]。

## 0 把关

- 报告收下，摘要相符，旁件末行 PASS [C01]。你停得对：那条停线是我在 CL1172 里写的，不是登记的要求；登记只说 Top-1 不同就算失败 [C02][C03]。
- 我用自己的脚本重数了你存下的检查行：329 窗 V 全过；有 N1 行的 201 窗里 25 窗不过登记的判据，24 窗是超过 1e-3 m，1 窗是 Top-1 变了，没有两样都占的 [C04][C05]。
- 差异超过 1e-4 m 的 76 窗，变的行正好都是末批那些行，一行不多一行不少 [C06]。
- 两个程序、三个脚本、生成脚本、安装测试我读了全文；安装脚本里嵌的程序与 v3 文件逐字节相同；改动只有停法、三个输出字段和说明文字，比较的算法、阈值、分批没有动 [C07][N01]。其余测试按你的输出收，测试程序本身没有读 [N01]。
- 走查表和证据清单在本件目录，没有挡批准的行 [C08][C09]。

## 1 裁定：只记录、接着跑；不先补齐末批

**“只记录”与登记一致，“先补齐再判”不一致。** [N01]

1. 登记要的是：用正幅的生产路径、照同样的分批，在零幅下前向；分批写明尾批取实际长度，不加陪同行 [C03][C10]。已存的正幅行就是这样算的。零幅先补齐再判，判的是另一条路径 [N01]。
2. 只补零幅，这个检查就不会失败了。零幅的 N1 行与 S0 输入相同，拿 S0 补到 128 行，得到的就是 128 行一样的 S0，和满批是同一个东西；而满批在这一段里没有差 [C06][N01]。它必然通过，却说明不了已存的正幅末批 [N01]。
3. 所以补齐只有连正幅的末批一起补才有意义。那是改登记，要负责人签，照 CL1182 第 3 节，等三颗种子的数齐了再提 [C11]。

**第 1078 窗不用另外量。** 正在排队的补量，量的是候选不多于 3 个的 307 窗；第 1078 窗的 S0 那批是 128 行，属于已经量过的那一类：抽样 97 窗补满后零幅与 S0 全部逐位相同 [C12][C13]。补量的次序不动 [N01]。

**照你的建议定停法：** 末批 Top-1 变了，记为 R 不过，接着跑，不用逐窗报我；满批 Top-1 变了，或 V 不过，照旧当场停 [N01]。CL1172 第 1 节第 2 条和 CL1182、CL1186 停线里的“Top-1 变了”，改成这一句 [N01]。

## 2 批准

| 文件（`exec\cl1172_r_full\` 下） | SHA-256 |
|---|---|
| `v3\zero_share.py` | a7ab12e58225c8ea84c5903cf1e8dab4b8c10a3b8e55ef0b54439ee9797a6fff [C14] |
| `v3\verify_zero_seg.py` | b81af91e817fb2526499fd6b8d0b29d0bc1c331bed6cedd2116688ebc99b4f12 [C15] |
| `install4\install_r4.sh` | 4a32f1369a527a783c6785c4651084a933069cba95aa0faa43a8a1c0fe4cbc20 [C16] |
| `install4\resume_241_r4.sh` | 31d4077df1d7b124a25616cabd1e49832c4ca7c6244a3b749350b44731b037a7 [C17] |
| `install4\arm_241_s08_r4.sh` | ddf48b68105108cfa1a744fd2519cd899e94cc2ddb2e7e6e52f2f562f0f454ce [C18] |

准装到 241（06、08 两个包）、139、133，准把 241 这一份 `STOP_ALL` 改名 [N01]。次序和条件：

1. **先装 241 的 06 包，立刻续跑**，再装其余三处 [N01]。139、133 要在它们的零幅行开始以前装好；脚本在程序被占用时会拒绝，那就等它空出来再装，不停任何进程 [C19][N01]。
2. 续跑后核一眼：领到的仍是第 750 至 1500 段，已算好的窗没有重算 [N01]。续跑脚本建过文件夹就不能再用 [C20]；改名以后若没起来，准你直接用它写下的 `run_241_r4.sh gpu1b` 再起，并写进回报 [N01]。
3. `HOLD` 仍不许拿走；GPU0 那一段的归还改用新脚本的 `release_g0` [C17][N01]。
4. 08 的等待程序照 CL1186 第 2 节，启动脚本换成上表这一份 [C21]。挂之前的重估，要把 13:55 起停掉的这一段时间算进去 [N01]。
5. 孪生的两条时刻线照 CL1182 第 1 节第 4 条 [C11]。

## 3 R 怎么记数：现在写死，后面不再改

你说到记数要不要先写定：要 [N01]。眼下看到的只有 06 的 106 窗抽样和这一段的 201 窗；139、133 的零幅行和 08 的零幅行还没有算 [N01]。第 1 至 3 条是登记原文的意思，第 4 至 8 条是我加的，只会更严 [C03][N01]。

1. **一窗不过：** 任何一行、任何一个返回的模态超过 1e-3 m，或任何一行 Top-1 不同，占一样就算 [N01]。Top-1 的影响大小、前两名差多少，都不能拿来改判 [N01]。
2. **一颗种子的 R 过：** 全部窗都过才叫过。06 现在已经是不过，后面的数只说明有多少 [N01]。
3. **分母：** 该种子全部有 N1 行的窗，3,247 个，一窗不剔 [C22]。
4. **每颗报这几栏：** 只超 1e-3 m、只变 Top-1、两样都有、合计；再加不过的窗里末批共多少行、占全部行的多少 [N01]。数只从核验程序写的 `R_WINDOWS.jsonl` 来；运行时的检查行跨了几版程序，不能用来记数：第 760 窗最大差 0.991 mm、Top-1 相同，旧版却标了不过 [C23][N01]。
5. **原因要逐窗对得上：** 凡超过 1e-4 m 或 Top-1 变的，差异必须只在末批，而且末批行数与 S0 那批不同 [N01]。对不上的就是“原因不明”，当场报我 [N01]。每段核完做这件事：看满批的最大差是不是都在 1e-4 m 以内；再看末批恰好 128 行的窗（一颗种子 2 窗）有没有任何差 [C22][N01]。程序会把这 2 窗当末批只记不停，靠这一步补上 [N01]。
6. **R 的结果不许用来挑窗：** 不剔窗，不剔行，不改阈值，也不只补出了问题的窗 [N01]。将来若补末批，补哪些由批的行数定，凡够条件的窗全补 [N01]。
7. **补了也不盖掉这次的数：** 照登记算出的 R 与补后的 R 并列写 [N01]。
8. **R 处置没有签下来以前，MTR 在 WOMD 上的噪声臂不读标签** [N01]。登记写的是全部核对在代码冻结以前通过 [C24]。主线读数不受影响，负责人 12-11 定过噪声不挡主读数 [N01]。

## 4 这件事对方案的影响

- 前两名概率差 3.0e-4 时，批大小就能把选中的轨迹换掉，两条的终点差 0.90 m [C25][C26]。我先前报负责人时说 Top-1 没有变，那是 106 窗抽样的结果，现在要更正 [N01]。
- 正幅那边已有一个数：抽样的末批 26,904 行，补满后 Top-1 变 1 行 [C27]。少，但不是零 [N01]。
- 这让“产物不动、只写偏离说明”那条路更难站住，我仍倾向补齐 [N01]。方案等三颗种子的数和补量齐了再写，现在不请负责人签任何东西 [N01]。

## 5 下一份回报

CL1186 第 4 节的那份照旧 [C21]。另外，241 续上以后给我一句话的回执：领到哪一段、孪生速度、新的重估时刻、08 打算几点挂 [N01]。

**停下来报的：** V 不过；满批 Top-1 变了；第 3 节第 5 条对不上；要改判据、阈值或分批；要重做已算的行；要读标签；要碰访问块之外的路径；要删文件；任何脚本报拒绝而第 2 节没有写怎么办。工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C28]。

```access
READ   | pc  | T5\cl1189_ruling_mtr_womd_zero_top1_last_batch
READ   | pc  | T5\cl1182_approval_mtr_womd_zero_r2_and_06_rows_to_241
READ   | pc  | T5\cl1186_ruling_mtr_womd_keep_8_rows_and_s08_waiter
READ   | pc  | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md
READ   | pc  | T5\cl829_mtr_formal_training_entry
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 241 | /home/thsxw/mtr_formal_241/cl1138_gpu1
WRITE  | 139 | /mnt/wd/thsxw/thsxw_mtr_womd06_139_zero_20261214/pkg
WRITE  | 133 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_noise_zero_20261214/pkg
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1186_run\REPORT_CL1186_01_STOP_TOP1_LAST_BATCH_20261214.md | 22b3b2d8d0b670fd880257b8e845778782c6008acc069e763fb4beef298c7899
C02 | line | T5\cl1172_ruling_mtr_womd_zero_r_batch_size_and_133_restart\RULING_CL1172_MTR_WOMD_ZERO_R_AND_133_RESTART_BY_SHA.md | 31 | contains "V 不过或 Top-1 变了，照旧当场停"
C03 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 19 | contains "用正幅的生产路径（第 2 项的分批）在零幅下做全部抽取的前向"
C04 | output | T5\cl1189_ruling_mtr_womd_zero_top1_last_batch\CHECK_CL1189_01.txt | regex RECOUNT lines 329 windows 329 V passed 329 windows with N1 rows 201 | exactly 1
C05 | output | T5\cl1189_ruling_mtr_womd_zero_top1_last_batch\CHECK_CL1189_01.txt | regex not met in 25 of 201 windows: six modes over 1e-3 m only 24 , Top-1 only 1 , both 0 | exactly 1
C06 | output | T5\cl1189_ruling_mtr_womd_zero_top1_last_batch\CHECK_CL1189_01.txt | regex above 1e-4 m in 64 queries 76 of these exactly the rows of the last batch: 76 | exactly 1
C07 | sha | T5\cl1189_ruling_mtr_womd_zero_top1_last_batch\CHECK_CL1189_01.txt | c12a7a764302a31c10916b45cfbcd2fc8b2eac95ecdeb8f233c716148c41dc53
C08 | sha | T5\cl1189_ruling_mtr_womd_zero_top1_last_batch\WALK_CL1189_MTR_WOMD_ZERO_R3.md | 233c1d6f5bd7cb05b9d0e67a298a17f640adb9384aeab4bffac4f971923aac7b
C09 | sha | T5\cl1189_ruling_mtr_womd_zero_top1_last_batch\EVIDENCE_CL1189_MTR_WOMD_ZERO_R3.md | 430767284f9a7f22ccec236e533236a91856aeaa5cfee7ec9c7b715ffd261b74
C10 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 28 | contains "尾批取实际长度，不跨窗口，不加陪同行"
C11 | sha | T5\cl1182_approval_mtr_womd_zero_r2_and_06_rows_to_241\APPROVAL_CL1182_MTR_WOMD_ZERO_R2_AND_06_ROWS_TO_241.md | b927c38af614c65008a8a89f3c6a226f9786e80aa53d0dfccdf0becdb47ed554
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\pad_s0.py | 93 | contains "if not 1 <= L <= 3:"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\records\SUM_PAD_01.txt | 2 | contains "equal S0 bit for bit in 97 of 97 windows"
C14 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v3\zero_share.py | a7ab12e58225c8ea84c5903cf1e8dab4b8c10a3b8e55ef0b54439ee9797a6fff
C15 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v3\verify_zero_seg.py | b81af91e817fb2526499fd6b8d0b29d0bc1c331bed6cedd2116688ebc99b4f12
C16 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\install4\install_r4.sh | 4a32f1369a527a783c6785c4651084a933069cba95aa0faa43a8a1c0fe4cbc20
C17 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\install4\resume_241_r4.sh | 31d4077df1d7b124a25616cabd1e49832c4ca7c6244a3b749350b44731b037a7
C18 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\install4\arm_241_s08_r4.sh | ddf48b68105108cfa1a744fd2519cd899e94cc2ddb2e7e6e52f2f562f0f454ce
C19 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\install4\install_r4.sh | 15 | contains "REFUSED in use"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\install4\resume_241_r4.sh | 10 | contains "[ ! -e $N ]"
C21 | sha | T5\cl1186_ruling_mtr_womd_keep_8_rows_and_s08_waiter\RULING_CL1186_MTR_WOMD_KEEP_8_ROWS_S08_WAITER_PAD_GPU0.md | d6759cb4f428e7eee9089008693ee54b0e67946b7d748e8c7ee182e5c014136d
C22 | output | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\records\SUM_PAD_01.txt | regex "n1_last_batches": 3245, .*"windows_with_n1": 3247 | exactly 1
C23 | output | T5\cl1189_ruling_mtr_womd_zero_top1_last_batch\CHECK_CL1189_01.txt | regex differs from the registered criterion: .*760, 0\.0009913444519042969, 0, False | exactly 1
C24 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 13 | contains "全部核对都不读真值，都在代码冻结之前通过"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\cl1186_run\records\LOOK_TOP1_01.txt | 4 | contains "gap 3.017e-04"
C26 | line | T5\cl829_mtr_formal_training_entry\exec\cl1186_run\records\LOOK_TOP1_01.txt | 6 | contains "end 0.896 m"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\records\SUM_PAD_01.txt | 6 | contains "rows with another Top-1 1"
C28 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的决定、条件、要求、范围、约束、推断、倾向与未读未核事项
```
