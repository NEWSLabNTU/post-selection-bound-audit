# 补充 02（CL965）：R2 接入第一轮参照 H_cv、G_direct、P_del 的真实冻结件，不用替身

Tier 1 - R2 是开发集无标签输入上的演练，可重做；写错的代价是第 7 项的接线（摘要绑定、门槛约定、H_cv 规则）在演练中没被走到，留到 7b 之后的真实批才暴露。本件不放行 7b、任何真值读取、封存或留出集访问。
Action: run
写于 2026-12-05 15:54，会话「留出线7b」。收件方：CL965 的执行方，即交付了 `T5\cl965_heldout7b_apply_entry\exec\STOP_CL965_DEPLOYED_V5_MANIFEST.md` 的会话 [C01]。本件回答你在 v5 通过 48 项核对之后的提问，补充派发 CL965 [C02]，补充 01 [C03] 与派发其余各节不变。

## 1 裁定

R2 用第一轮参照的真实冻结件，不用替身。规格第 6 节第 7 项要求用原系统自己的权重、标准化、预算与数值门槛，并写明 CL231 的终版权重与标准化留在 241、摘要在其运行清单里 [C04]。这些件都在，可读，读它们不是真值访问；用替身就走不到第 7 项真正要接的部分。[N01]

被否的做法：替身参照。替身能验证字段齐全，验证不了三件事：载入件的摘要与登记清单一致、门槛为正负无穷时的动作约定、H_cv 作为规则（没有权重）的实现。这三件在真实批上出错就要重开。[N01]

## 2 文件、摘要与适用系统

适用系统：三个 AutoBot 系统 s20261006、s20261007、s20261008，各用自己的一套 [C05]。G_rank 不在第 7 项之列，不接 [C04]。

- G_direct 与 P_del 的终版权重与标准化：241 上 `/home/thsxw/cl131/policy_real_cl231/runs/own/final/` 下 `<策略>_s<系统>_weights.{bin,json}` 与 `<策略>_s<系统>_standardizer.{bin,json}`，两种策略各 3 个系统、每套 4 个文件，共 24 个。这个目录的全部文件在 15:40 的只读列名里出现过 [C06]。期望摘要逐个从本机 `T5\cl231_policy_stage_real_run\results\runs\own\MANIFEST.json` 读（键名 `final/<文件名>`，字段 `sha256`）[C07]，再与 `results\logs\runs_sha256.txt` 交叉核对 [C08]；不手抄、不从本件抄。文件格式由 `save_arrays` 定义：`.bin` 按键名排序存 C 序字节，`.json` 记键、dtype、形状、偏移与 `.bin` 的摘要 [C09][C10]。
- 每个系统每种策略的预算 T、门槛 τ 与终拟合种子：本机 `results\runs\own\selection\<策略>_s<系统>.json` 的 `final.chosen` 与 `final.final_seed`；G_direct、P_del 的这个文件里还记着权重与标准化 `.bin` 的摘要，须与 MANIFEST 一致 [C11]。9 个文件的摘要见声明块 [C12]–[C20]。
- H_cv 没有权重：它是规则，选可用的已占槽位与候选由预先算好的列给出，门槛取 selection 文件里的 τ [C21][C22]。τ=0 的 H_cv 与强制 G_direct（门槛取负无穷、预算取所选 T）按冻结代码的定义 [C23][C24]；强制版作用在终版模型上，是我对“需要时保留”这一句在套用阶段的读法，你在第 0 步若发现代码或规格与此矛盾，停下报告。[N02]
- 冻结代码：241 上 `/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code`（派发已列为 READ），本机同版副本 `T5\cl224_policy_label_variants\v1_2\code\cl162\core.py` [C25]。权重载入与打分走这份代码的 `predict` [C26]，不另写网络结构。

## 3 新增验收性质（加在你的验收计划里，另存新文件名，首次运行这几行之前记下摘要）

