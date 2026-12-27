# 给统筹：〔锁〕三格、起跑前三件、跨家族复核逐条判断（NDPNet T1）

Tier 3 - 若判断有错，T1 的一次性真值读取可能在花掉之后失败，或读完才发现少一项；负责人下首读批示之前都能改正 [N01]。
Action: none

科研（11），Claude Code，写于 2026-12-24 14:34，台北时间。一份报告，回 12-24 验收第 1–3 条 [C01] 和 12-24 安排第 1–3 条 [C02]。**首读没有批，本报告不是放行** [C91]。没有用 Workflow 或多代理。正式程序一字未改。

## 一、新的结果（都是首读前的检查，没有正式结果）

1. **〔锁〕三格（安排第 1 条）：通过。** 脚本从签字记录 [C08] 读出三个摘要，与 cl_mainline_ndp_lock_20261224 下三份文件的实际摘要相同，与说明里写的也相同 [C07]。数值清单复核钉的是 aad37f41…，等于 r10 空跑算出的那个，没停 [C12]。三格已填进放行件定稿候选 02：source 4fc43fac… [C09]，fixed_decision 5c130cce… [C10]，inventory_review 9212ea3e… [C11]。
2. **第 2a 步：做完。** DenseTNT 受托验收点名 8 个文件 [C38]；NDPNet 读本包（就是 S5 的代码）里有同名的 4 个，其中 3 个不同，列在附一，交主线总表 [C13][C14]。
3. **第 2b 步：通过** [C22]。kit05 原样的 plan 读真实的定位文件、名册、缓存，走完 5,858 窗 [C23]；顺序摘要、折号摘要都与配置相同 [C24][C25]；包外打开的只有这三份 [C26]；场景根目录下打开 0 次 [C27]；两个必须不通过的改动停在预定那一行 [C28][C29]；护栏拒绝的只有我放的三个探针 [C30]。
4. **第 2c 步：通过，只报个数。** 三颗的正式件和先封件，每颗 5,858 行；四栏逐窗量每栏 3,247 行有值、2,611 行为空，空行数等于没有替换菜单的窗数，字符串 0 行 [C31][C32]；计数脚本的自检先过 [C33]；三颗的逐窗日志都写了 3,247 行 [C34]。
5. **S5（验收第 1 条）：** receipt_p01 核 S5 内容通过 [C03]；投影回执 S5_PROJECTION.json 摘要 25ddde0a… [C04]，已填进放行件〔S5〕格；S5 状态页（无数值）[C05]，回执通过 [C06]。S5 的数值没发、没进台账。
6. **走查表、证据清单、放行件（验收第 2 条）：** 定稿候选 01 已出；本次又出 02，取代 01，并进了上面四件和复核的判断（文件见第七节）。
7. **跨家族复核（验收第 3 条）：** 13:40:45 发出一次 [C35]，14:09:29 收到 [C36]，回答 [C37]；不会再发。共 16 条，外加一条前提校正。逐条判断在附二：**属实 9 条，部分核实 1 条，有可能 4 条，不成立 2 条**；没有一条要我停，没有一条要改正式程序才能起跑。

## 二、开始和结束

- 第 2b 步（241 记录 #11461）、第 2c 步（#11462）都已结束，退出码 0。复核的调用已结束。
- 我在任何服务器上都没有在跑的进程。

## 三、实际卡点

- 首读没有批 [C91]。放行件只剩〔批〕：最晚起跑时间、clearance、首读批示（须含例外那一句 [C90]）、起止时间。

## 四、剩余时间及依据

- 照 10:50 裁定第 4 条：起跑后由第一颗已完成的拟合外推；参考值是 DenseTNT 实测 14.2 小时 [C53]。现在没有新的估算。

## 五、下一步

- 批示到了：填〔批〕各格，出放行件定稿（新文件），照走查表 02 第 0 行起跑 [C98]。在那之前我不动 241 上的任何东西。
- K3a、K3b 照验收第 4 条，等 T1 跑起来再写。

## 六、要统筹定的事

