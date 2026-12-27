# 裁定 CL1191 第 2 版：补量不用结束旧程序就能接上；08 的挂起和搬段改到服务器上自动做；08 等待程序有一处会一挂就拒绝，先修

Tier 1 - 判错的代价：241 两张卡在夜里空几小时；恢复途径：全是前向，不读标签，按行认领，可重做 [N01]。
Action: run T5\cl829_mtr_formal_training_entry\exec\cl1190_run\waiters_241.py

写于 2026-12-14 15:08，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：执行 CL1190 的会话「MTR WOMD（241）」[C01]。

本件代替同一文件夹里没有交出过的第 1 版 [C24]；多出来的只有第 2 节第 2 条，其后各条顺延 [N01]。
转发即可执行 [N01]。CL1190 其余部分不变，本件只改它的补量启动方式和第 3 节的挂起办法 [C01]。

## 0 审查方的错误

CL1190 第 3 节让你 23:00 挂 08 的等待程序，这一条作废 [C01]。**那个程序现在一挂上就会拒绝，什么时候挂都一样** [C02][N01]：

- 06 主队列的日志里，留着 07:21 那次失败写下的 `RUN_241_END rc 4`；11:23 续跑用的是同一个日志 [C03][C04]。
- 等待程序取日志里最后一条结束行；不是 0 就拒绝并退出 [C05][C06]。06 没写出新的结束行以前，它看到的一直是旧的那条 [N01]。
- 我用包里那一份程序和你 15:01 读回的真实日志行试过，它答的就是“refused: seed 06 ended with rc 4” [C02][C07]。

这个程序我在 CL1163 批过，又在 CL1190 里读过，两次都没有看出来 [N01]。

## 1 补量：新程序自己起，不碰旧的

你的 `waiters_241.py` 里已有 `pad` 这一支，它等 8 行和 GPU0 零幅做完就起，不等孪生 [C08]。**只改一处就用：输出文件夹由 `pad4` 改成 `pad3`** [C09][N01]。

- 旧程序起的时候，第一步就是新建 `pad3`，已经存在就报错退出，那时它还没有碰卡 [C10]。所以谁先建成谁算，另一个自己结束，补量只会算一次 [N01]。
- 新程序建文件夹时若发现 `pad3` 已在，就写一行说明，正常退出：那是旧程序先起了 [N01]。
- 不结束旧程序，不提前放空文件夹，不改它的文件 [N01]。它以后因为文件夹已在而报错退出，这件事不用报我 [C10][N01]。
- 你被拦下的那一步，拦截原文我没有看到 [N01]。**若这次又被拦，不要换花样绕过**：照 `pad4` 原样起新程序，并告诉我 [N01]。代价只是旧程序在孪生之后再算一遍同样的东西；那时准它与 GPU0 上别的 MTR 进程同时在卡上，两个都还要过原来的显存门 [N01]。

不需要 Leo 动手结束任何进程 [N01]。

## 2 08 的挂起：现在就挂，不估时，不靠电脑

1. 写一个新的等待程序放在 08 的包外面，包里的文件一个不改 [N01]。它只有一处与原来不同：**结束行只认最后一次 `ZQ_START` 之后的** [C11][N01]。其余条件、显存门、磁盘门、起跑命令照旧 [N01]。
2. 挂起脚本从 `arm_241_s08_r4.sh` 改：只换掉起等待程序的那一行，其余照旧 [C22][N01]。**换包清单那一步要保留**，它把包清单换成装了新程序之后的那一份；少了它，起跑时核对包清单会不符而拒绝 [C23][N01]。这一步不算“改包里的文件” [N01]。
3. 时限到了、什么都没起，它就以 5 退出 [C12]。在服务器的 tmux 里套一层：退出码是 5 就再来一轮，**最多三轮，共 24 小时** [N01]。别的退出码一律不重来，照报 [N01]。
4. 测过就挂，今天下午就挂，不等 23:00 [N01]。有了三轮，就不再需要先估 06 何时结束；CL1163 第 1 节第 1 条原是防它提前到时限，由此代替 [C13][N01]。
5. 测试至少有四例：旧结束行还在、续跑未完，答“没完”；续跑以 0 结束，起跑；续跑以非 0 结束，拒绝；第一轮到时限，第二轮起跑 [N01]。再在 241 上对着真实日志只读地看一眼，答的是“没完”才挂 [N01]。

