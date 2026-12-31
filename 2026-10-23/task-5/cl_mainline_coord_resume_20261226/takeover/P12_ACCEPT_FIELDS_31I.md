# 首两格实读前的拟用程序缺项 [C7300][C7361]
Tier 1 - 仅自造轴和模拟量 [C7300]。
Action: run
台北 2026-12-31 16:30:13，按负责人目标机要求和已签方法，接 29J 原单，科研十一原岗沿第七版双技能及纪律 v4 与本单相邻回执，交普通口后一小时内受理一次；原口无冲突、无在途方发 [C7300][C7012][C7013][C7014][C7351][C7361]。
1. 从 T5 使用原包装器执行下行，普通源码包按原目录排他落位，禁卡，首句只限帮助弃流 [C7300][C7189][C7106]。仅准本次自造，禁真实来源、账本、标签、封存、保护件或他项输入，禁本机演练 [C7300][C7361]。
```powershell
python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script "D:\Codex\2026-10-23\task-5\cl_mainline_coord_resume_20261226\takeover\REQUEST_241_FIELDS_31I.sh" --timeout 21600
```
2. 用 241 原解释器、原拟用程序，Wayformer 与 AutoBot 分别占核 8 和 9 低优先级并行，限原性质 16、18 及 F−V 界与直接依赖；未覆盖的性质不作通过 [C7300][C7106][C7360][C7362][C7363][C7364][C7354][C7357]。
3. 只回退出、原合成符合性、原有缺项和真实首错。各格独立核收，异常保留，不原样重发，原岗值守实退归还 [C7300][C7106][C7360]。
SUPERSEDED-OK ssh_log.py 仅用原口、常量不执行 [C7300][C7189]。

```access
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/  # [C7189] ssh_log.py:12,36-58 literals only [C7189][C7301]
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/  # [C7189] ssh_log.py:12,36-58 literals only [C7189][C7301]
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python  # account metadata only or discard [C7106][C7300]
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10  # account metadata only or discard [C7106][C7300]
RUN | 241 | T5\cl_mainline_coord_resume_20261226\takeover\REQUEST_241_FIELDS_31I.sh
WRITE | 241 | /dev/null  # help only [C7300][C7106]
READ | 241 | /home/thsxw/womd_synth_31i
WRITE | 241 | /home/thsxw/womd_synth_31i  # new software only [C7300][C7106]
```

```claims
C7300 | plan | P12-31I.P1-P3
C7301 | plan | LOG.P1-local-only
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7351 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_native_31h.json | a6e68c83e6060ef7cd0d421f7d66019d75fea2ff45d37e7a52119f05093364ca
C7189 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C7354 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\13032_10.4.42.241\stdout.txt | dd400f209db93cac3dbb61fd0e14b6843cb4109ec79c9ef1e0119f595e308913
C7357 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\13034_10.4.42.241\stdout.txt | c518a178a5323f58cdede907190feed6a2ae6d6112c9b7372de230497fe4c742
C7106 | exec | T5\cl_mainline_coord_resume_20261226\takeover\REQUEST_241_FIELDS_31I.sh | 3fd48a7cd727539d2df06850756674ae53e397b871c8e455bcccc716faf4bd07
C7360 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\verify_fields_j.py | 338ca3e9876ecae67ee6d017c644aeaa415c7f41f5566cacfd9fde69a41ebb49
C7361 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_PER_CELL_29J_r3.md | 4304ce4fb78103de7761f95b12bdb7ac6ffa235e7bf4ca9e02f3777006562bfd
C7362 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C7363 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C7364 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md | 5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9
```
