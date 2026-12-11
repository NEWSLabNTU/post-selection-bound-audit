# CL1001 交付 · Δ_WF 真实锁定（含 07、08 真实 F3 与真实打分的结果）
Tier 3 - 本交付报告一次真实锁定运行和它之前的四次真实开发访问（07、08 的 F3 与打分，负责人已签）；错在这里，Δ_WF 会建立在错误的回执或错误的配置上，下游所有以 Δ_WF 为尺度的判断都跟着错 [C02][C04][C16]。
Action: none

本文件取代 r1 和 r2；两者都没有送出，r1 有两处引用编号写错，r2 被 gate 拒绝（四处缺标签或手写时刻）[N01]。

## 0 结论

真实锁定只跑了一次，返回码 0，两条路径一致，算术核对通过：Δ_WF = 2.488 mm（2.4881979157507845），三颗均值 248.81979157507843 mm [C16][C22][C40][C41][C42]。
三颗的开发集原生 S0 Top-1 ADE 日等权均值：06 为 248.385 mm，07 为 241.801 mm，08 为 256.273 mm；每颗 2,915 窗口、0 个 NA、40 天、146 段录制 [C43][C44][C45][C46]。
锁定 JSON 已回到 PC，摘要 de864fdd…，摘要已记入任务目录 [C16][C23]。
锁定的输入是三份正式打分回执，都为 passed：06 的 309dacb5…，07 的 f62f6ff5…（第 74 条），08 的 f18243b1…（第 76 条）[C10][C29][C31][C47][C48]。

## 1 放行顺序的落实

放行规定的顺序是：08 P4 结束 → P6 合成锁定 → 07、08 的 P5 送审并由负责人签字 → 真实 F3 与真实打分 → 两份正式回执都是 passed → 一次真实锁定 [C02][C03]。
负责人签了 07 r3 和 08 r2 的 F3 节与打分节；签字要求 P6 先通过我的四项核对，再做 07 的 F3 [C04]。
P6 合成锁定的四项核对全部 PASS，合成 Δ 为 43.511 mm（合成目标上的数，不锁定任何东西）[C09][C49][C50]。
07、08 的 F3 和打分各开一次，按一次性规则记账（第 73–76 条）[C30][C37][C51][C52][C53]。

## 2 P6 合成锁定（放行要求的合成部分）

合成 JSON、锁定输出和两次 stdout：[C05][C08][C06][C07]。
启动 ssh_log #6351（23:05:52），只读读取 #6362；提取与四项核对的输出见 [C09]，上一份交付已报告这些结果 [C38]。

## 3 07、08 真实 F3 与真实打分

07 F3：#6369 启动，00:28:49 预留，00:49:44 关闭；passed，Top-1 对 CV 均值 −420.6 mm、上界 −358.1 mm，minADE6 对 K6 均值 −380.3 mm、上界 −334.4 mm；读 795 个窗口 [C37][C54][C55][C56]。
07 打分：#6394 启动，04:17 结束（返回码 0），#6417 收取；十一项核对全 PASS，读 2,915 个窗口，PC 日志对账后为 78d2fad3… [C29][C57][C58][C59]。
08 F3：#6420 启动，04:59:18 预留，05:11:59 关闭，#6423 收取；passed，Top-1 对 CV 均值 −407.70 mm、上界 −342.97 mm，minADE6 对 K6 均值 −374.20 mm、上界 −328.96 mm；读 795 个窗口 [C30][C60][C61][C62][C63][C64]。
08 打分：#6425 启动（05:51:13），08:40:54 结束（返回码 0），#6439 收取；十一项核对全 PASS，读 2,915 个窗口，PC 日志对账后为 02e99b2a… [C31][C65][C66][C67][C36]。
08 的两次交易按补遗 08，用的工具与 07 相同；只有收取脚本换成只回传摘要的 r2（见披露 1）[C36][C32][C33][C34]。

## 4 真实锁定