## 3 搬段也依赖电脑，一起改到服务器

你只提了重估和挂起。**还有一步也在电脑上** [N01]：241 核对通过以后，只等段表 3 小时，段表由电脑上的 `move_s08.py` 送来 [C14][C15]。这一步大约在凌晨 1 点到 5 点，那时断线，GPU1 照样空 [N01]。

**改由 133 来做** [N01]。133 已经能连 139 认领段；133 和 241 都能写 NAS 上同一个目录 [C16][C17]：

- 241 上一个小程序，按时把 `read_move_241.sh` 的读数写到 NAS 的新文件夹，并把送来的段表取回、核摘要、放到原定位置 [N01]。
- 133 上一个程序，照 `move_s08.py` 的次序做：读 241 的读数、本机日志和 139 的表，算段数，在 139 占段，把段表写到 NAS，等 241 回执 [C15][N01]。
- 你改的段速算法，差异全文我读了，测试 5 例全过，收下 [C18][C21]。算式和占段程序就按现在这两份的摘要用，一个字不改 [C18][C19]。名牌照旧用 `241-s08-1` [N01]。

**必须成立的：**

| 性质 | 防的是什么 | 放进测试的反例 |
|---|---|---|
| 08 核对通过、06 的 8 段都有做完记录、3 小时里至少还剩 30 分钟，三条齐了才占段 [N01] | 占了段却没人算 | 缺任何一条，一段不占 |
| 241 的读数超过 5 分钟没更新，就当没有读数 [N01] | 照旧状态占段 | 停更的读数 |
| 半写的文件不会被读到：先写临时名再改名，内容带摘要 [N01] | 段表读错 | 截断的段表 |
| 中断后再起，仍是同样的段，不会多占 [N01] | 一段两处算，或占着没人算 | 占段之后、送达之前中断 |
| 段表送不到、241 已到时限而且一段没领，才把段退回 [N01] | 段没人算 | 241 已领过一段时退段，要拒绝 |

测过、在真实的三台机器上空走一遍（只读，加上 NAS 新文件夹里一份假文件的来回），就挂上 [N01]。133 或 NAS 走不通，就照旧用电脑上的程序，并立刻报我 [N01]。**两套不同时开** [N01]。

## 4 先后与回报

- 先做第 2 节，再做第 1 节，两件都不难，请在 17:00 以前挂好 [N01]。第 3 节请在 21:00 以前挂好 [N01]。
- 21:00 以前交一份回报文件，过闸：三个程序的摘要、与原程序的差异全文、测试和空走的原始输出、241 上各等待程序的现状，连同 CL1190 第 5 节要的几样 [C01][N01]。我会在凌晨它们起作用以前读完 [N01]。
- 同一份里请给一个方案，**先不起**：补量做完以后，GPU0 作为第二条道也算 08 的零幅段 [N01]。写明要多改哪几处、能早完多少；不然 GPU0 大约从 22:00 到 01:30 之间的某个时刻起又没有接着的活 [N01]。

**停下来报的：** CL1190 列的那些；要改包里的文件、算式或占段程序；要碰访问块之外的路径；权限检查再次拦下 [C01][N01]。工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C20]。

```access
READ   | pc  | T5\cl1191_ruling_mtr_womd_241_server_side_pad_and_s08_arming
READ   | pc  | T5\cl1190_ruling_mtr_womd_241_gpu0_zero_rows_and_s08_count
READ   | pc  | T5\cl1163_approval_mtr_womd_s08_move_241_and_nas_copy
READ   | pc  | T5\cl829_mtr_formal_training_entry
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 241 | /home/thsxw/mtr_formal_241/cl1138_gpu1
WRITE  | 241 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205
WRITE  | 133 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205
WRITE  | 133 | /var/tmp/thsxw_mtr08_move_133_20261214
READ   | 133 | /var/tmp/thsxw_mtr_womd_share_pkg_20261212
READ   | 139 | /mnt/wd/thsxw/thsxw_mtr_womd_share_pkg_20261212
READ   | 139 | /mnt/wd/thsxw/thsxw_mtr_womd06_139_zero_20261214/pkg
WRITE  | 139 | /mnt/wd/thsxw/thsxw_mtr_womd06_139_zero_20261214/pkg/claims
WRITE  | 139 | /mnt/wd/thsxw/thsxw_mtr_womd06_139_zero_20261214/pkg/claims_given_back
```

