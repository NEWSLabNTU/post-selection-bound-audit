# 裁定 CL1192：正幅改用入口 r7，全窗核对用 r7 从头重跑，现在就起；存放方案同意；六张 C-train 表收下，搬到 241

Tier 1 - 判错的代价：约 117 核时的处理器核对要再跑一遍，或 241 上的表与 118 上的不同而没被发现；恢复途径：都不读评估标签，原件都在，可以重做 [N01]。
Action: run T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_landed_f4\scripts\start118_03.sh

写于 2026-12-14 15:14，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：「NDPNet和DenseTNT训练准备（2）」，交付停报 CL1187 的会话 [C01]。

转发即可执行 [N01]。**先做第 1 节，别的可以排后。**

## 1 你问的两件事：都同意

1. **DenseTNT 的正幅臂改用入口 r7** [C04]。派发 CL1187 第 42 行里“入口 r4 的字节不变”这一句，从本件起只对零幅有效 [C05][N01]。
2. **全窗核对用 r7 从头跑，144 片全做。现在就起 `start118_03.sh`** [C06]，8 个进程 [C07]。

我自己核过的 [N01]：

- r7 和 r4 的执行代码只差两处：存位移时不再转 float32，也就不再要那条 float32 断言；存表说明里的类型跟着改。float64 相减必须精确的那一条还在 [C08][C09]。
- 我另写了一段小试：坐标离轴 0.2 m 以内、位移标准差 0.1 m，两百万个差里有 609,109 个 float32 存不准 [C10]；float64 一个都没错 [C11]。和你说的原因一致。
- 部署脚本里嵌的包我解开求了摘要，7 个程序和配置都与计划摘要相同 [C12]。
- 登记补充说明 01 第 32 行说平移用 float64 算，再转回源类型写入。它管的是喂给模型的坐标，没有规定位移记录用几位 [C13][N01]。所以这一处是记录格式，不动科学内容，不用再问负责人 [N01]。

**重跑时注意 [N01]：**

- 主账本变慢 15% 以上、连续两次，你的程序会自己减到 4 个进程 [C14][C15]。这条线不许放高。减了以后会拖到 12-15 白天，没关系：照 CL1187，正幅不用等它做完 [C16]。
- 主账本三颗做完以后，这个监看就读不到数了 [C17]。那时可以把进程数写回 8；零幅 N2 每片明显变慢，就再减到 4。
- P、T、U、K、D 任一处真的比出不符，照旧停正幅，报我。

## 2 r7 用在哪里，不用在哪里

| 东西 | 用哪个入口 | 理由 |
|---|---|---|
| 已跑的零幅 N1、主账本重写、刚交的零幅 N2 | 不变，不重跑 [N01] | 零幅没有位移；r4、r7 在真模型两窗上 234 行逐位相同 [C18] |
| DenseTNT 所有带位移的臂，曲线那几档以后补时也算 | r7 | r4 在 63 窗上会停 [C19] |
| NDPNet 所有带位移的臂 | r5 照同一处改，出新文件 | 它有同一条断言 [C20] |

- NDPNet 那份改动，我现在就同意做法：只改这一处，附差别全文和两窗逐位对比。**要在 NDPNet 自己的全窗核对起跑之前改好**，不要等到交整包才改 [N01]。
- 位移记录从 4 字节变成 8 字节。以后凡是读 `landed` 表的程序，类型从库里的说明读，不许写死。旧的核对程序 r3 写死了 4 字节，只能配 r4 的库 [C21][N01]。
- 12-15 07:00 的包里放一张小表：每条臂用的哪个入口、摘要、为什么不同。论文披露要用 [N01]。
- r7 开头说明的第 32、36 行还写着 float32，是旧话 [C22]。**不要为这个改 r7 的字节**，在交付里提一句就行 [N01]。

## 3 存放方案：同意，装进 07:00 的包

- 整片放内存，直接写网盘，回读逐行相同才给正式名字 [C23]。不占本机盘，也不用删文件，所以**不再去问负责人要删除许可** [N01]。
- 每颗改切 96 片、约 79.8 GB，同意 [C24][N01]。内存库的 1 GiB 上限是硬的，包里请报出 96 片时最大的单个库有多大 [N01]。
- 我读了存放程序全文 [C25]。**请补一处：** 网盘 12 小时不回来时，程序会报超时退出，那一片还只在内存里 [C26]。退出以前要先把它落到本机盘，和“回读不一致”那种情形一样处理；本机盘低于 30 GB 那条线就不落，留着进程报我 [N01]。
- 网盘一次等了 1 小时以上就告诉我，卡会空着 [N01]。
- 两窗整套试跑可以写网盘新目录 `cl1187_dense_subset118/trial_*`；正式的片等我按摘要批包以后才写 [N01]。