配置由 gen_real_lock.py 生成：它先核对 06 回执在 PC 上的副本和 07、08 对账结果中的回执摘要，再写出配置、启动脚本和读取脚本 [C13][C14][C10][C11][C12]。
真实配置 REAL_CONFIG.json 的摘要为 bdb95502…，08:57 记录 [C10][C15]。
启动脚本先跑 df，再拒绝已存在的 real_01，确认没有其他 CL1001 进程，在 241 上核对锁定脚本和三份回执的摘要，写入配置并核对摘要，然后分离启动（nice 15、ionice -c2 -n7、只用 CPU）[C11]。
ssh_log #6442 于 09:14:16 发送，09:14:17 启动，所有摘要都是 OK [C39][C19]。
锁定于 09:16:52 写出 JSON，返回码 0；只读读取 #6450（09:30:16，距启动 16 分钟）[C68][C20]。
PC 上的提取脚本核对六项，全部 PASS：返回码；JSON 摘要与 241 打印的摘要和 DELTA_WF_WRITTEN 行一致；配置、代码、聚合器摘要；三颗的 formal 与回执摘要；两条路径一致且算术成立；每颗 2,915 窗口 [C21][C22][C40][C41]。
真实 JSON、lock.out、lock.rc 和两次 stdout：[C16][C17][C18][C19][C20]。

## 5 ssh_log 编号与时刻（锁定部分）

| 编号 | 时刻 | 内容 | 依据 |
|---|---|---|---|
| #6351 | 12-07 23:05:52 | P6 合成锁定启动（含拒收用例） | [C06] |
| #6362 | 12-07 23:51 | P6 只读读取 | [C07] |
| #6440 | 09:12:04 | 真实锁定启动脚本；SSH 连接超时，未到达 241 | [C25][C24] |
| #6441 | 09:14:07 | 重连后只读检查：real_01 不存在，无锁定进程 | [C26][C27][C70][C71] |
| #6442 | 09:14:16 | 真实锁定启动（唯一一次运行） | [C19][C39][C24] |
| #6450 | 09:30:16 | 真实锁定只读读取 | [C20][C68] |

## 6 下一步

锁定 JSON 和摘要已记下，补充 02 的三次读取和 FDE 三次读取现在可以开始 [C23]。
两者的脚本已写好；我先在 241 上用 06 的合成目标排练，排练通过后再做真实读取，结果另交 [C69]。

## 7 披露

1. 发布第 2.3 节：07 打分的收取沿用了 06 的收取清单，把两份半径回执和四个 INVALID_WINDOWS 文件的字节复制到了 PC（records/real_score_s07_01/collected/）。我没有打开或显示它们，也不删除。07、08 的 F3 输出按签字的判定规则必须读取。08 改用只回传摘要的收取 r2 [C35][C34][C32][C33]。
2. 09:12:04 的 #6440 因 VPN（NEWSLAB442）掉线，SSH 连接超时，脚本没有在 241 上运行。我按常设规则先重连 WiFi 再重连两条 VPN，连接恢复后先只读确认 real_01 不存在，再发同一个启动脚本。重连时 NEWSLAB215（142）也断开了约 20 秒 [C24][C25][C26][C27][C28]。
3. #6441 距 #6440 只有两分钟。#6440 没有到达服务器；#6441 是网络规则要求的重连后只读检查 [C24]。
4. 07、08 的四次交易按签字的一次性规则向 cl149 的访问日志追加了后缀（第 73–76 条），这是派单写禁区的签字例外 [C04][C01]。