```claims
C01 | sha | T5\cl1190_ruling_mtr_womd_241_gpu0_zero_rows_and_s08_count\RULING_CL1190_MTR_WOMD_241_GPU0_ZERO_ROWS_AND_S08_COUNT.md | 40ad7216c291314edb7ece73cf579d584beb853dce6d1e32cd1ec9340de6a228
C02 | output | T5\cl1191_ruling_mtr_womd_241_server_side_pad_and_s08_arming\CHECK_WAIT08.txt | regex CASE NOW . refused: seed 06 ended with rc 4 | exactly 1
C03 | line | T5\cl829_mtr_formal_training_entry\exec\cl1190_run\records\READ_MOVE_R3_01.txt | 3 | contains "ZQ RUN_241_END rc 4 2026-12-14T07:21:30+08:00"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1190_run\records\READ_MOVE_R3_01.txt | 4 | contains "ZQ 2026-12-14T11:23:01+0800 ZQ_CLAIMED 1 order 06"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\wait_241_s08.py | 57 | contains "x.startswith("RUN_241_END rc ")"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\wait_241_s08.py | 84 | contains "refused: seed 06 ended with"
C07 | output | T5\cl1191_ruling_mtr_womd_241_server_side_pad_and_s08_arming\CHECK_WAIT08.txt | regex PACKED wait_241_s08.py f60f26efacdd95e86d5fa2f057164942801d3116cd97620517fb9b9391adb384 in the package list True | exactly 1
C08 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1190_run\waiters_241.py | 5f9e1f70d8d00d56dc413490590abeb0fc61230ec06b3d40e985650bb204616a
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1190_run\waiters_241.py | 120 | contains "(P / "pad4").mkdir()"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1186_run\wait_pad3.py | 48 | contains "(P / "pad3").mkdir()"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_241\zero_queue.py | 317 | contains "ZQ_START host"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\wait_241_s08.py | 129 | contains "W_LIMIT not started, nothing was touched"
C13 | line | T5\cl1163_approval_mtr_womd_s08_move_241_and_nas_copy\APPROVAL_CL1163_MTR_WOMD_S08_MOVE_241_AND_NAS_COPY_BY_SHA.md | 24 | contains "必须晚于 06 当时估计的最晚结束时刻"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\CONFIG_241_S08.json | 31 | contains "rows_limit_s": 10800"
C15 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move_r3\move_s08.py | b3eafad5e5536c3d34f29ffc8edcb6db736a746a7d94f2c82748b5d2c0bf9051
C16 | output | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_02\pkg_133\CONFIG_133.json | regex thsxw@10\.4\.42\.139 | exactly 2
C17 | line | T5\cl1163_approval_mtr_womd_s08_move_241_and_nas_copy\APPROVAL_CL1163_MTR_WOMD_S08_MOVE_241_AND_NAS_COPY_BY_SHA.md | 18 | contains "241 可写那四个目录，133 用自己的挂载读回并改名"
C18 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move_r3\move_count.py | 269c7ea00b3a312a20d6ca9e6bfcc48cb6490ceef9fe56230b58b753d76506d3
C19 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move_r3\reserve_rows.py | 3a89a63f07deb5493865140c888651fac97fb7457ae04e5b94f2bec16e2b2017
C20 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C21 | output | T5\cl829_mtr_formal_training_entry\exec\cl1190_run\records\TEST_STEPS_02.txt | regex TEST_STEPS_PC 5 of 5 | exactly 1
C22 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\install4\arm_241_s08_r4.sh | ddf48b68105108cfa1a744fd2519cd899e94cc2ddb2e7e6e52f2f562f0f454ce
C23 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\install4\arm_241_s08_r4.sh | 5 | contains "cp PACKAGE_SHA256_R4.txt PACKAGE_SHA256.txt"
C24 | sha | T5\cl1191_ruling_mtr_womd_241_server_side_pad_and_s08_arming\RULING_CL1191_MTR_WOMD_241_SERVER_SIDE_PAD_AND_S08_ARMING.md | 27d68769968b5c71c9902a097132d0bda47da85ff0a94548a25df21b488a5d60
N01 | nocode | 统筹的决定、条件、要求、估计、推断与未读未核事项
```