1. **第 02、05 条要不要改正式程序。** 我建议不改：02 要在同一块盘刚写成功后立刻写失败才会发生，代价是一颗；05 只影响 FDE 合并，读后规则可以挡住误读。改了要重走一次演练。若统筹要改，我写改动和演练，等批。
2. **第 01 条：要不要请人数 DenseTNT 首读里普查为 false 的窗数（只数个数）。** 那是带标签派生的东西，我没打开。我认为不必：跳过只看真值的有效位，与模型无关，DenseTNT 首读走过同样的跳过并跑完。
3. **第 13 条：要不要起跑前算一次 G_rank 实际批大小的无标签上界。** 不碰标签，结果只决定证据清单里峰值那一项能不能事先说清。我建议算，统筹定。
4. **走查表 02 新加的两条读后规则请认可**：一颗是否用过，以盘上 .done 为准；FDE 合并的状态不是 complete 就不读它的合并值，通过的颗以主 joint 为准。
5. **例外那一句由统筹去请**（安排第 4 条）；放行件第六节第 9 条已写明它必须在批示里 [C90]。

## 七、交付文件（都过了闸门，回执在同目录）

- 放行件定稿候选 02：T5\cl1329_keyan11\ndp_t1_prelaunch\RELEASE_NDP_T1_FINAL02_20261224.md，SHA-256 c4355b2269949f57b00d3219ea28be8cbe330d4e75d0ab6a49d4a1a6037668f2，回执 CLAIMS_RELEASE_NDP_T1_FINAL02_20261224.txt [C87]
- 走查表定稿候选 02：T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_FINAL02_20261224.md，SHA-256 39f3e73ae497b77d9c9a8cce3fa88b486777a96b818fa2aa7fdb6d016b11c0ad，回执 CLAIMS_WALK_NDP_T1_FINAL02_20261224.txt [C88]
- 证据清单定稿候选 02：T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_FINAL02_20261224.md，SHA-256 5291beab82e2e4ae12981b17c49ca63911fdb940d52e30dac53d0467cdaef299，回执 CLAIMS_EVIDENCE_NDP_T1_FINAL02_20261224.txt [C89]
- 本报告的路径和摘要在交付时另给。

## 八、偏离和工程小事

- 证据清单 02 第一次过闸门时，我把未填时间的备份起了闸门自用的 .nowfill 名字，闸门读它报错；改名为 .unfilled.md 后重跑通过，正文没变。
- 走查表 02、放行件 02 都由脚本从 01 生成（ndp_t1_prelaunch\tools 下 make_walk_final02_01.py、make_release_final02_01.py），每处改动须恰好匹配一次，只新建文件 [C99][C100]。
- 2a 里 train_refs.json、dev35.tar.sha256 两个不同的文件，我只比了摘要，没逐行看内容 [C20]。

## 附一：第 2a 步的不同（交主线总表）

| 文件 | 与谁不同 | 不同在哪 | 对 T1 的影响 |
|---|---|---|---|
| cl298_core.py | DenseTNT 的 K6 a03 和 T1 两份 [C39] | 拟合内存上限默认值，DenseTNT 32 [C15]，NDPNet 12 [C16]；读不到常驻内存时，DenseTNT 停，NDPNet 跳过这一次检查 [C17] | t1_run 把上限改成会话里的 32 GiB [C40]，所以只剩读不到常驻内存那一支不同 |
| reader_r2.py | 只与 DenseTNT K6 a03 不同，与 DenseTNT T1 相同 [C41] | T1 才有的连续存储快路 [C42] | 与 DenseTNT T1 用的是同一份 |
| fixed19.py | DenseTNT K6 a03 [C43] | NDPNet 只有 11 行，与 K6 那份前 11 行相同；验收点名的 67–90 行 NDPNet 里没有 [C18][C19] | NDPNet 包里没有那一段，也就不会调用 |
| cl245_core.py | 三份相同 [C44] | — | — |

main_candidate_CL1318、capture19、refit19、targets19 在 NDPNet 里没有同名文件 [C45]。另外，DenseTNT T1 代码与 NDPNet 包同一相对路径的文件 52 个，48 个相同，4 个不同：cl298_core.py、r9_input.py（NDPNet 加了 S0、F0 路径核对 [C21]）、train_refs.json、dev35.tar.sha256 [C20]。

## 附二：跨家族复核逐条判断

前提校正（S5 是合成数据，不算真实标签上的覆盖）：同意。定稿候选 01 没说过 S5 覆盖了真实标签。