## 4 六张 C-train 表：收下

我对过原始记录 [N01]：

- 六张表另写程序重算都过，格式都过 [C30][C31]；没有漏出误差或表值 [C32]。
- 最后一片的第二项核对，三颗都过 [C33]；换种子、换片都判没过 [C34]。CL1179 要的条件满足，**三张 NDPNet 表可以绑定** [N01]。
- 那 10 条只有训练包看得出无效的记录，列出来了，收下 [C35]。
- 你写的四条披露照留，论文里要用 [N01]。

**请搬到 241**，读取线的收件清单还空着它的位置 [C36]。做法照 CL1156 那次 [C37]，只有这几处不同 [N01]：

| 段 | 路径 |
|---|---|
| 118 源 | `/mnt/renegade/thsxw/cl1148_ctrain/full_v1/tables` |
| 网盘中转 | `/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1192_ctrain_relay/`，新目录 |
| 241 落点 | `/home/thsxw/womd_recv_v1/ctrain/`，新目录 |

- 搬 18 个文件：六张表、六份描述、六份逐记录数组。总共约 232 MB [C38]，所以写 241 之前读一次余量报出来就行，不套 460 GB 那条门 [N01]。
- 到站后在 241 上对落点文件算摘要，逐个等于 `TABLE_DIGESTS_01.txt` [C39]。全对上才写 `LANDED_CL1192.json`，文件设成只读 [N01]。
- 已有同名文件就停。**不打开、不打印表的数值** [N01]。
- 不急，今天之内。别挤正幅的包 [N01]。

## 5 接下来的次序

| 时间 | 事 |
|---|---|
| 现在 | 起第 1 节的核对 |
| 06 那颗做完后两小时内 | 06 的 118 对 133 对比表。**这件最要紧**，我拿它当晚请负责人定基准 |
| 已交 | 零幅 N2 的起跑包。我收到了，接着看，另发批件 |
| 今天之内 | C-train 落到 241 |
| 12-15 07:00 | 正幅子集的起跑包：r7、存放程序补好、两窗整套试跑、入口对照表、核对做到哪里 |

其余照 CL1187 不变 [C05]。你 15:12 的短报告也收到了：36 个零幅库已删完，那条许可到此用完，不能再用在别的文件上 [N01]。

**停下来报的：** 核对有一处不符；落点摘要对不上；要碰访问块以外的路径；要停别人或别的会话的进程；要删任何别的文件；交包赶不上时间（提前说）。工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C40]。

## 6 我读了什么

- 全文：停报；r7 的差别；核对程序换入口的差别；作业、汇总、内存核对三个程序；放置与测试的原始输出；存放方案和存放程序；C-train 总交付 [N01]。
- 只看了要点行：C-train 的原始记录 [N01]。
- 没读：两份全窗扫描的原始输出（只用了你汇总出的数）；存放程序的测试脚本；正幅核对程序全文，等 07:00 的包一起读 [N01]。
- 服务器现场是你的读数，我没有连接 [N01]。

