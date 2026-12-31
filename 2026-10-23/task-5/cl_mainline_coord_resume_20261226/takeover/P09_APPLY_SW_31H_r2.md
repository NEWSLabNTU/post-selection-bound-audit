# P09 无标签套用软件安装 [C7750][C7014]
Tier 1 - 单一新增软件目录 [C7750][C7012]。
Action: run
台北 2026-12-31 14:59:02 [C7750]。首稿缺上级路径不写说明，保留未发，只取本修订 [C7750]。统筹核发 P09_APPLY_SW_31H 给原 142 主机岗，沿第七版两技能和纪律 v4 核本令、相邻回执、同号未办及无撤回，交出原 241 普通共用口后六十分钟内限一次，真退交还 [C7750][C7012][C7013]。
1. 仅准在 T5 用下列命令，共用口只留软件和安装行政回执，首句显卡帮助弃流 [C7750][C7189][C9843]。
```powershell
python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script "D:\Codex\2026-10-23\task-5\cl1331_wf_nuplan_142\primary_29a\cg_apply_31g\install71_31g\install_apply31g.sh" --timeout 600
```
2. 原账户和目录身份、原五件与增量包核齐，只在原根下排他创建 apply_cg_31g，四件写入读回共 34806 字节，计原增量占盘和五个节点 [C7750][C9843][C9844]。
3. 原请求、两退均零、错误流空、一行 P09_APPLY31G_SOFTWARE_ONLY 与四件身份、长度和摘要核齐才收，异常停报 [C7750][C9843][C9844]。仅接已定两臂软件，不动旧件、不建业务目录、不取模型、不读研究输入或标签、不发业务、不作拟合或评分 [C7750][C9845]。
SUPERSEDED-OK ssh_log.py 只用共用普通实例，常量路径不作访问 [C7750][C7189]。

```access
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/  # 原程序常量不打开 [C7750][C7189]
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/  # 原程序常量不打开 [C7750][C7189]
CHECK | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
READ | 241 | /home/thsxw
NOWRITE | 241 | /home/thsxw  # install_apply31g.sh:18-27 identity only, lines 63-83 write inside new apply_cg_31g [C7750][C9843]
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python  # 原程序常量不打开 [C7750][C7189]
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10  # 原程序常量不打开 [C7750][C7189]
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages  # 原程序常量不打开 [C7750][C7189]
WRITE | 241 | /dev/null
CHECK | pc | T5\cl1331_wf_nuplan_142\primary_29a\cg_apply_31g\install71_31g\install_apply31g.sh
CHECK | pc | T5\cl1331_wf_nuplan_142\primary_29a\cg_apply_31g\install71_31g\INSTALL71_CG_31G.json
CHECK | pc | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md
RUN | 241 | T5\cl1331_wf_nuplan_142\primary_29a\cg_apply_31g\install71_31g\install_apply31g.sh
READ | 241 | /home/thsxw/wf_nuplan_7b_241_a01
READ | 241 | /home/thsxw/wf_nuplan_7b_241_a01/COLD.tsv
READ | 241 | /home/thsxw/wf_nuplan_7b_241_a01/code/actions.py
READ | 241 | /home/thsxw/wf_nuplan_7b_241_a01/code/apply_session.py
READ | 241 | /home/thsxw/wf_nuplan_7b_241_a01/code/bridge.py
READ | 241 | /home/thsxw/wf_nuplan_7b_241_a01/code/phase.py
READ | 241 | /home/thsxw/wf_nuplan_7b_241_a01/apply_cg_31g
WRITE | 241 | /home/thsxw/wf_nuplan_7b_241_a01/apply_cg_31g  # mkdir and four new files only [C7750][C9843]
```

```claims
C7750 | plan | P09-31H.P1-P3
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7189 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C9843 | exec | T5\cl1331_wf_nuplan_142\primary_29a\cg_apply_31g\install71_31g\install_apply31g.sh | 0f0aff1e37c29b5356bdc3e9e951046504a0c2b70b93b729f9761da5284fb10d
C9844 | sha | T5\cl1331_wf_nuplan_142\primary_29a\cg_apply_31g\install71_31g\INSTALL71_CG_31G.json | 109dbfb6c05d1faa462d6547a673dd5e55429ff47723507f06b6f54b9e17493f
C9845 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md | 7c1efebb95ec9503dbd27361239b4e627767bf415f0ab4fe3bc8916d5d66f861
```