| 条 | 复核所说（我的概括） | 我核对的 | 判断 | 处理 |
|---|---|---|---|---|
| 01 | 未来帧无效的窗被跳过，支持变小，可能触发折检查 | 跳过和支持检查 [C46][C47][C48]，折检查 [C49]；DenseTNT 首读用的主程序是同样三行 [C50][C51][C52] | 机制属实。跳过只看真值有效位，与模型无关；DenseTNT 首读走过并跑完 [C53]。每颗有替换菜单的窗 3,247 个 [C31]，平均每折约 649 个（我算的），要一整折都无效才触发 | 不挡；数不数见第六节第 2 条 |
| 02 | reserve 记下之后写日志出错，该颗算用过而没读到真值 | reserve、accepted 两次提交后各写一行日志 [C54][C55][C56][C57]；日志写盘不接异常 [C58]；结果之前也写一行 [C59] | 属实。要在刚写成 reserve 记录的同一块盘上写一行出错才会发生；2b 时 /home 可用 580,486,108 KiB [C60]。概率很低，代价一颗 | 不改程序，写进披露；走查表 02 加第 14b、22b 行 [C92][C93] |
| 03 | journal 半提交：.done 建了，最后一次 fsync 出错 | [C61][C62][C63][C64] | 属实。两种半状态下都还没读真值 | 不改程序；走查表 02 第二节加规则，以盘上 .done 为准 [C94] |
| 04 | 先封不保护 FDE；第三次拟合用精确相等 | 精确相等核第二轮总数 [C65]；policies.py 与 DenseTNT T1 那份相同 [C66] | 缺口属实。精确相等是同一确定性重算；DenseTNT T1 在真实数据上过了，r08 三颗也过了 [C67] | 只披露 |
| 05 | FDE 合并缺一颗时状态 failed，但保留两颗的合并值 | [C68][C69][C70] | 属实 | 不改程序；读后规则见第六节第 4 条；走查表 02 加第 25b 行 [C95] |
| 06 | 逐窗四栏可能在两份件里同时全空 | 出错时整颗四栏都为空 [C71] | 机制属实；r08 实测是满的 [C31] | 读后检查每颗逐窗日志须是 written 3247 [C34]；证据清单 02 第 19 号已改正 [C96] |
| 07 | 先封比对没核 SEAL.json 本身 | 比对函数只比动作、部件和 seed.json [C72] | 属实 | 收货时重算 SEAL.json 摘要；不挡 |
| 08 | 补充表一行不合就整表丢 | require 属实 [C73]；整表退回那一段我没逐行核 | 部分核实；只丢补充列 | 不挡 |
| 09 | 判定不读两项 | 判定函数不读 max_bound_violation_mm 和 donor 计数 [C74] | 属实 | 读后加一项核对；不挡 |
| 10 | 门槛返回值可能不是布尔 | 用 bool() 包了 [C75] | 不成立 | — |
| 11 | FDE 逐窗重建的容差可能让该颗 FDE 丢掉 | 没逐行核；r08 有没有走到 N6 起作用、S 替换两支没数 [N02] | 有可能；丢的是该颗 FDE | 收货时看 fde_log；披露 |
| 12 | 三颗都过时两处合并值可能有浮点差 | 两处是同一 fsum 除以颗数、同顺序同字段 [C76][C77] | 不成立 | — |
| 13 | G_rank 实际批大小；全步数 8 线程没跑过 | 走查表已写没跑过 [C78]；演练峰值上限 22,372,084 KiB [C79] | 有可能。超过上限是证据缺口，不一定崩溃；起跑要求可用内存不低于 40 GiB [C80] | 见第六节第 3 条 |
| 14 | 峰值记录未必证明三颗总峰值 | — | 有可能；是证据可信度的问题 | 收货时核 admin/log.jsonl 的 peak_reset |
| 15 | 第 24、25 步实际先后与走查表不同 | M 里先交内存汇总件、再算补充表、只接六类异常 [C81][C82][C83]；primary 记录在 M 返回之后 [C84][C85][C86] | 属实；定稿候选 01 写反了。六类以外的异常会留下 joint.json 而没有 primary 记录 | 走查表 02 第 24、25 行已改 [C97]；旁目录补做覆盖 |
| 16 | 私有文件写完没 fsync | — | 有可能（主机崩溃或存储故障） | 跑完立刻 sync 并核摘要；不挡 |

