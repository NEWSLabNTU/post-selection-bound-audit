# A24 AutoBot 原保管岗软件独占安装 [C7014][C7750]
Tier 1 - 纯软件和本次行政落点 [C7012][C7750]。
Action: run
台北 2026-12-30 14:11 [C7750]。依第七版双技能、纪律 v4 和相邻回执办第零步，核身份、实际版本、原令未撤、无重复无矛盾 [C7750]。统筹只准 CL436 原执行保管岗自交还共用短口给该岗起一小时内一次，原在途业务不打断 [C7750]。[C7012][C7013][C7014][C9040][C9041][C9038][C8800][C8801][C9087][C9095][C9094][C8621][C9096][C9097][C8715]
一、在 T5 执行如下原命令，首句显卡帮助弃流，禁卡计算 [C7750]。仅原脚本与普通软件走原共用审计口 [C7750]。[C9040][C9041][C9038][C8800][C8801][C9087][C9095][C9094][C8621][C9096][C9097][C8715]
```powershell
$dir = 'cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/step_30g/a24_live'
python -IB cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script "$dir/install_ab_a24_30g_241.sh" --timeout 90
```
二、核受托账号、原机与解释器，只读原父目录身份及两个新目标占用 [C7750]。限 A24-AB-30G-01 原安装请求，两个目录均须独占创建，按绑定包置二十三件纯软件及管理和核验两件，回读和写安装记录 [C7750]。失败保留原件和残件停报，不重投 [C7750]。[C9040][C9041][C9038][C8800][C8801][C9087][C9095][C9094][C8621][C9096][C9097][C8715]
三、原岗核同号请求、实际元记录、双流、双退、空错误与唯一成功行，先报归槽 [C7750]。本令不准写业务授权、开输入、接标签、评分或另调程序 [C7750]。原包读取次数不动 [C7750]。[C9040][C9041][C9038][C8800][C8801][C9087][C9095][C9094][C8621][C9096][C9097][C8715]
SUPERSEDED-OK ssh_log.py 仅用原共用审计程序，其他专版不用于本单 [C7750]。[C8715]
```access
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/  # ssh_log.py:12,36-58 literal only [C7750][C8715]
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/  # ssh_log.py:12,36-58 literal only [C7750][C8715]
CHECK | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
CHECK | pc | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\step_p\issue\step_q\step_q4\step_q5\step_q7\step_30g\a24_live\install_ab_a24_30g_241.sh
READ | pc | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\step_p\issue\step_q\step_q4\step_q5\step_q7\step_30g\a24_live\install_ab_a24_30g_241.sh
RUN | 241 | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\step_p\issue\step_q\step_q4\step_q5\step_q7\step_30g\a24_live\install_ab_a24_30g_241.sh
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log  # number directory names and this invocation only [C7750][C8715]
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log  # fresh numbered directory and append index.jsonl [C7750][C8715]
WRITE | 241 | /dev/null # 设备帮助或索引弃流 [C7750]
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python # 原解释器 [C7750]
READ | 241 | /home/thsxw/cl436_womd_reader
WRITE | 241 | /home/thsxw/cl436_womd_reader # 仅新建以下二目录 [C7750]
READ | 241 | /home/thsxw/cl436_womd_reader/a24_ab_direct_30g
WRITE | 241 | /home/thsxw/cl436_womd_reader/a24_ab_direct_30g # 仅绑定软件和安装回执 [C7750]
READ | 241 | /home/thsxw/cl436_womd_reader/a24_ab_direct_30g_admin
WRITE | 241 | /home/thsxw/cl436_womd_reader/a24_ab_direct_30g_admin # 仅绑定软件和安装回执 [C7750]
```

```claims
C7750 | plan | A24_AB_STAGE_30L.P1-P3
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C9040 | sha | T5\cl_mainline_coord_resume_20261226\takeover\W06_A24_SCOPE_30K.md | de6a79293f3f1634d5f86fba0830c895df00d1ebcc802978dd4d9b43c19b2286
C9041 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_W06_A24_SCOPE_30K.txt | a678119637d77796246dbcb543d766fb2cdc8c61f7ab816d9350a48ef04d8bb9
C9038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\OWNER_W06_AB_30K.json | f4d832f5750652c5aef8a55907a86e127f7196e9f43b97873a782c739eb111b5
C8800 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\step_p\issue\step_q\step_q4\step_q5\step_q7\step_30g\a24_live\HANDOFF_AB_A24_ROOTS_241_r2.md | 49021091a05d290fd6014620166488f78410745cc088c0c3b058205c4973ba85
C8801 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\step_p\issue\step_q\step_q4\step_q5\step_q7\step_30g\a24_live\CLAIMS_HANDOFF_AB_A24_ROOTS_241_r2.txt | deb3155462196b119d799ec722179080ff9e8e4fc77b917e32437ca7dc37ef8e
C9087 | exec | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\step_p\issue\step_q\step_q4\step_q5\step_q7\step_30g\a24_live\install_ab_a24_30g_241.sh | 14f1156a511491c9c932bc07d750638cc8b465de15c3560a4ba4155e45c22dc2
C9095 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\step_p\issue\step_q\step_q4\step_q5\step_q7\step_30g\a24_live\hold_ab_a24_241.py | abf6c70657a47b45ebd23f0a5a518971cc9981505fa75e28b1405eba0e6676d0
C9094 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\step_p\issue\step_q\step_q4\step_q5\step_q7\step_30g\a24_live\roots_ab_a24_241.py | 4c4842f32c4a05700ea97f9423f642fd11096c3f56f95e498ef2363f5febe9d5
C8621 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\step_p\issue\step_q\step_q4\step_q5\step_q7\step_30g\a24_live\A24_AB_30G_STAGE.zip | 1fb4bae94ef4f90bbe344d5d5fb6472f2310031f4eb52a418fb5c46f39e4cc25
C9096 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\step_p\issue\step_q\step_q4\step_q5\step_q7\step_30g\a24_live\records\install_build_241.stdout.txt | 1de9d20d31a3e4f3b7769f9bd70fe5ba5c33c826acbd5d5912eaecd49ec75e3a
C9097 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\step_p\issue\step_q\step_q4\step_q5\step_q7\step_30g\a24_live\records\install_syntax_241.stdout.txt | 8532ceaf2d02e35cbad98dc23431bda905b1dec5cd25ca5e57fe57803f1c51f1
C8715 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
```
