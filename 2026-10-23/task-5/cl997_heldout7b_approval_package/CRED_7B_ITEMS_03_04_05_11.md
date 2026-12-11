# 7b 凭据第 3、4、5、11 项

Tier 3 - 写错的代价是 7b 批准绑错封存物或漏核一项；恢复途径：本件各行按所绑原件重核，封存物与推送提交可随时重取。本件不放行 7b，也不放行任何留出输入。
Action: none
写于 2026-12-06 21:49，会话「留出线7b」。凭据清单原文在登记第 286 行起 [C01]。负责人 21:41 要求第 3、4、11 项引用 CL995 的提交整理成凭据，第 5 项用新克隆核 MTR 两次推送 [C02]。数值都从下列原件读出，我没有打开任何封存物。[N01]

## 第 3 项：入口版本、两套 α、封存终拟合物、运行日志

| 内容 | 绑定的原件 | 结果 |
|---|---|---|
| 盲终拟合入口 | v5 冻结把关记录，可执行清单 8bc12a07… [C03] | 三张回执的代码清单摘要都等于它 [C04][C05][C06] |
| 无标签套用入口 | 第一阶段交付清单 [C07]；第二阶段交付 [C08] | 两阶段已验收，把关记录见第 9、10 项 |
| N6 与 S 分存的两套 α | 交接物里各臂单独存 α [C09] | 在封存物里，7b 前不读数值 |
| 封存终拟合物 | 三份交接物的 SHA-256：22650936…、49459486…、90ef12f6… [C04][C05][C06] | 回执、放行文件、绑定与签署已于提交 e552bae0… 推送，时刻 21:20:48（UTC+08:00）[C10]；新克隆逐行核过 [C11] |
| 运行日志只含 11.6 许可字段 | 11.6 的可读字段清单 [C12]；回执的字段由生成函数固定 [C13] | 回执只有：状态与退出码、代码、绑定、输入与 H5 的摘要、各折的车日、录制、窗口与可替换窗口数、P10 回退次数、非有限标志、m、交接物摘要、时刻。没有 U、增益、动作率、选出的参数或门槛 |
| 有定义的臂：数值门槛（含 +∞）与原网格号 | 写出前，worker 对交接物的确切字节逐数核对所选行的 τ（含正负无穷）、原网格号与行号 [C14][C15]；这个核对在落名之前 [C16][C17] | 三系统都 SUCCESS，所以三份交接物都通过了逐数核对；数值本身 7b 前不读，由套用入口在 7b 后载入 |
| N6-1se | m 字段逐数核对 [C18]；有定义时核 SE、τ、网格号与行号，未定义时核状态、原因、空 SE／τ／编号 [C19]；未定义不存所选动作率 [C20] | 三系统 m 都是 40 [C04][C05][C06]，N6-1se 有定义；未定义分支在 CL449 用替身钩子走过 [C21]，真实运行没走到 |

## 第 4 项：已封存的 P_diff 参数及未读其 dev 输出的声明

- 封存：P_diff 的标准化参数、种子、更新数与网络状态写进交接物 [C22]，写出前逐数核对 [C23]，随第 3 项的三份交接物一起封存与推送 [C10]。[N01]
- 声明：P_diff 在盲终拟合里只训练，不调用预测、评估或嵌套拟合，不留损失记录 [C24]；回执里没有 P_diff 的任何输出 [C13]；三份交接物没有被任何人打开（执行方自述，服务器上未核）。本线没有读过 P_diff 的任何 dev 输出。[N01]

## 第 5 项：补齐 MTR 两次推送的远端核对

上一版回执里，这两次推送的远端状态写的是审查（4）的读数 [C25]。现在用 CL995 推送脚本在提交之后从远端新克隆的仓库核（我在本机用 git log 与 sha256sum 核） [C11]：[N01]

- 在新克隆的历史里，f21c9935 与 ef4f62c8 依次在 e552bae0 之前 [C26]。[N01]
- 候选稿与签字 A 的文件夹：5 行清单全部一致；其中签字 A 等于签字记录原件 52a2caa2… [C27]，候选稿是 291d9d0d…，签字 A 第 8 行签的正是这个摘要 [C28]。[N01]
- 签字 B 的文件夹：2 行清单全部一致；签字 B 等于本机原件 4736ff5a… [C29]，签字 B 也绑同一候选稿 [C30]。[N01]
- GitHub 收到这两次推送和 e552bae0 的时刻：由 CL996 从远端读，结果另记。[N01]

## 第 11 项：封存次序的记录

登记要求的次序是：批准 → 受保护构建、独立逐键核对及评分掩码核验 → 无标签前向与账本 → 生成无标签分数、动作、参照选择、P_diff 切点及各系统 M2 供体映射与各自 SHA-256 → 封存 → 唯一一次连接标签 [C31]。规格第 8 条列了接标签之前要封存的全部内容 [C32]。[N01]

- 7b 时能出具的部分：批准之前，盲终拟合的三份交接物已于 06:01:53Z、09:04:08Z、12:06:02Z 封存 [C04][C05][C06]，摘要随外部时间戳推送于提交 e552bae0… [C10]。留出集到批准前没有读、没有列 [C33]。[N01]
- 批准之后的各步：每完成一步，记下完成时刻、产物摘要与推送提交号，追加到本项。唯一一次接标签之前，封存包摘要先推送。这一段在 7b 批准时还不存在，所以本项在批准时只含上一条和这个承诺；批准记录（第 13 项）要写明这一点 [C31][C32]。

