# MTR nuPlan 07 开发集　118 两种装批跨卡核对执行单 [C13][C2400][C2402]

Tier 2 - 身份错配会把不同样本判成跨卡一致。保留原件和不通过项，原号不能重送，失联先停报。要求开发核对全程原岗前台监督 [C13][C1800][C2402]。
Action: release run118.py
台北 2026-12-27 23:41。工程、排期和验收由统筹代批。按研究规范第 07 版及核对纪律 v4。负责人同意两项无标签工作。本单的授权限于 118 原岗的 07 项，严禁用此件启动另一项 [C13][C2402]。前次两处准备停点依各自更正件处理，原拒和旧件保留 [C13][C27][C1800][C2400][C2401][C2402][C2420][C2421][C2453][C2454][C2485][C2486]。

## 复核和范围 [C2444][C2445][C2500][C2501]

1. 只用第 07 颗自己的 40 轮权重和固定 32 窗，每种 18832 个动作。沿原 GPU1 正式和证书已成作业作为各自基准，身份来自第 109、112 行。原机上各先核对应作业、结果、头、索引、权重说明和源码。只缺 GPU0，正式批 128 两工，证书批 1 八工。核身份、动作键序及输入，原比较与逐字节检查同次使用，两种均合格才认本次固定样本相同。不摸留出，不接标签或真值，不做评分、拷账、生产、其他实验和新豁免 [C2402][C2413][C2414][C2422][C2423][C2424][C2425][C2426][C2428][C2434][C2435][C2442][C2443][C2444][C2445][C2475][C2487][C2488][C2489]。
2. 统筹已从两件确切请求独立读出并逐字核七件、任务差异、增量与原装批。保留原两个作业文件和分别验证它们的清单，传输表示不改实际正文。两种本机合成均抓出错颗、错键、微米差与正负零，模拟恰足放行、少一或卡号错拒。只证合成。原岗先核本单、回执、出处、当班、同名未用、无其他人在办或冲突、无撤回、原请求及收件路径。按原合成方案，无须重复跑。此前本机工具未通过之处以已澄清项为限，其他异常先停报 [C1800][C2475][C2476][C2477][C2478][C2479][C2480][C2481][C2491][C2492][C2493][C2494][C2495][C2496][C2497][C2498][C2499][C2500][C2501][C2502][C2503][C2504][C2505]。

## 本时段两笔前台串行，各至多一次 [C2042][C2043][C2048][C2505]

在 T5 用 python -IB -X utf8 调用原 [C2042]，脚本和请求参数均用绝对路径。原端只用 [C2043] 的 118 和原 [C2048] 核主机。禁止另探、改脚本、拆分、换口、重发、操作任何原有进程。只授权以下两笔及原程序的正常子进程，原岗保持值守。未获本单明确交班不执行。交班后立即办理。若同号已占或状态不明不续发 [C13][C1800][C2402][C2042][C2043][C2048]。

- 第一笔参数依次为 [C2491]、k407_118_F01.txt、--timeout 7200。原岗本机核收到同号真实成功退出、满足下述全部条件、无新冲突或撤回，随即续第二笔，无须等额外确认。第一笔任何失败即停报，保留第二笔未发 [C2491][C2492][C2493][C2505][C1800]。
- 第二笔参数依次为 [C2494]、k407_118_C01.txt、--timeout 7200。终态原证回传后交还本单。两笔分别独占各自指定记录 [C2042][C2505]。按台北实际时间记起止，不作时长承诺 [C2476][C2477][C2494][C2505][C1800]。
- 现场按各自实测可用显存和此项增量，GPU0 正式 13312 MiB，证书 6949 MiB，足量即共卡，无须空卡、低利用率或 GPU1 空闲。沿原两卷门槛 40000000000 和 500000000000 字节，不重复扣已占用量。禁止扩到生产版或另调卡。原监督核同卡型号、编号及 UUID 后才启工作进程 [C2191][C2192][C2193][C2428][C2478][C2477][C2492][C2501]。

