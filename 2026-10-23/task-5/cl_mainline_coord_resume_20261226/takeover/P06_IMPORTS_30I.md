# P06 两颗独立导入审核原文 [C7014][C7012]
Tier 1 - 仅统筹接续和工程核对，保留原件，原权限不变 [C7012][C7014]。
Action: none
台北 2026-12-30 12:49。沿第七版双技能、v4 核对纪律和本单相邻回执第零步，先核既有授权、原件和冲突。各人只办自己一项，沿原工作位置另存增量及首错。新程序先定验收，只验新增并留原证和有效回执。工程由统筹核批，科学口径及例外仍由负责人决定。[C7012][C7013][C7014][C7015]
06、07 分别对应原最低可用性判定 01_s06_f3、03_s07_f3。06 的 binding 为 77d34d9c2cc2cfdb3a743cb668ae68d94674f6d84582d0f589227908cf2a329b。07 的 binding 为 14bc76040a55cd83ae63ddf3df9c07062ea2da4911bcb10c7378643cc31fe57a。两个运行表分别按原规范取本颗 runtime，严禁替换使用。[C8652][C8672][C8751][C8754][C8756][C8757][C7014][C7012]
统筹在入场前完成逐颗导入清单审核。同意原表 imports.reviewed_before_entry 取真，范围 SOFTWARE_ONLY_NO_DATA。每颗按正式模块表二十一项和原生扩展二十一项分别核定。Python 取已准同构建锁，NumPy 取旧独立锁，h5py 取独立轮包。原口实载二十五项中所需二十项均核，另五项只保留实载身份。[C8678][C8679][C8680][C8385][C8546][C8518][C8519][C8756][C8757][C7014][C7012]
受托原稿的七件引用分列。此原文供导入位，另用部署审核与对照环境原件。首读历史仍作未独证，现场须按原口同进程核载入、九件映射及其他依赖。审核不授权实际读取、判定、评分或第二次使用。[C8698][C8699][C8689][C8653][C8654][C8743][C8744][C8757][C7014][C7012]

```claims
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C8652 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\BUNDLE_06G.in.json | 77d34d9c2cc2cfdb3a743cb668ae68d94674f6d84582d0f589227908cf2a329b
C8672 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\BUNDLE_07G.in.json | 14bc76040a55cd83ae63ddf3df9c07062ea2da4911bcb10c7378643cc31fe57a
C8751 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\RUNTIME_06H.json | a62befca57997724f086bdc4f1b7a81b7371d72eb2bc83f32386b0050a054be5
C8754 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\RUNTIME_07H.json | e6a959fdfa030c9b6d737366afd796f2751f86fcffe371ff107114602472feab
C8756 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\review_06_07_30i.py | e9faae22fff96b363aea9f4d86f3dc9fccefa70b82b991e98bb9a55344a199f3
C8757 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\review_06_07_30i.txt | 6a1f08c1f71fe3a148541ccf6728846e28ea99a9e52f4fb204d3792846e931ac
C8678 | sha | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5
C8679 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\PYTHON_30G.json | 8d1183d28bce486c1398ca959016365772be522c8c1fb213c641f0696c0bda1c
C8680 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\H5PY_F.in.json | 6d012b79fc6bb74c60c52881fc063f936092f3a5f5a2b51f9a6b68369f1b9700
C8385 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\official.whl | 8975273c2c5921c25700193b408e28d6bdd0111c37468b2d4e25dcec4cd1d84d
C8546 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\live_30g.txt | 94604dc68ddba02f959f3ffe3b326a01b9590652c21cd80189ac3031b60a23ce
C8518 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12887_10.4.42.241\stdout.txt | 3d8f4fd8bd0fbf9c00717d9dee924785c8eb1a8ceaddf1a45c30035b1724a287
C8519 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12887_10.4.42.241\meta.json | 9a032260d61408d8a1d8e8ff53c0b88d19b2a469b9d80d9b3a9c744ba958f7ed
C8698 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_706.py | 144c75b3705f23aa94f960a1d9f5a47299d448487756dca6da0c63970ef27592
C8699 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_707.py | af6dbe67d3032b3c59bcd442b4d2a6e124ce1a0ded620d2509150ac46f65c868
C8689 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 98686bebec8db5a9021b574f8f41ee0febf97ce30835bab79387a0e2d0064ac4
C8653 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_KEEP_G.md | b86897d4de40564b80b56dc8a5871d9455970d82935c2b0711806d84d5e5cb7f
C8654 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CLAIMS_HANDOFF_KEEP_G.txt | 533bb5d8c071ca746e9f3ed576f99740e094fdd6608a04ae07a630ebb8cbb93a
C8743 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_ENV_30H.md | dfb38553d458dfdad8e305a8d8e5793863bce57e0c7ed7e46cb3edfb8d8b776c
C8744 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CLAIMS_HANDOFF_ENV_30H.txt | ef92b7ff1649e69ddb1b85104a99c86828f00839a2751ba0a34a025e3086fda8
```
