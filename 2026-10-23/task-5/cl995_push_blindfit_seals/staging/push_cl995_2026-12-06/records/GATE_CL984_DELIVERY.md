# 把关记录 CL984：盲终拟合真实运行（三个系统）

Tier 3 - 写错的代价是 7b 第 3、4 项绑错封存物或读取次数；恢复途径：按本表所列回执、记账链与绑定原件重核。本件不放行推送以外的任何东西。
Action: none
写于 2026-12-06 20:48，会话「留出线7b」。对象：报告 [C01]，回执 PASS [C02]；派发 [C03]；负责人签署存档 [C04]。数值由 Claude Science 在云端从回执、绑定、放行文件与状态文件重算。[N01]

## 1 核对表

| 项 | 来源 | 结果 |
|---|---|---|
| 报告摘要与回执 | 本机重算 [C01]；回执末行 [C02] | 相符，PASS |
| 三张回执的状态 | 回执原件 [C05][C06][C07] | 三张都是 SUCCESS、退出码 0、非有限标志 0、回退 0、N6-1se 的 m 为 40 |
| 回执绑定的是签署的绑定 | 回执的绑定摘要对三份绑定文件重算 [C08][C09][C10] | 三系统相同 |
| 代码与 H5 身份 | 回执的可执行清单摘要、H5 摘要 | 等于冻结清单 8bc12a07… [C11] 与固定 H5 摘要 ab698b23… [C12] |
| 输入身份 | 回执的六个输入摘要 | 三系统的账本头与索引摘要等于固定身份表 [C13]，其余四项等于绑定值 |
| 折计数 | 回执 | 等于登记的五折计数 [C14] |
| 发布槽 | 回执时刻减启动时刻 | 三系统都是 10,801 秒（启动时刻取整到秒），即启动后第一个槽，没有重启 |
| 放行文件 | 三份放行文件 [C15][C16][C17] | 五个字段与 worker 的核对一致 [C18] |
| 记账在启动之前 | 状态文件里意向条时刻与启动时刻 [C19] | 三系统意向条都早于启动 |
| 访问日志只追加 | 状态文件的六个事件 | 第 70、71、72 条各有意向与关闭；六次追加首尾相接，第一次追加前为 8160a339…，等于 Wayformer 06 对账值 [C20]；最后一次追加后为 023464df… |
| 签署 | 执行方存档的签署文本 [C21] | 三个绑定摘要各出现一次；文本同我存的签署存档第 3 行 [C04] |
| 封存目录 | 收尾时远端输出 [C22] | SEAL READY；执行方没有读封存内容（执行方自述，未核于服务器） |
| 第 72 条关闭前 SSH 超时 | 原始错误输出 [C23]；之后收到回执的输出 [C24] | 回执发布于原槽，只是收取晚了；不影响读取次数 |
| W5 | 逐次读数 [C25] | 三次剩余显存 21,766、14,304、23,761 MiB，都高于 7,449 MiB，无 MPS |

## 2 结论

接受。三个系统各用一次开发集读取生命期，第一次启动即封存，没有重启，所以论文可写“每系统拟合一次”，不需要 00:49 裁定的披露句 [C26]。三份交接物摘要：20261006 为 22650936…，20261007 为 49459486…，20261008 为 90ef12f6… [C05][C06][C07]。下一步是把封存摘要随外部时间戳推送（11-21 00:08 的 O2 裁定）[C27]。[N01]