```claims
C01 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 286 | contains "以下为 7b 应核凭据"
C02 | ruling | T5\cl996_heldout7b_item08_sizes\OWNER_MESSAGE_2026-12-06_2141.txt | 2 | contains "第 3、4、11 项引用 CL995 的提交 e552bae0… 整理成凭据；第 5 项用新克隆做 MTR 两次推送的远端核对"
C03 | line | T5\cl468_cl449_v5_freeze\GATE_CL449_V5_CODE_FREEZE.md | 6 | contains "8bc12a071cfb9083279758c8e36c1e683a6b35cdc5700e327380e37dc65ec1b2"
C04 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\CL984_s20261006_a1_RECEIPT.json | bb1cb5848b46e9f89709bf0f65660cc7aa9828e29078df474365529f24070317
C05 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\CL984_s20261007_a1_RECEIPT.json | 2a6ee6a9c6e779061cbad558018e999fff86fbf41453af4a2672f54bb94aa2e7
C06 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\CL984_s20261008_a1_RECEIPT.json | 1689d8343efd9e0e1e2a4f4c34dbcd64dc63d02001773a4d81c63d280ea0d8d4
C07 | sha | T5\cl965_heldout7b_apply_entry\exec\SHA256SUMS_CL965.txt | d1cb1eb56c3b145de077234e0cdbe4307e193dca9f8cc7a2291a7be6259dc46f
C08 | sha | T5\cl965_heldout7b_apply_entry\GATE_CL965_STAGE2_DELIVERY.md | 02286de389a81ce12e79d797c2341e23bf27a6548c8c0d868198b3cdca220654
C09 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\seal.py | 70 | contains "A[nm + '.alpha'] = f8(ch['alpha'])"
C10 | line | T5\cl995_push_blindfit_seals\REPORT_CL995_PUSH.md | 6 | contains "commit e552bae008d7974fd07dac318ab85fe31464300f at 2026-12-06T21:20:48+08:00"
C11 | sha | T5\cl995_push_blindfit_seals\GATE_CL995_PUSH.md | 118090ddab274addd57654de8228c07df4efae0e42c2758eecb7057fa38ff0b9
C12 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 226 | contains "可读日志仅含退出状态、代码和输入／输出 SHA-256、各折的车日／录制／窗口数、P10 回退到 P3 的次数、非有限标志及 m"
C13 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\receipt.py | 81 | contains "fallbacks, nonfinite_flag, n6_1se_m, handoff_sha256, receipt_utc):"
C14 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\seal.py | 200 | contains "numeric tau (incl. +-inf) and original index, number for number"
C15 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\seal.py | 205 | contains "if got[nm + '.tau'][0].tobytes() != _fbits(ch['tau']) or int(got[nm + '.grid'][0]) != ch['grid']"
C16 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 339 | contains "digest = seal.verify(back, arrays, identity, res, pd)"
C17 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 346 | contains "os.link('/proc/self/fd/%d' % fd, 'HANDOFF.bin'"
C18 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\seal.py | 234 | contains "if int(got['n6_1se.m'][0]) != one['m']:"
C19 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\seal.py | 249 | contains "raise SealError('1se undefined record')"
C20 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\seal.py | 130 | contains "no selected rate is stored"
C21 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 370 | contains "force_1se_undefined"
C22 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\seal.py | 103 | contains "A['pdiff.mean'] = pd['std_mean']"
C23 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\seal.py | 252 | contains "raise SealError('pdiff state')"
C24 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\pdiff.py | 4 | contains "No call to train / fit_and_score / nested / final_policy / predict and no fit log"
C25 | sha | T5\cl972_heldout7b_blindfit_prelaunch\RECEIPTS_7B_ITEMS_05_06_07_12.md | cc4b01500a0047385540ce07d91ba6f561d1d2989f4e3737331ba649574ca467
C26 | line | T5\cl995_push_blindfit_seals\verify\.git\refs\heads\main | 1 | contains "e552bae008d7974fd07dac318ab85fe31464300f"
C27 | sha | T5\cl995_push_blindfit_seals\verify\push_cl858_2026-12-06_mtr_nuplan_v2\SIGNATURE_A_NUPLAN.md | 52a2caa2770be117925fd28730f5219f57bf379c5bcc386b801bd0bade151258
C28 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_A_NUPLAN.md | 8 | contains "SHA-256 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d"
C29 | sha | T5\cl995_push_blindfit_seals\verify\push_cl858_2026-12-06_mtr_womd_signature_b\SIGNATURE_B_WOMD.md | 4736ff5a01541999178b98d6b0212f87e9f5d42d524908ffc3bb010093124f26
C30 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_B_WOMD.md | 21 | contains "291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d"
C31 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 298 | contains "批准 → 受保护构建、独立逐键核对及评分掩码核验"
C32 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 104 | contains "Before **one** label join, seal the ordered keys"
C33 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 27 | contains "7b 获批前不读取、不列出"
N01 | nocode | credential compilation; every value and code fact on these lines is bound by the claims listed
N02 | nocode | my arrangement for the post-approval part of item 11
```
