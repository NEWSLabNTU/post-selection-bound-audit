# 241 容量模拟接口的独立处置 [C5800][C5840][C5905]
Tier 1 - 只更正测试替身的参数签名，现场候选、所有断言和手例保持原样 [C13][C1800][C5834]。
Action: none
台北 2026-12-29 13:09。我已查原始退出及同输入的本机只打印诊断。原 C5834 的 sample 调用 os.access 时第二个位置参数给权限掩码，目录描述符以 dir_fd 关键字传入。旧模拟 access 把第二个位置命名为 dir_fd，故重复绑定。异常被候选正确收作 HOLD，未到正常试算。C5907 仅隔离模拟构造并取原异常栈，不接站、不调用原验收入口。原件不动 [C5834][C5904][C5905][C5906][C5907][C5908]。
按原 A6，由统筹明批本次独立工程修复。118 原岗先核第零步、原始错误、两版诊断和本段依据。按 C5904 另存新名，仅把模拟函数定义改为接收 name、mode 两个位置参数及关键字 dir_fd 与原 kw，可额外断言 mode 等于原写和执行位之或。校正前后差异与原拒记录留存。不得修改候选、输入、比较项、反例或原判。新稿预锁摘要后完整验收。本机通过后即把原 C5840 和 C5841 的唯一短口交给 118 原岗，按原文、原时间和原请求直接办理，不等文证，不重发。遇新错连同原证报回。任何标签、数据或实验操作都未获本单批准 [C13][C27][C1800][C4038][C5806][C5834][C5840][C5841][C5886][C5887][C5904][C5905][C5906][C5907][C5908]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C5800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C5806 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29N.md | c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37
C5834 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\P06_CAPACITY_29N.sh | 35daa79d3e2c82f64a0ca081423e09e2d796bc02ef62b87aee3800a3850a3d45
C5840 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CAPACITY_ORDER_29N.md | f21a542559dc9e9506c46286b1f9e3cf9752f68d4c8033c61c5e17ec9ef713f2
C5841 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_CAPACITY_ORDER_29N.txt | 980ff96afbdf9a9a744d16d88f6a341f37219a4a902d8654431830167cd29df7
C5886 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECOVERY_PC_PRIMARY_29N_r2.md | a1e442faeb173709c03271498c959402cef184be2061e57e0845ea0d8f841709
C5887 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECOVERY_PC_PRIMARY_29N_r2.txt | 01124a9729cec8600023bcb78bfa121727f6a9e81e735121eda0c2d60850c288
C5904 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\judge_count_29n.py | 8c2e7bb7e6d3c1a5d9a08a167962cb1d1eed5375ce0c7f2283891bfa5e0fdd81
C5905 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\judge_count_29n.txt | a3c965be2b428bd65a6e0537ad8a4bc77988b77d9660d2b447725a1b76a8e87c
C5906 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\exit_second_29n.txt | fa24aaa6530b389e054f451ad4cf773be635b11542e28a39afff41df8a9d8e0d
C5907 | sha | T5\cl_mainline_coord_resume_20261226\takeover\diag_29n_capacity_raw.py | e4981b6ec563b3ed9f2c353433c731885c40b6e2057b04956c262c27e48dea67
C5908 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\diag_29n_capacity_raw.txt | fc19a53b42d7304bdf2a141444d234a0bf507d781c1873c1aad9acf8a0165dd2
```