```claims
C01 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/DISPATCH_CL1001_WAYFORMER_S07_S08_F3_SCORING_PREP.md | 9149c9212462bd5504e3aed684e3346a774948622ba016214efcc2cebc6bc36d
C02 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/DISPATCH_DELTA_WF_LOCK_REAL_RUN_20261207.md | f0ad147007a7a32167adedb6b429aefad141ab82c11d958f534feb30454af7b2
C03 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/OWNER_RULINGS_IN_CHAT_20261207_02.txt | dff8f0f437a08c0ff0ef91fd2aec6696e078e0859ffe5e85b4f24bbf595652cc
C04 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/OWNER_SIGNATURE_P5_S07_R3_S08_R2_20261207.txt | 287b57a58b5c73c544f751b5b7548cc5aed328419a0d1965390c8de08dc57cd4
C05 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/delta_wf_lock_synth_01/DELTA_WF_SYNTHETIC.json | e747cfec83fa5a7b5582cd7c11c64b6805d1e41eb050d467403a69bba2abbbb1
C06 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/delta_wf_lock_synth_01/stdout_6351.txt | ab127abf6b72eb1100fe7ec6e22fbfe7d29b087648681453320d55e6b2c5c7b0
C07 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/delta_wf_lock_synth_01/stdout_6362.txt | d0152315c02848562e3a6e80383389d245e629da3b3b239ecb6e5438ec9d0dbe
C08 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/delta_wf_lock_synth_01/lock.out | 2c0826eee291f3ae3a812af95b08b107b8ab189ecdbd2a69269f27b416bd9a93
C09 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/EXTRACT_P6_SYNTH_OUTPUT_01.txt | 1042fbc63e59bd30457528fb6a2661bd0e2fcf8d5e771b5b4dec4b7a236f0376
C10 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/delta_wf_lock_real_01_prep/REAL_CONFIG.json | bdb955028810c61f8570f3569dacc2ad373dd19650587a2bdca934bd4d2bed12
C11 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/delta_wf_lock_real_01_prep/lock_real_241.sh | cdfce55396bcf0498c37147dc192e394b7c4c4d0d2b797003c23012c795eac10
C12 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/delta_wf_lock_real_01_prep/read_real_241.sh | 6a31119a8416de1d30cc96c587380cf164ba7155fe5ca6c7b7674c0daa963c8f
C13 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/exec/gen_real_lock.py | 89bac539afff4cf7fa1fc042392212e2b5f21797c47708b7f52d86bb6debd3d0
C14 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/GEN_REAL_LOCK_OUTPUT_01.txt | 5aadd7fc39a6214772a38e51c36a6ea47310c45234b346b9872e3dcc162dc733
C15 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/REAL_LOCK_CONFIG_DIGEST_01.txt | 36b2ca0fad79ef44f70ee394adda0d69664a628b8cc48ca4e598acd9759b1101
C16 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/delta_wf_lock_real_01/DELTA_WF.json | de864fdda84cf37d0a26027d393a39b78ed9cd83cd56395117c4e17c273a751e
C17 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/delta_wf_lock_real_01/lock.out | 7d7a106bbf60ecc1976d0e5ecebf006e2be28447f25a83cae61e25c12347b223
C18 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/delta_wf_lock_real_01/lock.rc | 9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa
C19 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/delta_wf_lock_real_01/stdout_6442.txt | 19e888d613abb101083aff520f4209728631637ae4c95364cd5149bb6fc7f746
C20 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/delta_wf_lock_real_01/stdout_6450.txt | 9b301b0bd25cbefb194cd5f23792ced2925a3c93b25f55495ff44d92eb0fd134
C21 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/exec/extract_real_lock.py | 3f184a8e59069eef6252081ca99eef45bd5b86cf2f0989d6b78594f2a6bf1bdc
C22 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/EXTRACT_REAL_LOCK_OUTPUT_01.txt | c9e474df83baabf10ffd644c0b3cc711a94d16a5a8281014578fe149a7a91764
C23 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/DELTA_WF_REAL_DIGEST_01.txt | 216b4a0efd411a89329f50c3fd0d09fc69e7d8e2e91f61881d8d50209426223c
C24 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/NETWORK_DROP_6440_NOTE_01.txt | ec09e0a013b0ca54df98e07fba95668a81b5e317a7155c9a1175a23f216575e3
C25 | sha | cl131_post_seed2_tools/phase_b/ssh_log/6440_10.4.42.241/stderr.txt | bb0345f43f523ffc668f9895a4a7b01889896089719131337b4828be10c7a9f8
C26 | sha | cl131_post_seed2_tools/phase_b/ssh_log/6441_10.4.42.241/stdout.txt | f0c1d26f53e2e59ee079a93d0e94c5eb368158f76ebed8a8ff255bd0061c2b96
C27 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/delta_wf_lock_real_01_prep/precheck_after_6440_241.sh | a826a1806f4f141945b49c93895419d3716d91f10a53a88cf44d42a412080ca2
C28 | sha | net_tools/records/reconnect_20261208_091332.txt | 71aeb04302de84466a29ad8643ad8ece9623686f827c700769c2da5b1a574a72
C29 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_REAL_SCORE_S07_OUTPUT_01.txt | abf339fceaea350d20176d0078689965a7134e6628802542c6b5bf84cce6ec5d
C30 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_REAL_F3_S08_OUTPUT_01.txt | 0e4a274910a512d4029f3b70cc8ee7eb2379f9377a62bb65aafc536999e5e0db
C31 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_REAL_SCORE_S08_OUTPUT_01.txt | 98ca283b83716d59cd57c02dc73119fa0f5db15139963a0a8062541f058ab1ce
C32 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/exec/reconcile_real_score_r2.py | 7dd7aaf5c7319e7b574cec8a30dff00bdb29a321cbf7b0c2b3b5bffb9d9e8086
C33 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_REAL_SCORE_r1_to_r2.diff | ab99989696848ff0f9f929851954faefb2b9bdca845318f3a9e9f1887e81018c
C34 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/real_score_s08_01/collect_s08_241_r2.sh | 0fc71fdf0204a8ca596e7c753f08764b685c8126a85fa5b1fe0d0b531a794124
C35 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RELEASE_2_3_COLLECTION_NOTE_01.txt | 67d9abb2b92a1bf22baf9698d18d5458673d581888da5a22d9ee9715ae0bc699
C36 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/PLAN_PART_B_ADDENDUM_08.md | 6d7c5517029c30178eb589d92f4959a4e7c88118440292847f3ae203b6f6ff8b
C37 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_REAL_F3_S07_OUTPUT_01.txt | 5126b09f03afed51185601b46a6f1f4ee342035dda17404a9ddceae70cb8b583
C38 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/DELIVERY_CL1001_S08_r1.md | f168c01664201f3bd436f4c3cf979265c8f6bd65ca54eb11a97369bd0b285671
C39 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/delta_wf_lock_real_01/stdout_6442.txt | regex START lock 2026-12-08 09:14:17 | exactly 1
C40 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/EXTRACT_REAL_LOCK_OUTPUT_01.txt | regex ^RESULT real_lock PASS$ | exactly 1
C41 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/EXTRACT_REAL_LOCK_OUTPUT_01.txt | regex ^CHECK .* PASS | exactly 6
C42 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/delta_wf_lock_real_01/DELTA_WF.json | regex "delta_wf_mm_display": "2.488" | exactly 1
C43 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/delta_wf_lock_real_01/DELTA_WF.json | regex "mean_mm_repr": "248.38549148714702" | exactly 1
C44 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/delta_wf_lock_real_01/DELTA_WF.json | regex "mean_mm_repr": "241.8009178595998" | exactly 1
C45 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/delta_wf_lock_real_01/DELTA_WF.json | regex "mean_mm_repr": "256.2729653784885" | exactly 1
C46 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/delta_wf_lock_real_01/DELTA_WF.json | regex "n_na_windows": 0 | exactly 3
C47 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_REAL_SCORE_S07_OUTPUT_01.txt | regex ^FORMAL_RECEIPT_SHA256 f62f6ff59cef807e14943bc51287167e5019fdb047279e931be4e6fec0eb7b01$ | exactly 1
C48 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_REAL_SCORE_S08_OUTPUT_01.txt | regex ^FORMAL_RECEIPT_SHA256 f18243b17c397b533c89ce79c17881eedf13837c5d3eae98a2f3c17d5f19aafc$ | exactly 1
C49 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/EXTRACT_P6_SYNTH_OUTPUT_01.txt | regex ^RESULT p6_synthetic PASS$ | exactly 1
C50 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/delta_wf_lock_synth_01/DELTA_WF_SYNTHETIC.json | regex "delta_wf_mm_display": "43.511" | exactly 1
C51 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_REAL_F3_S07_OUTPUT_01.txt | regex "number": 73 | exactly 1
C52 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_REAL_SCORE_S07_OUTPUT_01.txt | regex "number": 74 | exactly 1
C53 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_REAL_SCORE_S08_OUTPUT_01.txt | regex "number": 76 | exactly 1
C54 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_REAL_F3_S07_OUTPUT_01.txt | regex ^F3_PASSED True$ | exactly 1
C55 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_REAL_F3_S07_OUTPUT_01.txt | regex "top1_vs_cv": \{"computable": true, "mean_mm": -420\.62.*"passed": true.*"upper_mm": -358\.06 | exactly 1
C56 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_REAL_F3_S07_OUTPUT_01.txt | regex ^F3_READ_WINDOWS 795$ | exactly 1
C57 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_REAL_SCORE_S07_OUTPUT_01.txt | regex ^CHECK .* PASS$ | exactly 11
C58 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_REAL_SCORE_S07_OUTPUT_01.txt | regex ^READ_COUNT 2915$ | exactly 1
C59 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_REAL_SCORE_S07_OUTPUT_01.txt | regex ^RECONCILED pc_log 78d2fad351ca5efff423ec66d4943d47800e148e107d379abc0f3d93acd685e8$ | exactly 1
C60 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_REAL_F3_S08_OUTPUT_01.txt | regex ^F3_PASSED True$ | exactly 1
C61 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_REAL_F3_S08_OUTPUT_01.txt | regex "top1_vs_cv": \{"computable": true, "mean_mm": -407\.69.*"passed": true.*"upper_mm": -342\.97 | exactly 1
C62 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_REAL_F3_S08_OUTPUT_01.txt | regex "minade6_vs_k6": \{"computable": true, "mean_mm": -374\.20.*"passed": true.*"upper_mm": -328\.95 | exactly 1
C63 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_REAL_F3_S08_OUTPUT_01.txt | regex ^CHECK .* PASS$ | exactly 6
C64 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_REAL_F3_S08_OUTPUT_01.txt | regex ^F3_READ_WINDOWS 795$ | exactly 1
C65 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_REAL_SCORE_S08_OUTPUT_01.txt | regex ^CHECK .* PASS$ | exactly 11
C66 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_REAL_SCORE_S08_OUTPUT_01.txt | regex ^READ_COUNT 2915$ | exactly 1
C67 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_REAL_SCORE_S08_OUTPUT_01.txt | regex ^RECONCILED pc_log 02e99b2ad9f88db6e48c4f4768c2c323596235fcf024d608a6b46fdef72ca794$ | exactly 1
C68 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/delta_wf_lock_real_01/stdout_6450.txt | regex 09:16:52\.\d+ \+0800 lock\.rc | exactly 1
C69 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/DEV_READS_SCRIPT_DIGESTS_01.txt | 6100178318a562f61703c875d305ee9b1b5849859e52f0664752360e7bbd308b
C70 | output | cl131_post_seed2_tools/phase_b/ssh_log/6441_10.4.42.241/stdout.txt | regex ^REAL_01_ABSENT$ | exactly 1
C71 | output | cl131_post_seed2_tools/phase_b/ssh_log/6441_10.4.42.241/stdout.txt | regex ^NO_LOCK_PROCESS$ | exactly 1
N01 | nocode | my reading, decision or recommendation; not an assertion about what existing code does
```
