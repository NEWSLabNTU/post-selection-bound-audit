# W06 首批备用入口软件安装 [C7014][C7750]
Tier 1 - 仅限普通软件 [C7012][C7750]。
Action: run
台北 2026-12-30 14:24 [C7750]。按原第七版两技能、核对纪律 v4 和相邻回执核第零步 [C7750]。原签前保管岗维持不可交付，使用岗亦确认本次两件不可用及无同等合法来源，据此按本人答复选用备用入口 [C7750]。此处只认本批不可用，不判文件存在与否 [C7750]。若有相反证据立即停 [C7750]。[C7012][C7013][C7014][C9098][C9099][C9101][C9040][C9041][C9038][C9178][C9183][C9132][C9133][C9134][C9135][C9179][C9180][C9181][C9182][C8715]
一、统筹准 Wayformer WOMD 原保管岗于本人交共用短口后一小时内一笔安装，核原件、当班有效身份、未撤回、无前次安装、无同号在途或冲突 [C7750]。在 T5 执行下列唯一命令 [C7750]。首句设备索引弃流，不占卡 [C7750]。[C9098][C9099][C9101][C9040][C9041][C9038][C9178][C9183][C9132][C9133][C9134][C9135][C9179][C9180][C9181][C9182][C8715]
```powershell
python -IB -X utf8 cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script cl1328_wf_origin/aux_wf_28k/step_30k/cold_only/install_only.sh --timeout 90
```
二、原账户原解释器及装载程序核齐，沿原 cold 一次新建七百权限根及 keeper、orders、once 三目录，独占写入 w06.pyz、seed_h.sh、batch_k.pyz，同次同步及回读，不改旧件 [C7750]。仅普通软件及安装行政回执 [C7750]。[C9098][C9099][C9101][C9040][C9041][C9038][C9178][C9183][C9132][C9133][C9134][C9135][C9179][C9180][C9181][C9182][C8715]
三、核同号元记录与原请求摘要、双退零、空错误和唯一 W06_K_CODE_READY 行 [C7750]。先还口报原号 [C7750]。不确定或失败保全原件即停，不重试 [C7750]。禁止取定位、订单、凭据、研究件、真值，禁止发业务、评分、启动常驻或另设检查 [C7750]。[C9098][C9099][C9101][C9040][C9041][C9038][C9178][C9183][C9132][C9133][C9134][C9135][C9179][C9180][C9181][C9182][C8715]
SUPERSEDED-OK ssh_log.py 仅此安装使用原共用程序，其他专版不用 [C7750]。[C8715]
```access
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/  # ssh_log.py:12,36-58 literal only [C7750][C8715]
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/  # ssh_log.py:12,36-58 literal only [C7750][C8715]
CHECK | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
CHECK | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30k\cold_only\install_only.sh
READ | pc | T5\cl1328_wf_origin\aux_wf_28k\step_30k\cold_only\install_only.sh
RUN | 241 | T5\cl1328_wf_origin\aux_wf_28k\step_30k\cold_only\install_only.sh
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log  # number directory names and this invocation only [C7750][C8715]
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log  # fresh numbered directory and append index.jsonl [C7750][C8715]
WRITE | 241 | /dev/null # 设备帮助或索引弃流 [C7750]
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python # 原解释器 [C7750]
READ | 241 | /home/thsxw
WRITE | 241 | /home/thsxw # 只新建以下任务根并同步 [C7750]
READ | 241 | /home/thsxw/WF_W06_30H
WRITE | 241 | /home/thsxw/WF_W06_30H # 仅新根、三子目录、三件原软件 [C7750]
```

```claims
C7750 | plan | W06_SOFTWARE_30L.P1-P3
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C9098 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30k\HANDOFF_W06_30K.md | aa8fff07b8b0414c84e9e734891a796bf7ca4cf9eea7fe97e652d9b817e817bf
C9099 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30k\CLAIMS_HANDOFF_W06_30K.txt | 20a98109b1bfe92aa69d126b3abc36231d11cc041bd1d21a537b2038c2be6af3
C9101 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30k\COMMAND_K.txt | c62c41dd76fb113074dafe261d60f35668b79b0af075bf62a5a0b08312081c61
C9040 | sha | T5\cl_mainline_coord_resume_20261226\takeover\W06_A24_SCOPE_30K.md | de6a79293f3f1634d5f86fba0830c895df00d1ebcc802978dd4d9b43c19b2286
C9041 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_W06_A24_SCOPE_30K.txt | a678119637d77796246dbcb543d766fb2cdc8c61f7ab816d9350a48ef04d8bb9
C9038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\OWNER_W06_AB_30K.json | f4d832f5750652c5aef8a55907a86e127f7196e9f43b97873a782c739eb111b5
C9178 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\ORIGINAL_DISPOSITION_30L.json | 741d3e6d16da1ea5775ca422aa2fab594bd6541142fbc14af599779c5ea2e361
C9183 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30k\cold_only\STATUS_ORIGINAL.txt | 73d1771818b670eb7ce9c64dda714695251f1cc4cadbd1be59cc305da64ea074
C9132 | exec | T5\cl1328_wf_origin\aux_wf_28k\step_30k\cold_only\install_only.sh | 11e269ae9c3bc05f7546464448e6c486cfeb55828440a068df9e798ff5e3cb3a
C9133 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30k\cold_only\INSTALL_AND_FLOW.txt | 4d2ae88796bc4b3cf482c5a4422b863c424f0d2a2b7f34284f4057b1a178aad5
C9134 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30k\cold_only\HANDOFF_COLD_K.md | 90d674b4fcb49adbf484cc8196cc7d43f0608844fb8f65a1609e7bb4d24f3175
C9135 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30k\cold_only\CLAIMS_HANDOFF_COLD_K.txt | 0e22b96dd7ebcc161ae77ab2d691bc9ab710f0d9504616803412ae69693bd126
C9179 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30k\boot_k.py | 89fe7038b7cb55cf1a814db2e2342f0a21cd79be00aca73f696c2416636da400
C9180 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30k\admission_k.py | 2dd3f9dcfc3a5838622bd1279ba579765d124b81021da1deefa40bfd5e17d0d0
C9181 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30k\holder_k.py | 5354162c05b156493c3890814f52fe708703b3e58ffffa5aef9d1e355315520b
C9182 | sha | T5\cl1328_wf_origin\aux_wf_28k\step_30k\batch_k.pyz | adc7648601e8397ac477683d4d6d7d02db82b69bfdb84462b528982dec00001c
C8715 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
```