## 实际访问、核收与退场 [C2475][C2478][C2491][C2494]

原程序按自身设计只准本号读原依赖、环境、代码、模型和配置、无标签开发窗清单及选中输入、两笔 GPU1 基准核对所需件与本号产物。分配范围限于本号新根、ctl、spool 和检查输出及原依赖必要的本任务临时与缓存。已有控制、旧批同名、旧输出或旧暂存即停，不接旧作业。只准本号新分片的临时写入转正和原写入器在相同字节下的短暂等待与读回。访问表中 READ 与 NOWRITE 另列旧配置中出现的路径，供逐字比对配置引用、标注禁写范围，未由本次原运行分支点名的旧训练样例、挂载根、已封件和其他任务不得据此打开或遍历 [C2475][C2478][C2479][C2487][C2488][C2489][C2490][C2491][C2492][C2493][C2494]。

每笔核原请求 SHA、PC 起讫、合流原件、请求包、基准和空间、SUPERVISE_EXIT、PACKING、END_K407、SSH_EXIT 及包装退出。同一请求和本颗原锚，全部退出码 0，工数与退出全符，窗口与动作齐，comparable、original_holds、byte_all、eligible 均真，数值及字节两计数和五项字节计数均为 18832。保留各自头和索引、结果、比较及回执身份。这里只收行政计数和身份，不取分片、不另接站。不从单一退出码或数值相等推定通过。任何问题保留首证停报。各笔及时报状态，随后交正式文证和相邻回执、前提及扫描，合并结论只限本次核对，不作分卡生产令 [C1800][C2042][C2426][C2434][C2475][C2478][C2502][C2504]。

SUPERSEDED-OK run118.py 原口第 42 行，绑定本次原命令 [C2042]。
SUPERSEDED-OK transport.py 限原包装器第 42 行调用的 ssh 函数 [C2042][C2043]。
SUPERSEDED-OK K407_F01.json 文件为作业，另件为核它的清单 [C2492][C2493][C2501]。
SUPERSEDED-OK K407_C01.json 文件为作业，另件为核它的清单 [C2477][C2476][C2501]。

首稿因访问表注释缺同行引用，且六处权限界限被识别成验收期望，原拒保留。此件重述操作范围并补出处，原两笔、检查条件、拒绝路径与权限不变 [C2506][C1800][C2042][C2491][C2494]。

