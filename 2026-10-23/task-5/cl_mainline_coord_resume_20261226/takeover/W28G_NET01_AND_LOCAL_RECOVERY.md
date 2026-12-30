# 28G　W28G-NET01 通信核验和本机接续准备 [C13][C830]

Tier 1 - 分清连接失败与业务拒收，保全首证。只核原通道，不发计算 [C830][C917][C922][C938]。
Action: read-only
台北 2026-12-28 15:36。第 07 版与 v4 沿用。原岗已报 W28G-01 外层 HOLD 并交还。统筹从占用时间和原口编号定位本次 12758，已核本机请求全文、双流、元记录和占用。原连接阶段超时，SSH 真退 255，标准输出空，无站端程序进入或研究回执。外层工具记录 1 分列，不把它当 SSH 退出。原单与原号停止，保留不重发。准科研（11）核同号四件本机原日志并补前提交接，不另探原业务 [C13][C27][C863][C889][C892][C917][C918][C922][C923][C924][C925][C926][C927][C928][C929][C934][C937][C938][C1800]。

一、另批原 241 岗科研（11）专用短口一次，仅核当前通信。第零步核本件、回执、原时段已还、原号停止，无在途、冲突或撤回后在本件填时起 30 分钟内办理。沿原账户本机默认获准环境，不提权。T5 以原解释器 python -IB -X utf8 加 [C863] 绝对路径、10.4.42.241 --cmd "nvidia-smi --help >/dev/null" --timeout 40。只用引号内这一句，不查文件、资源、作业、研究数据，不落站、不占卡。沿原包装器编号，核真实退码、原请求及双流和时点。无论成败即交还并报号，不再尝试。此件沿用已核先例的方式，不使用先例权限 [C13][C863][C935][C936][C938][C1800]。

二、并行批准同岗本机为恢复准备新接收器 receive_g_resume.py。限原目录另存，基于 [C892] 只换两个本机占用与收件叶名为 claimed_g_resume.json、admin_g_resume.json，业务根、W28G-01 站端原文、调用方式和条件全保留。先存单处变化比对及复用原模拟双流的本机计划，核同一行政解析、独占及拒重复，禁止调真实收件或站端程序。旧合成、旧占用和旧件不动。单独报候选和依据。即使短口未通仍可完成本机准备。实发另候统筹确认原通信恢复及确切新令，无恢复信号不发。保留扫描和原证。只报行政，不传研究值或研究指纹 [C13][C889][C892][C893][C904][C906][C922][C938][C1800]。
SUPERSEDED-OK ssh_log.py 原口不改，只做独立连通核实 [C863]。

```access
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/ # ssh_log.py L11-12 guard constant only, L40-59 local logs [C863]
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/ # ssh_log.py L11-12 guard constant only, L40-59 local logs [C863]
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
WRITE | pc | T5\cl1329_keyan11\four_tables_28g\records # 本机核对、扫描与行政回执
```

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C830 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_28g.json | 31b63d4daaf216aafe7df69118657959d90471c9d0065d87b90d058cd17f0324
C863 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C889 | sha | T5\cl1329_keyan11\four_tables_28g\request28g_wf.sh | ed624d5a3ee9d2f41eeb8ca81381bb455e0c2779811f2c5d72648e955a71f13f
C892 | sha | T5\cl1329_keyan11\four_tables_28g\receive_g_wf.py | 7751cfdddcf987722d6fc65337698d58c2abdeba03036823f3cf27c3b65cd695
C893 | sha | T5\cl1329_keyan11\four_tables_28g\check_g_wf.py | 6c9b3a07546f7621b553c7aab2a842404e36b1e57fead22af651be65f66f2f3f
C904 | sha | T5\cl1329_keyan11\four_tables_28g\PLAN_G_WF_HEADER.md | 4f8cd5bd3c3ac06fa6b2d2a4d5a2318d22b7f83b1b8a8275fbd93f3a2249af02
C906 | sha | T5\cl1329_keyan11\four_tables_28g\records\check_g_wf.txt | a04c1aabe71009f1fcf04457b2d609685da78525f3edac66cbcd1106a95e9e24
C917 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RUN_WOMD_THREE_ORIGINAL_28G_r3.md | 9356a023383a3d2b392ca0d15c7e33335fb79ef1be700d4b80e016d02f24a94c
C918 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RUN_WOMD_THREE_ORIGINAL_28G_r3.txt | 8ec235829a69233cd5dcb844dec01ee3397200b55b3b017622fa096e3cefc8e4
C922 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DEFAULT_PERMISSION_W28G_01.md | 024996ca118b17039dec51bc6855ffb7982081a48c795ba84985557a7cee00db
C923 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DEFAULT_PERMISSION_W28G_01.txt | 79df2a0dac8de16b1a5e505a249b2399dcf480a3b03d14157b021bc376616fc7
C924 | sha | T5\cl1329_keyan11\four_tables_28g\records\default_zero_g.txt | bceece8b3be8987f431115af7fdfdb62824a4e94620685a56030ad9aa575ce2e
C925 | sha | T5\cl1329_keyan11\four_tables_28g\records\claimed_g.json | f8091c79c9f79dd052dbd21103e660b062b08124744cf15d06f80535c8a2268e
C926 | sha | T5\cl1329_keyan11\four_tables_28g\records\ordinary_once_g.json | 67759cb9ebfdffa0dea0af5d4a7dcc674149278696a8dd84b718ad36befda6fe
C927 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12758_10.4.42.241\meta.json | 370a907cf84e21b12ac8c57f5225f08daa6ca2a29c5ba6b439c660c35b9dea27
C928 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12758_10.4.42.241\request.txt | 6f62a00953064ffa9feb3e610a2752019f66b2640620b4182f60009265073922
C929 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12758_10.4.42.241\stdout.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C934 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12758_10.4.42.241\stderr.txt | bb0345f43f523ffc668f9895a4a7b01889896089719131337b4828be10c7a9f8
C935 | sha | T5\cl_mainline_coord_resume_20261226\takeover\VERIFY_241_TRANSPORT_ONLY_20261228.md | f7d8e39288a6b455694c775909bdac09328a63952b8827577c95b094128af15d
C936 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_VERIFY_241_TRANSPORT_ONLY_20261228.txt | 392b6dcec43ca80de03baf919c18e51267822256865c4e0c83df1cea0e0aa556
C937 | sha | T5\cl_mainline_coord_resume_20261226\takeover\check_w28g01_transport.py | 71cc90301d7bd2d12945aa1f54995fd754e4d0e868a11fb2337e35bc59e1dda2
C938 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_w28g01_transport.txt | 5295366c62413ae9873630cc11f47a80cdffd270be9b0bfe903f08a8b3ad5881
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