```claims
C01 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ACCEPT_S5_FINAL_20261224.md | 6 | contains "找出花费之后才会出错、而我们没走过的步骤"
C02 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_LOCKS_PRESTART_20261224.md | 13 | contains "都过了，出放行件定稿候选，只留〔批〕的空格"
C03 | line | T5\cl1329_keyan11\ndp_s5_port\l241\run_receipt_p01_01_run01.txt | 5 | contains "RESULT PASS"
C04 | sha | T5\cl1329_keyan11\ndp_s5_port\l241\restricted_pc\S5_PROJECTION.json | 25ddde0ac7de052a4a004077337cd9fbbb50a3da6b76d7016185798fc2f86471
C05 | sha | T5\cl1329_keyan11\STATUS_S5_MAINLINE_20261224.md | fea871283c98e6e09c6f7e42b6928da029212eb6bc7cb810e77b1ed5f34c5fff
C06 | line | T5\cl1329_keyan11\CLAIMS_STATUS_S5_MAINLINE_20261224.txt | 36 | contains "RESULT: PASS"
C07 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\LOCKS_01.txt | 20 | contains "RESULT PASS"
C08 | sha | T5\cl_mainline_signatures_20261224\SIGNATURE_RECORD_MTR_LOCK_AND_NDP_LOCK_20261224.md | 538f6ef60fd8dabf084c0d9297e042c804b04de715dd01427f5322a4ed4e7d5f
C09 | sha | T5\cl_mainline_ndp_lock_20261224\SOURCE_NDP_T1_20261224.md | 4fc43facd86ccaf254f996ba5ca559e2b838c9a11869507079736939150c954c
C10 | sha | T5\cl_mainline_ndp_lock_20261224\FIXED_DECISION_NDP_T1_20261224.md | 5c130ccefe86a9d27f23c82d064d4850509aad7b59de1a89b4ea0c07e845b393
C11 | sha | T5\cl_mainline_ndp_lock_20261224\INVENTORY_REVIEW_NDP_T1_20261224.md | 9212ea3e8c0f77c2c6cc3ca848681dc06d7cbe4f40fe7abface1bbaaf9cde860
C12 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\LOCKS_01.txt | 18 | contains "inventory review pins the r10 dry digest \| observed aad37f41e1d141f8017f0a7a96cea5fcfbfc17d3026cd053ba05ab384fa3f880"
C13 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\COMPARE_NAMED_01.txt | b15c4f980691aa66ebfb76f777c284c7763abc2a321b37b3c082e0a6f9051571
C14 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\DIFF_2A_01.txt | 621da8730e18e87efc8acc3e5e16ea1446b14571e4e196d2bf8c7b977c3a8b30
C15 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\DIFF_2A_01.txt | 3 | contains "< RSS_LIMIT_GB = 32.0  # CL1324 E9 a02 only"
C16 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\DIFF_2A_01.txt | 5 | contains "> RSS_LIMIT_GB = 12.0"
C17 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\DIFF_2A_01.txt | 7 | contains "if g is None: raise ResourceStop('resident memory unavailable')"
C18 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\DIFF_2A_01.txt | 21 | contains "lines: K6 98 NDPNet 11"
C19 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\DIFF_2A_01.txt | 20 | contains "IDENTICAL"
C20 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\COMPARE_SHARED_01.txt | 2 | contains "SHARED paths 52 \| equal 48 \| different 4"
C21 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\DIFF_2A_01.txt | 29 | contains "need(full and self.name=="NDPNet","actual S0 path")"
C22 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10b_01_call01.txt | 35 | contains "CHK10B_RESULT PASS"
C23 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10b_01_call01.txt | 17 | contains "BASE plan passed rows 5858"
C24 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10b_01_call01.txt | 18 | contains "BASE order_digest_computed 8904d9e76b64dd2b2ff4670f7d1e4179c42ef1b40dd2efecb3276e5805e6374f equals_cfg True"
C25 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10b_01_call01.txt | 19 | contains "BASE fold_digest_computed 877b21fb7f5ebde8618e232bfbafcbabe9c832fac7c59075fea307a67ad1a6d4 equals_cfg True"
C26 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10b_01_call01.txt | 26 | contains "BASE outside_set_equals_locator_roster_cache True"
C27 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10b_01_call01.txt | 27 | contains "BASE opens_under_truth_root 0"
C28 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10b_01_call01.txt | 28 | contains "MUSTFAIL order_digest_one_char REFUSED RuntimeError line 192"
C29 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10b_01_call01.txt | 29 | contains "MUSTFAIL fold_digest_one_char REFUSED RuntimeError line 193"
C30 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10b_01_call01.txt | 30 | contains "GUARD refused_total 3 refused_are_the_three_probes True"
C31 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_count2c_01_call01.txt | 8 | contains "COUNT final 20261006 rows=5858 empty_menu=2611 N6_projection:value=3247 N6_projection:none=2611 N6_projection:string=0"
C32 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_count2c_01_call01.txt | 13 | contains "COUNT early_seal 20261008 rows=5858 empty_menu=2611 N6_projection:value=3247 N6_projection:none=2611"
C33 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_count2c_01_call01.txt | 7 | contains "SELFTEST PASS"
C34 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_count2c_01_call01.txt | 17 | contains "WIN_LOG 20261008 F0-29 written 3247"
C35 | line | T5\cl1329_keyan11\xreview_t1_20261224\send_01_log.txt | 4 | contains "2026-12-24T13:40:45+08:00 accepted: id resp_0671ff179df21c9c006b2cb05c85a887d0bbc855f333bdfb30"
C36 | line | T5\cl1329_keyan11\xreview_t1_20261224\send_01_log.txt | 9 | contains "2026-12-24 14:09:29"
C37 | sha | T5\cl1329_keyan11\xreview_t1_20261224\response_gpt\RESPONSE_GPT_XREVIEW_T1.md | d07e1a95ab38cbd4b89969e9d3009aa25ba71ef60ad284dd6d201d2e82a6461a
C38 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\COMPARE_NAMED_01.txt | 2 | contains "named in prompt (8): reader_r2, main_candidate_CL1318, capture19, cl245_core, cl298_core, refit19, targets19, fixed19"
C39 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\COMPARE_NAMED_01.txt | 18 | contains "ROW cl298_core.py \| 86a21dc86c56 \| 86a21dc86c56 \| a197e7db61ed \| DIFFERENT \| DIFFERENT"
C40 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 283 | contains "kernel.RSS_LIMIT_GB = s['worker_bytes'] / 2 ** 30"
C41 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\COMPARE_NAMED_01.txt | 14 | contains "ROW reader_r2.py \| 54ec7b5fbdca \| 520f92d4f31b \| 520f92d4f31b \| DIFFERENT \| EQUAL"
C42 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\DIFF_2A_01.txt | 13 | contains "# T1 only. A dtype conversion with copy=True can preserve Fortran order."
C43 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\COMPARE_NAMED_01.txt | 21 | contains "ROW fixed19.py \| b177bca95ed7 \| - \| d0cf2aff6e82 \| DIFFERENT \| no T1 file"
C44 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\COMPARE_NAMED_01.txt | 17 | contains "ROW cl245_core.py \| d41f915f55ff \| d41f915f55ff \| d41f915f55ff \| EQUAL \| EQUAL"
C45 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\COMPARE_NAMED_01.txt | 15 | contains "ROW main_candidate_CL1318.py \| 579999986650 \| 76f42e625658 \| - \| no NDPNet file \| no NDPNet file"
C46 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 199 | contains "census.append([w,bool(valid.all())])"
C47 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 200 | contains "if not valid.all():continue"
C48 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 212 | contains "need(len(scenes)>4,"final support")"
C49 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\policies.py | 101 | contains "check(set(folds[mask]) == set(range(5)), "missing eligible fold")"
C50 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | 177 | contains "census.append([w,bool(valid.all())])"
C51 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | 178 | contains "if not valid.all():continue"
C52 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | 190 | contains "need(len(scenes)>4,"final support")"
C53 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_R08_RULINGS_20261224.md | 7 | contains "参考值是 DenseTNT 实测 14.2"
C54 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 300 | contains "self.journal.commit('reserve-' + str(seed)"
C55 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 301 | contains "self.log('reserve', seed=seed)"
C56 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 318 | contains "self.journal.commit('accepted-' + str(s), dict(seed=s, private=h))"
C57 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 319 | contains "self.log('accepted', seed=s)"
C58 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 215 | contains "os.fsync(self.f.fileno())"
C59 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 433 | contains "log('result', status=result['status'])"
C60 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10b_01_call01.txt | 2 | contains "DF_HOME_AVAIL_KIB 580486108"
C61 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 89 | contains "os.mkdir(name + '.done', 0o700, dir_fd=self.fd)"
C62 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 90 | contains "os.fsync(self.fd)"
C63 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 92 | contains "self.stages.append(name)"
C64 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 96 | contains "return os.path.isdir(os.path.join(self.path, name + '.done'))"
C65 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\policies.py | 175 | contains "round-two totals"
C66 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\COMPARE_SHARED_01.txt | 9 | contains "SAME cl436_womd_reader_implementation/k31_cl1027/cl1114_h/policies/policies.py \| 23fa02647aa2"
C67 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 52 | contains "ACC_RESULT PASS"
C68 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\fde33.py | 225 | contains "passers = [s for s in SEEDS if docs.get(s) and docs[s].get('gate') == 'passed']"
C69 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\fde33.py | 248 | contains "category='seed_record_absent', seeds=absent))"
C70 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\fde33.py | 355 | contains "write_new(self.folder() / 'joint.json', encode(together(docs, self.ref)))"
C71 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\win35.py | 29 | contains "On any exception or mismatch all four fields are None for every row of that seed"
C72 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | 140 | contains "def compare(seal, final):"
C73 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\paper29.py | 38 | contains "p.require(abs(off) <= t_off + TOL)"
C74 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_judge_r2.py | 28 | contains "def judge(joint):"
C75 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\items18.py | 228 | contains "passed = bool(ci is not None"
C76 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\endpoints.py | 62 | contains "math.fsum(seed_products[s][key]['point'] for s in passers) / len(passers)"
C77 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\fde33.py | 194 | contains "point=fsum(cells[s][k]['point'] for s in passers) / len(passers)"
C78 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_FINAL02_20261224.md | 36 | contains "全步数、8 线程在 NDPNet 上没跑过"
C79 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 33 | contains "limit_kib 22372084"
C80 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_FINAL02_20261224.md | 16 | contains "可用内存不低于 40 GiB"
C81 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 419 | contains "need(receive(pin,paper) is True"
C82 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 423 | contains "receive.side21=tables29.t1(products,j,1e-9)"
C83 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 424 | contains "except (ValueError, KeyError, TypeError, IndexError, AttributeError, ArithmeticError) as error:"
C84 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\same_pass.py | 121 | contains "need(recipient(cfg['model'],sink.table.passing,sink.rows) is True)"
C85 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\receive30.py | 32 | contains "need(primary('T1', pin, model, passing, rows) is True)"
C86 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\receive30.py | 34 | contains "return finish(model, passing, rows)"
C87 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\RELEASE_NDP_T1_FINAL02_20261224.md | c4355b2269949f57b00d3219ea28be8cbe330d4e75d0ab6a49d4a1a6037668f2
C88 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_FINAL02_20261224.md | 39f3e73ae497b77d9c9a8cce3fa88b486777a96b818fa2aa7fdb6d016b11c0ad
C89 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_FINAL02_20261224.md | 5291beab82e2e4ae12981b17c49ca63911fdb940d52e30dac53d0467cdaef299
C90 | line | T5\cl_mainline_signatures_20261224\NOTE_TO_COORDINATOR_LOCKS_SIGNED_20261224.md | 20 | contains "例外要写进首读批示。"
C91 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_LOCKS_PRESTART_20261224.md | 14 | contains "首读没有批。批示里要有例外那一句，我来请。"
C92 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_FINAL02_20261224.md | 31 | contains "\| 14b \| S 301 行：reserve 记录写下之后"
C93 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_FINAL02_20261224.md | 40 | contains "\| 22b \| S 319 行：accepted 记录写下之后"
C94 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_FINAL02_20261224.md | 60 | contains "两处不一致时按盘上 .done 认"
C95 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_FINAL02_20261224.md | 44 | contains "\| 25b \| once 的 with 块退出时"
C96 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_FINAL02_20261224.md | 32 | contains "\| 19 \| 逐窗 N6 门控的投影与阈值"
C97 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_FINAL02_20261224.md | 43 | contains "\| 25 \| M 返回之后，交件函数才把主表交给收件方"
C98 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_FINAL02_20261224.md | 16 | contains "\| 0 \| 起跑前，241 上的外层启动方"
C99 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\tools\make_walk_final02_01.py | 68 | contains "assert n == 1, (n, old[:70])"
C100 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\tools\make_release_final02_01.py | 56 | contains "assert n == 1, (n, old[:70])"
N02 | nocode | 说明本行没核过的部分，不断言代码
N01 | nocode | 分级说明，不断言代码
```
