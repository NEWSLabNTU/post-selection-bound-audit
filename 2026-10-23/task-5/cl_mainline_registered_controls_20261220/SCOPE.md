# 留出登记对照与跨模型复现的独立科学咨询
Tier 1 - 外部意见可能影响论文解释。按原登记和汇总独立核对。
Action: run T5\cl_mainline_registered_controls_20261220\consult.py

[C150] 仅本轮一次付费生成，复用已有密钥，选旗舰 GPT-6.3 Astra，推理 max，输出上限 100000 tokens。以实际回执和计费量为准，已提交则按同一响应查询。只发不含身份的论文材料、汇总、必要的科学函数和推导，不发单窗件、标签、主机资料或凭据，不发实验指令。[C151][C152][C153][C154][C155]

材料依据为有效登记、两套实现、现有读数及前轮讨论。用原分母、适用域、配对层次、转录公式和反例检验意见。读前、事后及保护范围分开。[C35][C41][C43][C44][C50][C109][C120][C121][C122][C156][C157][C158][C159][C160][C161][C162][C163][C164][C165][C166][C167][C168]

```access
READ | pc | T5\cl_mainline_registered_controls_20261220\QUESTION.md
READ | pc | T5\cl_mainline_registered_controls_20261220\request.json
READ | pc | T5\cl_mainline_registered_controls_20261220\consult.py
WRITE | pc | T5\cl_mainline_registered_controls_20261220\SENT.json
WRITE | pc | T5\cl_mainline_registered_controls_20261220\ACK.json
WRITE | pc | T5\cl_mainline_registered_controls_20261220\ANSWER.md
WRITE | pc | T5\cl_mainline_registered_controls_20261220\PARTIAL.txt
WRITE | pc | T5\cl_mainline_registered_controls_20261220\RECEIPT.json
```

```claims
C35 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C41 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\action_rates.json | 6b3c9b3b162f79cc67ffdfb4749ba13f7399b180eb3209ba9b3e5574831e2001
C43 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\contrasts_theta.json.indexed | bfbb88ccc73c875710ef6eec1da6f3c554b1417180c54793c687f67f1f77b6ce
C44 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | d1c7204221701ca54e766b1e4648907a2783a023b7ba6103a7bb3f78da09bfdf
C50 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | d6cd8d7debd80ce3bbb4ac6a8cae22d60bd281cae6ec3247beba1d1086d17052
C109 | sha | T5\cl162_policy_pipeline_code\code\inputs\stat_inference.py | f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df
C120 | sha | T5\cl965_heldout7b_apply_entry\exec2\postlabel_analysis.py | 37b506e8b0ab35cc05bc891c8ccc9e63c1c6c31acbfc84f9a22a64d3a830e28e
C121 | sha | T5\cl965_heldout7b_apply_entry\exec2\day_bands.py | 6521c64708e3fb823219a240850ddc7092b1cb17dbfb247d829950d0b474b4e4
C122 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_registered.py | 7072f8834f0eb65525be55c8f80fa5e8a4585c7685172765cf9113f854cb2fa7
C150 | plan | verify_generation_usage_and_completion
C151 | sha | T5\cl_mainline_registered_controls_20261220\BRIEF.md | 5fb4530e128394c82cd0f740441f62129481473217f5bb49ab6b04d73756b0dc
C152 | sha | T5\cl_mainline_registered_controls_20261220\pack.py | a8165372f8379a6ac2ee2de937cb1fe5f1a9715a3f1690853099c105706141f0
C153 | sha | T5\cl_mainline_registered_controls_20261220\QUESTION.md | 1f8043dfe2ee1e456d1dfbd29ce5658f51fa18b3a7948f060663266ffc0cbf37
C154 | sha | T5\cl_mainline_registered_controls_20261220\request.json | 77f0384813132a9e65f011f4784820654800a34ae3984ccba819772ff5a51896
C155 | exec | T5\cl_mainline_registered_controls_20261220\consult.py | 73974bba58d9fe1b1f4bfd7ee6ba2b08b016cf663aec3ed57a4055372533de9c
C156 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C157 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C158 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\difficulty.json | be286a704b1f18e1a7337bb55afcfea8e9fc3345d62febe6d05ba3bf830de6cc
C159 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\matching_rates.json | f5a5e0d69176493afefb77605ca382aa04be7bdada43d9800a302fbaff4f1b90
C160 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\b1_adjusted.json | 250772b4cc7ec08afb979c09e0452a81714ad73d393b96285c5af09d876a2423
C161 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\b3_marginal.json | 4f38cdcc3a1a9cb48aaca8dc9aea9918f52f9a15e40f67b1d7ed7f617df72f1d
C162 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\o10.json | 4a5aa89dd57884e80855490ccc2da6884ce64fc5088c31240bf7998173f6f703
C163 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\b2_auc.json | 8f8ada3082bfcee84ee01e5a028c46774ea666da16580b63a9143fa9e9b8d335
C164 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\o11_totals.json | 966fce49e5e4f708e49a5c6441ff85062c1d24d4253a3973084b5117cca77e91
C165 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\o3_pairs.json | 2080690cd399a58dd6f632c1eb978e126a3c45d7b1e8c62e42ccf22640a3b7bf
C166 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_labels.py | 421c42acf07ab734f92b39e4d816331241069846de7f9766a1322abd672ac425
C167 | sha | T5\cl_mainline_reproducibility_20261220\QUESTION.md | bc930c5edc939c22f826c1fd943030055566153761340eccc7bb94a6c170eb8f
C168 | sha | T5\cl_mainline_reproducibility_20261220\REPORT.md | 954257010812b39fd224df86e3603dd24671e7ca2e129685481b07afae0a452b
```
