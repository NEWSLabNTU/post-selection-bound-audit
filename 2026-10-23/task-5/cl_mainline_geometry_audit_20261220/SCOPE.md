# 轨迹预测审计中的反号、位移与可兑现收益

Tier 1 - 本次匿名方法咨询可能影响解释，按原件、代数和反例复核，不修改研究。
Action: run T5\cl_mainline_geometry_audit_20261220\consult.py

负责人同意本轮用现有密钥向 OpenAI 发起一次咨询。gpt-6.3-astra，推理 max，输出含推理上限 100000 tokens，一次创建，按同一编号取回，按实际用量计费。只发送去标识化的设计、公式、已获准的汇总、争点与候选解释，不发凭据、业务路径、逐窗数据、真值或封存件。输出只作分析，不执行答复中的代码。输入及执行见 [C01][C02][C03]，研究技能版次见 [C04]。

前轮材料、各层权重、数值对照、原生与镜像的支持口径、集中度和投影核对见 [C05][C06][C07][C08][C09][C10][C11][C12][C13][C14][C15][C16][C17][C18][C19][C20][C21][C22]。新增留出汇总的分母及三颗分项、开发集边界和前一轮的备选机制见 [C23][C24][C25][C26][C27][C28]。

```access
READ | pc | T5\cl_mainline_geometry_audit_20261220\QUESTION.md
READ | pc | T5\cl_mainline_geometry_audit_20261220\request.json
READ | pc | T5\cl_mainline_geometry_audit_20261220\consult.py
WRITE | pc | T5\cl_mainline_geometry_audit_20261220\SENT.json
WRITE | pc | T5\cl_mainline_geometry_audit_20261220\ACK.json
WRITE | pc | T5\cl_mainline_geometry_audit_20261220\ANSWER.md
WRITE | pc | T5\cl_mainline_geometry_audit_20261220\PARTIAL.txt
WRITE | pc | T5\cl_mainline_geometry_audit_20261220\RECEIPT.json
```

```claims
C01 | sha | T5\cl_mainline_geometry_audit_20261220\QUESTION.md | a253598f9f31aaf671602906cf9f0fb7471809b29337d2556920bc24de11429c
C02 | sha | T5\cl_mainline_geometry_audit_20261220\request.json | 77a351870acd59da9b54283d8351f60c98d661fe532cb2cb97b390792dfe3830
C03 | exec | T5\cl_mainline_geometry_audit_20261220\consult.py | 73974bba58d9fe1b1f4bfd7ee6ba2b08b016cf663aec3ed57a4055372533de9c
C04 | sha | T5\cl_mainline_restart_20261220\READ_SKILLS.txt | 718088c24579283b805ec16692764410b135612dc6787097ecd0837c0ad9f507
C05 | sha | T5\cl_mainline_speed_menu_20261220\QUESTION.md | 48e26175969db2aed8653b843603813f4a90ca6edc6328041603666378b96918
C06 | sha | T5\cl_mainline_speed_menu_20261220\VERIFIED.txt | c173d141caed2b4d0df18e83273272e4f0248fbd3416023c34d638b2b11845bc
C07 | sha | T5\cl_mainline_speed_menu_20261220\PAIRS.txt | 507a96c13cae97f6d63053ed2edb3e36c860cb8adac8a0122984d08a45f5179c
C08 | sha | T5\cl_mainline_speed_menu_20261220\DEVBANDS.txt | 3de412b1ac5ea7462de42aeb16d66d3f9b8ac20105281375ac3b387436c3002c
C09 | sha | T5\cl_mainline_speed_menu_20261220\ADVICE_CHECK.txt | 918f3904916f32239f80984d6f67658f180b0862f562f231a1231fa820f569f9
C10 | sha | T5\cl_mainline_review_board2_20261220\RECHECK.txt | 0b05dca7d55eef7db08dbdf3bb696e9898dc5cbab1714b93e798beb37016d115
C11 | sha | T5\cl290_own_swap_override\part0\REPORT_CL290_PART0.md | ab280feb7b33d7e7ea4dc9cd8fcf64e3814ab03b997899ff6f6372746a20cefa
C12 | sha | T5\cl290_own_swap_override\DESIGN_CL290_v0_1.md | f05eb8a57b0ba257045c33a2ee372ef220c1a2a631327452e22e4dfec3741665
C13 | sha | T5\cl253_swap_information_final_and_cg_f1\REPORT_CL253.md | 45a7877da5dd5fcc331547c113f956865200e2e4a8fe45e67590c86a08f28540
C14 | sha | T5\cl259_direction_prior_selection_controls\REPORT_CL259.md | 0704f6c6d00fc6920986f97abd2e89a294503786270033a348566a30b95cfb37
C15 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json | 1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6
C16 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\contrasts_theta.json.indexed | bfbb88ccc73c875710ef6eec1da6f3c554b1417180c54793c687f67f1f77b6ce
C17 | sha | T5\cl965_heldout7b_apply_entry\exec\actions.py | 32d8f4496c56ef0728e26a8839943ac29ef324251d21a8d4a49e88f7fcd9fbd4
C18 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | d1c7204221701ca54e766b1e4648907a2783a023b7ba6103a7bb3f78da09bfdf
C19 | sha | T5\cl_mainline_speed_menu_20261220\REVIEW_r2.md | 3f480816c654a8f863412c41bb45d88e41f2b5e8bc272897ce502278df65d4a1
C20 | sha | T5\cl253_swap_information_final_and_cg_f1\results\real\out\SUMMARY.json | 0824270f5f6a3d527de33776c162b1b2940628a8dfecf15c05b6f56a6ac722f7
C21 | sha | T5\cl247_bias_audit_native_rerank\REPORT_CL247.md | feed2fe898243aed02b3c451ed1ba806debdae454c333e0a35fa9b4fc3acbce4
C22 | sha | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 58b619ed131b6f9065bfb51837f5f5dcca6cccf63492c91f3ee317b32100332f
C23 | sha | T5\cl_mainline_q6_seed_review_20261220\VERIFIED.txt | 6d56c1e7ae197f60e5477c21c5028411dd6da59e21bd838554d858b6a0812cb1
C24 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\displacement_v11.json.indexed | 9c3b8fe6f9b05889f26756cec5da179f26fb4057c4069c98bb1ea203f355d57d
C25 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\displacement.py | 7dfaef9a6d42be31e958b0841d7e1cfe6d65cf1a658a63c186ead768827825e6
C26 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_registered.py | 7072f8834f0eb65525be55c8f80fa5e8a4585c7685172765cf9113f854cb2fa7
C27 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C28 | sha | T5\cl_mainline_speed_menu_20261220\ANSWER.md | 94c97db554d94dfabaaeb2621745507d628b0eb6d48582b92d8e38ce96b4e0c7
```