- P9 第 7 项载入的每个文件，其摘要等于 MANIFEST 的对应项，G_direct、P_del 的还等于 selection 文件里的记录。应失败的情形：把 s20261007 的权重接到 s20261006。[C32]
- P10 预算与门槛逐系统逐策略取自 selection 文件，批上不重算；门槛为正无穷时该策略不动作，为负无穷时对每个可用窗口动作，与冻结代码的 `apply_threshold` 一致 [C27]。应失败的情形：把正无穷当作缺失值并回退到默认门槛。[C33]
- P11 正对照：在开发集无标签输入上，A1 算出的 τ=0 H_cv 动作逐窗口（`window_id`、`act`、`o`、`i`）等于本机已存的 `results\runs\own\actions\H_cv_tau0_s<系统>.csv` [C28]。这份文件由同一规则在全部可替换窗口上算出，不经标签 [C23]。应失败的情形：把“最大最近距离的槽位”换成最小。[C34]
- P12 第 7 项在开发集上产出的动作只封存、不接任何标签、不算收益。终版模型是在这 40 个车日上拟合的，在同一批上算收益是样本内的数，没有用处。G_direct、P_del 的已存动作文件是五折外推的 [C29]，与终版模型的动作不应相等，不拿来比。[C35]

## 4 范围说明

派发第 7 节第 3 条的“不做新的前向”指轨迹预测器的前向 [C30]；第 7 项策略网络的打分与 N6 的 r̂ 一样属于 A1 的套用计算，不在禁止之列。这是我对自己派发的澄清。[N01]