```access
READ   | pc  | T5\cl1192_ruling_dense118_entry_r7_storage_and_ctrain_accept
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 118 | /home/thsxw/dense_checks118_20261214
WRITE  | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1187_dense_subset118
WRITE  | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1192_ctrain_relay
READ   | 118 | /home/thsxw/dense_n1zero118_20261213
READ   | 118 | /home/thsxw/dense_main118_20261214
READ   | 118 | /home/thsxw/cl820
READ   | 118 | /mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1
READ   | 118 | /mnt/renegade/thsxw/cl1148_ctrain/full_v1/tables
READ   | 241 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1192_ctrain_relay
WRITE  | 241 | /home/thsxw/womd_recv_v1/ctrain
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_landed_f4\STOP_CL1187_PTUK_LANDED_F4_20261214.md | cef697cbdea59cd96d8581b19b8ba5ae3d7cbc2dd5ccd1b90205b5f4dd6f6b0c
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\DELIVERY_CL1148_CTRAIN_FINAL_20261214.md | aa03e25d9a3b8f090ea8ad05862e4cac6bf74053d33194aa7abdabc561f379cf
C03 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_landed_f4\scripts\start118_03.sh | 0c785082833dca2fc57dc35cb2bb8bb8f3b811900f0f79c1eabb643e6356bde9
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_landed_f4\code\n0_ledger_r7.py | d5cd644b1dd6e7991a25e1657ef054cb2ca824350f4c516637a905c665335420
C05 | line | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\DISPATCH_CL1187_118_SCHEDULE_DENSETNT_THEN_NDPNET.md | 42 | contains "核对内容、反例和入口 r4 的字节不变"
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_landed_f4\scripts\start118_03.sh | 0c785082833dca2fc57dc35cb2bb8bb8f3b811900f0f79c1eabb643e6356bde9
C07 | output | T5\cl1192_ruling_dense118_entry_r7_storage_and_ctrain_accept\CHECK_CL1192.txt | regex ^BUNDLE WORKERS aa67a169b0bba217 | exactly 1
C08 | output | T5\cl1192_ruling_dense118_entry_r7_storage_and_ctrain_accept\CHECK_CL1192.txt | regex ^DIFF lines 16$ | exactly 1
C09 | output | T5\cl1192_ruling_dense118_entry_r7_storage_and_ctrain_accept\CHECK_CL1192.txt | regex ^   [+]    return objects, dxy$ | exactly 1
C10 | output | T5\cl1192_ruling_dense118_entry_r7_storage_and_ctrain_accept\CHECK_CL1192.txt | regex ^TRIAL within 0\.2 m of an axis not exact in float32 609109 of 2000000 | exactly 1
C11 | output | T5\cl1192_ruling_dense118_entry_r7_storage_and_ctrain_accept\CHECK_CL1192.txt | regex ^TRIAL .* in float64 fails 0$ | exactly 2
C12 | output | T5\cl1192_ruling_dense118_entry_r7_storage_and_ctrain_accept\CHECK_CL1192.txt | regex ^BUNDLE (code/\w+\.py)?(config\.json)? [0-9a-f]{16} planned$ | exactly 8
C13 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 32 | contains "再转回源数组的 dtype 写入"
C14 | output | T5\cl1192_ruling_dense118_entry_r7_storage_and_ctrain_accept\CHECK_CL1192.txt | regex ^CONFIG .*"slow": 1\.15 | exactly 1
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_landed_f4\code\run_checks_02.py | 66 | contains "if slow >= 2 and want() > 4"
C16 | line | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\DISPATCH_CL1187_118_SCHEDULE_DENSETNT_THEN_NDPNET.md | 45 | contains "正幅获批起跑时它若还没做完，就边跑边补"
C17 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_landed_f4\code\run_checks_02.py | 52 | contains "if n > 2000 else None"
C18 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_deploy_03 | regex ^SAME_R4_R7 PASS rows 234 landed rows 66 values 41052 | exactly 1
C19 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_landed_f4\outputs\NUMBERS_STOP_01.txt | regex ^ALL_ARMS 10 values 15137987744 not_exact_f4 2661386 not_exact_f8 0 windows 63 | exactly 1
C20 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\n0_ledger_r5.py | 113 | contains "landed displacement not exact in float32"
C21 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_dense_checks\code\n0_landed_check_r3.py | 143 | contains "np.frombuffer(d, '<f4').reshape(-1, H, 2)"
C22 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_landed_f4\code\n0_ledger_r7.py | 36 | contains "Each value is asserted exact in float32"
C23 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\PLAN_CL1187_SUBSET_STORAGE_20261214.md | c81dc75aea12990ee92c9316f2b9030e3bb771d346c663ee427d60ca1ff7e86b
C24 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_landed_f4\outputs\NUMBERS_STOP_01.txt | regex ^STORE .* seed_f8 79\.8 GB .* three_seeds 239 GB largest_single_file 0\.96 GiB of the 1 GiB limit$ | exactly 1
C25 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\nas_store.py | b1d7fa84779e592b2769b90fa5ac4cef616569f389ed7603b6977a849c7dbab5
C26 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\nas_store.py | 57 | contains "raise TimeoutError"
C30 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^RECOMPUTE \w+ 2026100[678] cuts PASS values PASS records 31736$ | exactly 6
C31 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^FORMAT PASS$ | exactly 6
C32 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^SILENCE PASS files 70 lines 1920$ | exactly 1
C33 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^LAST_ROOT training-00994 2026100[678] PASS records 66 same_choice 66 within_1cm 66 | exactly 3
C34 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex CHECK2 \[--other-.*\] rc=1$ | exactly 2
C35 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^PACK_ONLY training-\d+ scene | exactly 10
C36 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\INPUTS_H6_NDPNET.md | 21 | contains "有效位置待给"
C37 | sha | T5\cl1156_release_densetnt_derived_transfer_133_nas_241\RELEASE_CL1156_DENSETNT_DERIVED_TRANSFER_133_NAS_241.md | da5a176dc06036217fe75e64bb96f30f1d7913e4f5726414eb0fd80874e267e6
C38 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^RECORDS_\w+\.npz 38698652 -r--------$ | exactly 6
C39 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\final\TABLE_DIGESTS_01.txt | 674fc0c1ee5e0ebdfd77f055a8e56f04be7253f8a651421fa979a7829e08cbe7
C40 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 我的裁定、安排、阅读记录和推断；如实列出
```