```claims
C01 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\REPORT_CL984.md | fcf809ab432c148d9e7b8a165d58a166e72da7ba99c09bf805d56cbdb3dbead3
C02 | output | T5\cl984_heldout7b_blindfit_real_run\exec\CLAIMS_REPORT_CL984.txt | regex ^RESULT: PASS$ | exactly 1
C03 | sha | T5\cl984_heldout7b_blindfit_real_run\DISPATCH_CL984_BLINDFIT_REAL_RUN.md | 66b523d285f64acf540882938648ebebafcc18030188b02dcef7b213119f170d
C04 | sha | T5\cl984_heldout7b_blindfit_real_run\OWNER_SIGNATURE_2026-12-06_1053.txt | a2b1b257bdae33577f56377a09b5f81eafb59d5606da4d5022fd0bf93972fde7
C05 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\CL984_s20261006_a1_RECEIPT.json | bb1cb5848b46e9f89709bf0f65660cc7aa9828e29078df474365529f24070317
C06 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\CL984_s20261007_a1_RECEIPT.json | 2a6ee6a9c6e779061cbad558018e999fff86fbf41453af4a2672f54bb94aa2e7
C07 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\CL984_s20261008_a1_RECEIPT.json | 1689d8343efd9e0e1e2a4f4c34dbcd64dc63d02001773a4d81c63d280ea0d8d4
C08 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261006.json | 531d979e3bd1db1237e79e8848a20e32d92047a7c80892a423b2a2e5f0c0cf41
C09 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261007.json | 491c64b7bec57b2ee2738d686bdc6ece71544fa0b3d58ebfc06f43b1735c1bc0
C10 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261008.json | 1dba6297a08bbdf20d8c292bb363e640a3a8b6359c2a8e8c7f01dcd960a145ca
C11 | line | T5\cl468_cl449_v5_freeze\GATE_CL449_V5_CODE_FREEZE.md | 6 | contains "8bc12a071cfb9083279758c8e36c1e683a6b35cdc5700e327380e37dc65ec1b2"
C12 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | 18 | contains "ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa"
C13 | sha | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | f1a19dae52fc1de39ba1ae9d789bf1ed446cb6590cfb5148fbc5938c8812b9d9
C14 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | 19 | contains "EXPECTED_FOLD_COUNTS = [[10, 47, 940, 685], [9, 34, 680, 592], [9, 27, 540, 475], [7, 23, 455, 441], [5, 15, 300, 262]]"
C15 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\release_s20261006.json | 19ae3f7705041be4467a58b2e162efbf32d7a4ddfcf31408b026ae60895472bd
C16 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\release_s20261007.json | e577427ab782c4d721408b13506e353823037427591ebb2277a78c2509893336
C17 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\release_s20261008.json | 079966cde7a0ca8d969e08d2b66fa9ad6d9eead2f6b2c682414c908a1f1d1ee2
C18 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 197 | contains "rel.get('phrase') == 'RELEASE-CL449-BLIND-FIT:%d:%s' % (system, bsha)"
C19 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\state.json | adcde8e60862e45346ff1b98d946e578f7e5e0fd7a4ad21256ae94328ed7735f
C20 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\records\real_score_06_01\RECONCILED.json | 72 | contains "8160a3394748eb3955e454d1d6f75db289c970a01025d1f148ebe0c772a64224"
C21 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\OWNER_SIGNATURE.txt | d7a7b5e64d71ac9087b1ce2224922cd445d087902ccb23c084e22beb9744a9df
C22 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6143_10.4.42.241\stdout.txt | regex ^SEAL READY$ | exactly 1
C23 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6137_10.4.42.241\stderr.txt | 1 | contains "Connection timed out"
C24 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6142_10.4.42.241\stdout.txt | c4fef6b110d48c183f759ef024077e3425f4de4dc5105d225d9c89b2e819a021
C25 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\w5.jsonl | efc631b9d204ad1f3eb00c66631f30c2b1cbc97a07cb3f81911a4a5aca641a9b
C26 | line | T5\cl448_rulings_o4_reader_supplement_blind_fit\RULINGS_2026-11-21_0049_o4_and_womd_module.md | 17 | contains "论文不得无条件写“每系统拟合一次”，须附披露"
C27 | line | T5\cl445_gate_spec_v0_2_survey_wayformer_plan\RULINGS_2026-11-21_0008_wayformer_womd_o2_o4.md | 13 | contains "摘要推送时间戳"
N01 | nocode | 把关的范围与结论；重算在云端 Claude Science 运行中
```
