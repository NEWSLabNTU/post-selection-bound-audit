# 补充 04 原计算入口的 241 依赖 [C7300]
Tier 1 - 核原解释器当前依赖，不调用模型或研究输入 [C7300]。
Action: run
台北 12 月 31 日。本人指定演练在目标服务器，沿指定 118 环境原岗量、统筹独核，不在本机演练 [C7015][C7351][C7014]。原计算 Engine 选项和外部调用见原件第 5 至 10 行 [C7352]。本次只判哪些原调用可用，不改原件，不试验 [C7300]。
按第七版双技能、纪律 v4 第零步及相邻回执。本人交口后一小时内原岗独占一次，仅执行下行 COMMAND 后全文，不含换行，T5 原包装器 python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --cmd 参数，--timeout 90 [C7300][C7012][C7013][C7189][C7106]。不改命令，不接其他任务，不读业务数据，禁写站，仅回解释器和 NumPy 版本、平台、五个可用性布尔量和原审计号，异常留号停 [C7300][C7106][C7352]。
COMMAND nvidia-smi --help >/dev/null 2>&1 || exit $?; export CUDA_VISIBLE_DEVICES='' NVIDIA_VISIBLE_DEVICES=void OPENBLAS_NUM_THREADS=1; exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IB -c 'import os,sys,subprocess,shutil,numpy; print(sys.version.split()[0],numpy.__version__,sys.platform,hasattr(subprocess,"CREATE_NO_WINDOW"),bool(os.getenv("PAIR_PWSH")),bool(shutil.which("pwsh")),bool(shutil.which("c++")),bool(shutil.which("g++")))'
前版命令摘要仅注计划，现绑定同字节指令原文，保留首稿和拒件，命令及权限不变 [C7353][C7354][C7355]。
命令 UTF-8 无换行 SHA-256 b0ec5a5ed295345e230cea839fead7924781d19c2e0a0e9bf6fe006ea84534a9 [C7353][C7300]。
```access
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/  # [C7189] ssh_log.py:12,36-58 literals only [C7189][C7301]
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/  # [C7189] ssh_log.py:12,36-58 literals only [C7189][C7301]
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10
READ | 241 | /dev/null
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python  # account metadata only or discard [C7106][C7300]
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10  # account metadata only or discard [C7106][C7300]
NOWRITE | 241 | /dev/null  # account metadata only or discard [C7106][C7300]
```
SUPERSEDED-OK ssh_log.py 只用原包装器，第十二行是命令检查字面量，禁止访问对应实目录 [C7189][C7301]。
```claims
C7300 | plan | P12-31H.Env
C7301 | plan | LOG.P1-local-only
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C7189 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C7106 | exec | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\combined_29p.sh | 8eb58dcaf910e6542f8619d8f5ef366b7441be9d5b88f9babc9edec84ee9d104
C7351 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_native_31h.json | a6e68c83e6060ef7cd0d421f7d66019d75fea2ff45d37e7a52119f05093364ca
C7352 | sha | T5\cl_supp04_paired_futures_20261229\paired_b3.py | da01e83ee6ec089343ef617c8a6c91de05d62dd49d8f25f29c176d9a60cb708c
C7353 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\s4_native_command_31h.txt | b0ec5a5ed295345e230cea839fead7924781d19c2e0a0e9bf6fe006ea84534a9
C7354 | sha | T5\cl_mainline_coord_resume_20261226\takeover\S4_NATIVE_31H.md | 1332d0ceaa942095c8dcf91ae7298553fc97c678b4e8e0561f5887dafbb51648
C7355 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_S4_NATIVE_31H.txt | 3434fe7e5033042b2aadae3a39fbec9697a333b170d909d633a157819c5cadee
```