可预见的失败（经 SSH 包装器 [C31]）：某个文件摘要不符或载入因代码报错，属前者即停报（不改用替身），属后者按工程修正、另存新文件名、重跑一次并在报告里列出。[N01]

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用的变体，不是取代关系，理由同 CL900、CL949 与 CL965 派发
```access
READ   | pc  | T5\cl965_heldout7b_apply_entry\DISPATCH_CL965_HELDOUT_APPLY_ENTRY_STAGE1.md
READ   | pc  | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_01_CL965_DEPLOY_V5_TAR.md
READ   | pc  | T5\cl231_policy_stage_real_run\REPORT_CL231.md
READ   | pc  | T5\cl231_policy_stage_real_run\results\runs\own\*
READ   | pc  | T5\cl231_policy_stage_real_run\results\logs\runs_sha256.txt
READ   | pc  | T5\cl224_policy_label_variants\v1_2\code\cl162\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | pc  | T5\cl965_heldout7b_apply_entry\exec\*
READ   | 241 | /home/thsxw/cl131/policy_real_cl231/runs/own/final
READ   | 241 | /home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
READ   | 241 | /home/thsxw/cl131/policy_pipeline_v1_0/features
WRITE  | 241 | /home/thsxw/cl131/cl965_apply_entry
FORBID | 241 | /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5
FORBID | 241 | /home/thsxw/cl131/cl183_seed1/table_real
FORBID | 241 | /home/thsxw/cl131/policy_real_cl231/unlock
FORBID | 142 | *
FORBID | 243 | *
FORBID | 118 | *
```
```claims
C01 | sha | T5\cl965_heldout7b_apply_entry\exec\STOP_CL965_DEPLOYED_V5_MANIFEST.md | 037f1a4e27cc98cc983cf3e8d1841eba794fef01a816844e7f89437cc7145232
C02 | sha | T5\cl965_heldout7b_apply_entry\DISPATCH_CL965_HELDOUT_APPLY_ENTRY_STAGE1.md | aec31af47f2812f91c8d6f2cfe824dcc905ebbd056a5b7e0a84b81af24c93257
C03 | sha | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_01_CL965_DEPLOY_V5_TAR.md | 1b36d723a2e0de591ec90641b8f3417f9d80c6ce7226d6695753e539b91fa201
C04 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 103 | contains "CL231's own final weights and standardizers stayed on 241, with hashes in its run inventory"
C05 | sha | T5\cl231_policy_stage_real_run\results\runs\own\CONFIG.json | b21ff536a89af4bba91791c07f3b20e5d19026baa4cac3ade1923e4b9bd34592
C06 | line | T5\cl966_heldout7b_d2_dev_dependence\exec\records\s01_find_241.out | 158 | contains "/home/thsxw/cl131/policy_real_cl231/runs/own/final/G_direct_s20261006_standardizer.bin"
C07 | sha | T5\cl231_policy_stage_real_run\results\runs\own\MANIFEST.json | e517d21f6b191356e6cae89c8f18323e47bf7528abaa41e15f3ce335d471ceee
C08 | sha | T5\cl231_policy_stage_real_run\results\logs\runs_sha256.txt | 678b11cc1a95f701c77b212de19fb094f1b08a6fecb1712b4253bf1a626a7b83
C09 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\core.py | 833 | contains "out['weights_file_sha256'] = save_arrays(stem + '_weights'"
C10 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\core.py | 837 | contains "def save_arrays(stem, arrays):"
C11 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 143 | contains "留在 241 的有"
C12 | sha | T5\cl231_policy_stage_real_run\results\runs\own\selection\H_cv_s20261006.json | 9a82e77a2fbd43b4d820838109837ea867d89a3c8ed0327aec0f53cbf4c19e7c
C13 | sha | T5\cl231_policy_stage_real_run\results\runs\own\selection\H_cv_s20261007.json | 142f9b65f1e354cff417fabc87c1dded6ac221ab8cde806d95ac561e817707f6
C14 | sha | T5\cl231_policy_stage_real_run\results\runs\own\selection\H_cv_s20261008.json | 03bed2b68d6b9a429ce3377ac2446d448467a7e7f7e20d9ec653e84777773360
C15 | sha | T5\cl231_policy_stage_real_run\results\runs\own\selection\G_direct_s20261006.json | 529a86ee2935b175861b85feb5abc786a29f44e099c81744cde14c691291e3de
C16 | sha | T5\cl231_policy_stage_real_run\results\runs\own\selection\G_direct_s20261007.json | 1e2ca33f22a37a4e237e035527f041179606581678bff381e29945d0885f3153
C17 | sha | T5\cl231_policy_stage_real_run\results\runs\own\selection\G_direct_s20261008.json | 3eb9afe61b2d40ae3cae741143d8a90c6f089aaeb6fc69d0986de157303078fd
C18 | sha | T5\cl231_policy_stage_real_run\results\runs\own\selection\P_del_s20261006.json | 0912abbb3b92d956f8402e4059b6af025e077782a46ee7ceff619b40bffe73c4
C19 | sha | T5\cl231_policy_stage_real_run\results\runs\own\selection\P_del_s20261007.json | f54243ad05395a8c729ae504779ea89aa0290622b0f3a561c86de6cb59b5005f
C20 | sha | T5\cl231_policy_stage_real_run\results\runs\own\selection\P_del_s20261008.json | 25a96f6b18150ae065da3585ac5d94dba02c4bfe22bc39a14d23e4924a72c495
C21 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\core.py | 651 | contains "return eidx, dev.hcv_s[wins], dev.hcv_row[wins]"
C22 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\core.py | 806 | contains "if policy == 'H_cv':"
C23 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\run_pipeline.py | 156 | contains "r['tau0'] = C.apply_threshold(dev, 'swap', sc, best, 0.0, e)"
C24 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\core.py | 705 | contains "forced_parts.append(apply_threshold(dev, kind, sc, best, -math.inf, test_eidx, pred=pb, T=ch['T']))"
C25 | sha | T5\cl224_policy_label_variants\v1_2\code\cl162\core.py | 933547dfeb81e5cd035ca8416772cae0f255fd37bece3e6b106a4d9cad1b6a60
C26 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\core.py | 572 | contains "def predict(dev, cfg, policy, std, state, net, rows):"
C27 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\core.py | 303 | contains "def apply_threshold(dev, kind, scores, best, tau, eval_idx, pred=None, T=0):"
C28 | sha | T5\cl231_policy_stage_real_run\results\runs\own\actions\H_cv_tau0_s20261006.csv | 76a3dc0cb7315e03caf5ddb4c586cb4b5329f754d93690d10f408a48fe0cc52a
C29 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\run_pipeline.py | 168 | contains "'oof_actions_sha256': r['oof'].digest()"
C30 | line | T5\cl965_heldout7b_apply_entry\DISPATCH_CL965_HELDOUT_APPLY_ENTRY_STAGE1.md | 31 | contains "不做新的前向、不训练、不做真实盲拟合"
N01 | nocode | 本会话的裁定、理由与范围；不是对代码行为的断言
N02 | nocode | 本会话对规格一句的读法，标为我的约束，交执行方第 0 步核
N03 | nocode | 验收性质，由执行方写检查脚本
C31 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C32 | plan | CL965.P9
C33 | plan | CL965.P10
C34 | plan | CL965.P11
C35 | plan | CL965.P12
```