```access
READ | pc | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py
READ | pc | T5\cl820_labdrive_loader\exec\transport.py
READ | pc | T5\cl776_server118_survey\exec\records\known_hosts_118_ed25519
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\
READ | pc | T5\cl1332_mtr_nuplan_118
READ | pc | T5\cl829_mtr_formal_training_entry\exec
WRITE | pc | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc03\
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\k407_118_F01.txt
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\k407_118_C01.txt
WRITE | pc | T5\cl1332_mtr_nuplan_118\run_k407_118_pc01
RUN | pc | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py
RUN | 118 | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc02\requests07\K407_F01.sh
RUN | 118 | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc03\requests07\K407_C01.sh
RUN | 118 | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc02\k407.py
RUN | 118 | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc02\requests07\ledger_4090_s07_g0.py
RUN | 118 | T5\cl1332_mtr_nuplan_118\exec\s08_seed\tools\judge_k4.py
RUN | 118 | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\compare_ledgers.py
RUN | 118 | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\formal_model_118.py
READ | 118 | /home/thsxw/mtr_eval_118_20261212/prod_r1/ctl/gpu1_cert_off_s07
READ | 118 | /home/thsxw/mtr_formal_118/smoke_v1/entry
READ | 118 | /home/thsxw/mtr_eval_118_20261212/prod_r1/payload/EVAL_07_118_GPU1.json
READ | 118 | /home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/windows
READ | 118 | /home/thsxw/mtr_eval_118_20261212/payload/WEIGHTS_07_E40.json
READ | 118 | /home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_cert_off_s07
READ | 118 | /home/thsxw/mtr_eval_118_20261212/tree/label_free_entry/throughput
READ | 118 | /home/thsxw/mtr_eval_118_20261212/prod_r1/spool/gpu1_cert_off_s07
READ | 118 | /home/thsxw/mtr_eval_118_20261212/tools
READ | 118 | /home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/WINDOWS.jsonl
READ | 118 | /home/thsxw/cl820/cl823/venv/lib/python3.10/site-packages/lightning_fabric/__init__.py
READ | 118 | /home/thsxw/cl820/venv/lib/python3.10/site-packages/metadrive/__init__.py
READ | 118 | /home/thsxw/cl820/venv/lib/python3.10/site-packages/scenarionet/__init__.py
READ | 118 | /home/thsxw/labdrive_home/cl820_sample1024
READ | 118 | /home/thsxw/mtr_formal_118/smoke_v1/input/membership.jsonl
READ | 118 | /home/thsxw/mtr_formal_118/smoke_v1/input/root_record.json
READ | 118 | /home/thsxw/cl820/cl823/venv/bin/python
READ | 118 | /home/thsxw/cl820/cl823/src/unitraj/configs/method/MTR.yaml
READ | 118 | /home/thsxw/mtr_formal_118/smoke_v1/runs/cl829-reference-smoke-b
READ | 118 | /home/thsxw/mtr_formal_118/smoke_v1/input/indices.json
READ | 118 | /home/thsxw/cl820/cl823/venv/lib/python3.10/site-packages
READ | 118 | /home/thsxw/cl820/cl823/src
READ | 118 | /home/thsxw/cl820/cl823/src/unitraj/configs/config.yaml
READ | 118 | /home/thsxw/mtr_formal_118/smoke_v1
READ | 118 | /home/thsxw/mtr_eval_118_20261212/payload/nuplan_intention_points.pkl
READ | 118 | /home/thsxw/cl820/venv/lib/python3.10/site-packages
READ | 118 | /home/thsxw/labdrive_home
READ | 118 | /home/thsxw/mtr_formal_118/smoke_v1/control/reference_mount_b.json
READ | 118 | /home/thsxw/mtr_formal_118/smoke_v1/input/ordered.jsonl
READ | 118 | /home/thsxw/mtr_formal_118/smoke_v1/control/reference_smoke_registration.json
READ | 118 | /home/thsxw/labdrive_home/mtr_formal/reference_smoke_b
READ | 118 | /home/thsxw/mtr_eval_118_20261212/prod_r1
READ | 118 | /home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_formal_off_s07
READ | 118 | /home/thsxw/mtr_eval_118_20261212/payload/A1_DERIVED_FROM_06_SEED07.json
READ | 118 | /home/thsxw/mtr_eval_118_20261212/tree/label_free_entry/work/editor.py
READ | 118 | /home/thsxw/labdrive_home/mtr_formal/nuplan/20261007/epoch=040-b15404687ffde446a.ckpt.replica
WRITE | 118 | /home/thsxw/mtr_eval_118_20261212/prod_r1/K407_F01
WRITE | 118 | /home/thsxw/mtr_eval_118_20261212/prod_r1/K407_C01
WRITE | 118 | /home/thsxw/mtr_eval_118_20261212/prod_r1/ctl/gpu0_formal_off_s07
WRITE | 118 | /home/thsxw/mtr_eval_118_20261212/prod_r1/ctl/gpu0_cert_off_s07
WRITE | 118 | /home/thsxw/mtr_eval_118_20261212/prod_r1/spool/gpu0_formal_off_s07
WRITE | 118 | /home/thsxw/mtr_eval_118_20261212/prod_r1/spool/gpu0_cert_off_s07
WRITE | 118 | /home/thsxw/mtr_eval_118_20261212/cache
WRITE | 118 | /home/thsxw/mtr_eval_118_20261212/home
WRITE | 118 | /home/thsxw/mtr_eval_118_20261212/tmp
WRITE | 118 | /home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu0_formal_off_s07
WRITE | 118 | /home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu0_cert_off_s07
NOWRITE | 118 | /home/thsxw/mtr_eval_118_20261212/prod_r1/ctl/gpu1_cert_off_s07 # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/mtr_formal_118/smoke_v1/entry # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/mtr_eval_118_20261212/prod_r1/payload/EVAL_07_118_GPU1.json # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/windows # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/mtr_eval_118_20261212/payload/WEIGHTS_07_E40.json # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_cert_off_s07 # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/mtr_eval_118_20261212/tree/label_free_entry/throughput # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/mtr_eval_118_20261212/prod_r1/spool/gpu1_cert_off_s07 # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/mtr_eval_118_20261212/tools # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/WINDOWS.jsonl # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/cl820/cl823/venv/lib/python3.10/site-packages/lightning_fabric/__init__.py # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/cl820/venv/lib/python3.10/site-packages/metadrive/__init__.py # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/cl820/venv/lib/python3.10/site-packages/scenarionet/__init__.py # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/labdrive_home/cl820_sample1024 # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/mtr_formal_118/smoke_v1/input/membership.jsonl # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/mtr_formal_118/smoke_v1/input/root_record.json # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/cl820/cl823/venv/bin/python # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/cl820/cl823/src/unitraj/configs/method/MTR.yaml # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/mtr_formal_118/smoke_v1/runs/cl829-reference-smoke-b # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/mtr_formal_118/smoke_v1/input/indices.json # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/cl820/cl823/venv/lib/python3.10/site-packages # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/cl820/cl823/src # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/cl820/cl823/src/unitraj/configs/config.yaml # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/mtr_formal_118/smoke_v1 # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/mtr_eval_118_20261212/payload/nuplan_intention_points.pkl # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/cl820/venv/lib/python3.10/site-packages # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/labdrive_home # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/mtr_formal_118/smoke_v1/control/reference_mount_b.json # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/mtr_formal_118/smoke_v1/input/ordered.jsonl # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/mtr_formal_118/smoke_v1/control/reference_smoke_registration.json # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/labdrive_home/mtr_formal/reference_smoke_b # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/mtr_eval_118_20261212/prod_r1 # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_formal_off_s07 # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/mtr_eval_118_20261212/payload/A1_DERIVED_FROM_06_SEED07.json # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/mtr_eval_118_20261212/tree/label_free_entry/work/editor.py # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
NOWRITE | 118 | /home/thsxw/labdrive_home/mtr_formal/nuplan/20261007/epoch=040-b15404687ffde446a.ckpt.replica # K407_C01.sh:1507 k407.py:154-197 ledger_4090_s07_g0.py:183-214,336-421 [C2494][C2475][C2478]
```

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2042 | exec | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py | 93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6
C2043 | exec | T5\cl820_labdrive_loader\exec\transport.py | 4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3
C2048 | sha | T5\cl776_server118_survey\exec\records\known_hosts_118_ed25519 | af585a1cdaf3b98cfc8cd2eba35fdcb27fd9161725763d5a09834f2ec3426ddb
C2191 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_vram27.json | 347c01cb5b278549abc4bcb532bde2b871c06510007b59b7269a71d7e97d10bd
C2192 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOURCE_RULE_VRAM_20261227.md | e87c9f384685e6c5726134c8d26045d51f2b19fb915a09e065db61658762c620
C2193 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOURCE_RULE_VRAM_20261227.txt | 7b14c36ca3dd3a808afb270eceb017f18a38d692d038d0c731b75096c66f512e
C2400 | sha | T5\cl_mainline_second_use_20261226\NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.md | 329dceab3340a7a3b285ff2b3b125e73f320325ab9f5b7e4308f23b8b7b47595
C2401 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.txt | 89bc7d5c3f6f40458413b6b58d0ba1ebb0957a3f22bb7b50dbe715bbe92e3d96
C2402 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_two118_27.json | eb5e4193b3e2fcdad1c4c26efe71e26eb3e5f79c293198e47906a192386b2bc1
C2413 | sha | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN07_LEDGERS_118_20261224_r2.md | 5072027865c0d9db633a54d9e28a41c7666e60ac113148dc33ebc798af8cbd14
C2414 | sha | T5\cl1332_mtr_nuplan_118\exec\CLAIMS_REPORT_MTR_NUPLAN07_LEDGERS_118_20261224_r2.txt | 538970b31abe55dd58ab5c8461a279bc3e2f68ec9ccd59e43abfe3ecf80f47b7
C2420 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PREP_NUPLAN_118_K407_CHECK08_20261227.md | de77e515a93a8f560cc603f5ff7dfccb8b9eff71b558d0a28cb3ea4c8151f900
C2421 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PREP_NUPLAN_118_K407_CHECK08_20261227.txt | b7c87f8fc77e382976f8a15e0d9efb3ff7930205ae6342a56809f02b7edb9446
C2422 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\resource07\ledger_4090_s07_pc.py | 9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79
C2423 | sha | T5\cl1332_mtr_nuplan_118\jobs_w2\gpu1_formal_off_s07.json | 3a2b80f1a2a025908b222d937fbf3966d8acfa70aaf8cdc53367c6bdd1abe51f
C2424 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\jobs\checks_gpu1_s07\gpu1_cert_off_s07.json | 25e295fc43458347431c3b67a74c24a7a7baa26deee12978760303f16c2da276
C2425 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\payload\EVAL_07_118_GPU1.json | 48863c3405bfa6a95b3406439d4122aa87b2d1d98ecc82e65ac855fec31672c2
C2426 | exec | T5\cl1332_mtr_nuplan_118\exec\s08_seed\tools\judge_k4.py | 87bacccb81a75feab38d727ad2a9dc3960564b38c62d6b086296f3d9c30ba7d0
C2428 | sha | T5\cl1332_mtr_nuplan_118\exec\kit08\make_seed_r5.py | 05559cb63eed9fb20eed5110f03339410526660e38d63336ed1fe27cf2665299
C2434 | exec | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\compare_ledgers.py | 8d20eafa65ae0f46eaa4f262df420dcb50429e61ab47493ac48dcec598538a0d
C2435 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_checks_wait_02.txt | 465943cd853a0abc591c2ec62ed077480ef16294d7e3c38bc496dd6fb895e89a
C2442 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\jobs\gpu0_formal_off_s08.json | d46f200ae733bb7f417d01bf66bcedc2695c55adb113ec6522b037ccfb294b5d
C2443 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\jobs\gpu0_cert_off_s08.json | 7c3e1f01e59431e6acd47cf7bad8f16619422026636a4e68524817b043561d21
C2444 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_k407_history_27.py | b8ba1f622aabcb77ce0d25b968390ec7ccfa630c8b348598f84b7008cbd59f1e
C2445 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_k407_history_27.txt | b62cdfdb6747eac437456e6ab92b38fb87ef7192e4279ef6a321dbb8ca1af6cf
C2453 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOLVE_NUPLAN_118_PC_PATH_20261227.md | 5861250ef4ffcbd2e2adfbb701f207df840608c7ca1e820f05d16290cf71d263
C2454 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOLVE_NUPLAN_118_PC_PATH_20261227.txt | cfff7be40ced72c933a02464cf10dc78ff0a195e69b610c4747bd8eddb9b70e0
C2475 | exec | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc02\k407.py | b8debaceb2da0fd99a2600a4b1dc3ef531e3531a29817cf80de361b742b736ab
C2476 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc02\requests07\K407_C01.pins.json | 30cf8b02fef902bef2d740872b78cce822565cd2ac7a55d70c7388070067824d
C2477 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc02\requests07\K407_C01.json | 703ae5cce2da426cf8c9c383ddbe541c4baf6c4a2673647e81e340742c2f6aae
C2478 | exec | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc02\requests07\ledger_4090_s07_g0.py | 3e3bd0f782fd14b8d1d900d4a269d001fd48cc7fcb0bbbd7df892c0d9f94503a
C2479 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc02\requests07\EVAL_07_118_GPU0.json | 7a4d21b67dc07c44c8986a7dab251df167185327932cd348c73c97020cc01315
C2480 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_k407_text_27.py | baf3e638f493a1371a2c367a3bc91ac6aba75714af7aada24c980297d9315387
C2481 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_k407_text_27.txt | d3492586407c7592a8281a11960e6645dfe7b2f24d29110f30e864e1dd6fea86
C2485 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOLVE_K407_PACKAGE_TEXT_20261227_r2.md | e25fa9ae5c473033c68a2388e4281a505a3309a711a329357c78b328d0812c58
C2486 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOLVE_K407_PACKAGE_TEXT_20261227_r2.txt | 2921626a44147f75d002f01925c957413d5757e047b8d1d95995a637b3786fe0
C2487 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\replacement\payload\WEIGHTS_07_E40.json | 8814d9ceda863e6bce8ae9757c29e671e9d9df0dd879a4382967982e95c82fe7
C2488 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\replacement\payload\A1_DERIVED_FROM_06_SEED07.json | b45874cd1a51206ffdc769c25e7d46f7427597ebc25401da403c6c41581edffb
C2489 | exec | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\formal_model_118.py | 643911881d12fe6d7840a05fc8044d4d9af6f3f42edd86802ddf1d3910093192
C2490 | sha | T5\cl1332_mtr_nuplan_118\exec\s07_r1\tools\chain_checks_s07.sh | 2f21cb0da4d866b1a9daad5b11a357b4cc76980f74d08c77363366febac4c928
C2491 | exec | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc02\requests07\K407_F01.sh | c2bc780db321ae9aa370765bd8e7b1e43287f06928781d9787e76af7576ae51b
C2492 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc02\requests07\K407_F01.json | aafd67df32838b1b0ee61c7447215bc38e06ed301bad9011e50bd2dda6d1f006
C2493 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc02\requests07\K407_F01.pins.json | 1f5c20325c6c8d58a018d87f855f9056a386cfb9655fb9afb5364a1940a6c4f8
C2494 | exec | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc03\requests07\K407_C01.sh | 077b3599c85aa95500848707767c0783a34d3f37a6875ecc6af368bf6bb365ff
C2495 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc03\pack07_text.py | 247be2055afaf4e3212258e752ddc090413540cfa05821fe57f29c895fa1b2d6
C2496 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc03\PLAN_TRANSPORT07.txt | 3cbf5dbf318244ce345d3fed322caffa70333a8c8fbc4f3c65917f2e9a29c571
C2497 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc03\records\pack07_text.txt | ad4dbc7ae5815d3f4c9ccbc5ae2adb3c99b7eb722809d838041b37d0913712b0
C2498 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc03\requests07\DIFF07.txt | 0447d1b473066ec9008ed57305d4c32b118b39108bd3b71407ca89d3aa044520
C2499 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc03\requests07\PACK_CHANGE.diff | 3682848269b5fa08e9ab9843985f20cde10f562b457ea42aa8fd8008d9dff195
C2500 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_k407_sources_27.py | 6dbda7f44bb0ff635421a1105b06e4ced8e12ee6e52dca6d4b4325776c433d0c
C2501 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_k407_sources_27.txt | 107314a93ffa3cf191ddd977aeb614a967db71a0b337ba112fc1e25cd5857dcd
C2502 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc03\PLAN_K407.txt | b2214dfecfa502f531314ff5b79817227a0cb50d46e682bc4f8b1c268534f5a2
C2503 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc03\test07.py | 62cb1b5860eb510082548e55514c18a93a26712ad87f756fb5e3023a16e0fb6f
C2504 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc03\records\test07.txt | a77f2ff5ce58178c733e26cc2351fbb6a3e939976b20cdacd491a80fe51e1d28
C2505 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\k407_slot_27.json | ec0667a72ff849c1651b370e8a2ef8d55d59a5f91db52d29b356b0249aa53c00
C2506 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_K407_118_TWO_PACKINGS_20261227.txt | d94b2ffdb31a05582629818400c4da9ba21d2caa15026a296b67f51b897a21f4
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
```
