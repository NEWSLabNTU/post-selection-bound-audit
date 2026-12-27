# 跨训练实例的复现性与精度独立咨询
Tier 1 - 外部意见可能改变论文叙述，依据原汇总和推导复核。
Action: run T5\cl_mainline_reproducibility_20261220\consult.py

[C115] 仅本轮一次付费生成，复用现有密钥，指定 Astra 旗舰模型、推理 max、输出上限 100000 tokens。复用已核单次提交程序，以返回编号查询同一响应，按实际用量计费并收取完整状态和用量。输入为匿名科学争议、原有汇总及方法，无私人路径、真值、模型工件或逐窗行。密钥不进入材料。不对实验发令。[C115][C101][C102][C103][C104][C105][C106]

挑选的研究问题、初步解读、三颗及合并配对带、车日方差与真实分母均有原件。已核按全体折算的贡献和不同分组。[C09][C35][C43][C47][C48][C49][C55][C60][C107][C108][C109]

```access
READ | pc | T5\cl_mainline_reproducibility_20261220\QUESTION.md
READ | pc | T5\cl_mainline_reproducibility_20261220\request.json
READ | pc | T5\cl_mainline_reproducibility_20261220\consult.py
WRITE | pc | T5\cl_mainline_reproducibility_20261220\SENT.json
WRITE | pc | T5\cl_mainline_reproducibility_20261220\ACK.json
WRITE | pc | T5\cl_mainline_reproducibility_20261220\ANSWER.md
WRITE | pc | T5\cl_mainline_reproducibility_20261220\PARTIAL.txt
WRITE | pc | T5\cl_mainline_reproducibility_20261220\RECEIPT.json
```

```claims
C09 | sha | T5\cl_mainline_precision_20261220\QUESTION.md | 8a49427e031bacb30c6c3453e1ba1db200fd5f6878a3f4cf84b03699a8fe8b16
C35 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C43 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\contrasts_theta.json.indexed | bfbb88ccc73c875710ef6eec1da6f3c554b1417180c54793c687f67f1f77b6ce
C47 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json | 1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6
C48 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\POST_READ_STDOUT.txt | 14a61ec5a52b27ed37c345ec1227124e457b5e4a8420736d2f3b554fcafba5b6
C49 | sha | T5\cl_mainline_next_after1328_20261218\WF_SUMMARY_ONLY.txt | 75deda6498d5c7d62c7941f14b6a9633f0481aed856e5adc1e4e5b51bab86964
C55 | sha | T5\cl986_keyan3_dispatch_womd_post_read_script\exec\post_read.py | 3dc9ca80e1e63decd5787132eb4d2a35f93c8fceffb9fcd50006f3ee0caa6bf7
C60 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\outer30_r2\summary30.py | 16f6c8e833527202c158fbc595e1b4fad443e5027d87d9ce23faf32df94a5dac
C101 | sha | T5\cl_mainline_reproducibility_20261220\BRIEF.md | 5a3a6578e697e08671f938612fedfcd76409763c207432e1e96fd96e0195e097
C102 | sha | T5\cl_mainline_reproducibility_20261220\AGGREGATES.md | b8e2854c5dd4b91ff19b10755b1a53a5ef907d30a397b90df9972fe17557dd67
C103 | sha | T5\cl_mainline_reproducibility_20261220\QUESTION.md | bc930c5edc939c22f826c1fd943030055566153761340eccc7bb94a6c170eb8f
C104 | sha | T5\cl_mainline_reproducibility_20261220\request.json | bd5926089423fd73b4397bcd928d9e08cce055de03495bc7932e59c8effded91
C105 | exec | T5\cl_mainline_reproducibility_20261220\consult.py | 73974bba58d9fe1b1f4bfd7ee6ba2b08b016cf663aec3ed57a4055372533de9c
C106 | sha | T5\cl_mainline_reproducibility_20261220\pack.py | 6f31f0e528d02a4bf2f21bbbf0d603a31598f7d8938ff58557f0321d8fccba5b
C107 | sha | T5\cl_mainline_precision_20261220\REPORT_r3.md | f0495c2a6d3b46e62b9fd9171d7c2714ca800ea1e2d868774ae7eb7c6f7e5ee9
C108 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\bands.py | 9d394c0ecb2e3f8a61afffb49feb2313f8185a6a411e9636aeb17eb79db8a80e
C109 | sha | T5\cl162_policy_pipeline_code\code\inputs\stat_inference.py | f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df
C115 | plan | verify_generation_usage_and_completion
```
