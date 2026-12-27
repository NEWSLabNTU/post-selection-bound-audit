# CL1031：243 后备等待程序回执 [C01]
Tier 1 - 本文只交已观察回执。[C01][N01]
Action: none

第 0–2 步：只读发现噪声 STARTED 与 07 的 exit.txt 均不存在，原等待进程存在。243 上 r36 程序和旧配置摘要匹配。仅复制配置和放行 JSON 两个新文件、回读下列完整摘要，再以相同解释器和 r36 代码用新 tmux 名启动。新配置只把 wait_limit_seconds 从 43200 改为 172800。没有改动 07/08、原等待程序、旧配置或噪声起跑条件。[C01][C02][C03][C04][C06][N01]

- 原：ndp_noise_cl1017_36，PID 3887470，243 机时 12/12 16:40:30。
- 后备：ndp_noise_cl1031_172800，PID 3109583，243 机时 12/12 20:53:02（笔电 20:56:22）。[C02][C03][C04][C05]

两个进程的工作目录均为 /home/thsxw/ndpnet_noise_CL1017_33_a01。完整命令行（据 ps，不是建议重执行）：[C04]
```text
/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/bin/python -B WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py --config CONFIG_NDP_NOISE_CL1017_34_CANDIDATE.json --release RELEASE_CL1017_36_NDP_NOISE.json --release-sha f82729b20864585723115030f941fdbc8d159a4bc586acf513730192c0616c86  # [C07]
/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/bin/python -B WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py --config CONFIG_NDP_NOISE_CL1031_WAIT172800.json --release RELEASE_CL1031_NDP_NOISE_WAIT.json --release-sha 75dbac07452189e6214e276294a0d4ddcf04e1a88dbe24f2636745afdc268f55  # [C08]
```

243 新文件回读：[C02]
```text
5e5ea03aa26c669f6d341e49e8ee7ce3d2dc8ee3aa3c9dcb8e006e0419f0f242  CONFIG_NDP_NOISE_CL1031_WAIT172800.json  # [C09]
75dbac07452189e6214e276294a0d4ddcf04e1a88dbe24f2636745afdc268f55  RELEASE_CL1031_NDP_NOISE_WAIT.json  # [C08]
```

第 3 步：243 机时 20:58:06（笔电 21:01:26），后备已存活 304 秒。原、备用两个控制台均为 0 字节，无报错；噪声尚未启动，STARTED 不存在。新控制台是 /home/thsxw/ndpnet_noise_CL1017_33_a01/wait_cl1031_172800.log。07 已提交 5173 窗、2921357 动作且无退出；08 为 2695 窗、1575166 动作。这不是噪声起跑回执。两边用同一 STARTED 标记，后续只读确认哪份放行实际领到运行权。[C01][C04][C05][N01]

未读标签、账本内容和权重；只有账本进度/终态标记与进程状态读回。[N01]
```claims
C01 | sha | T5\cl1031_ndp_noise_wait_limit\RELEASE_CL1031_NDP_NOISE_SECOND_WAITER.md | a957ebaa6c027de870424ecd1f5dfa6c1e0f91fd0d7630858eee87e27125582d
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7182_10.4.42.243\stdout.txt | 171073b0bdf91296c2759f90b986c3352043ef9ee6c3618bbf390f04a45244bb
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7182_10.4.42.243\meta.json | 5026667f1ed8ed2437c8560b039ecfe0ca9bdb83cd801dac0d5913ce8750955c
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7184_10.4.42.243\stdout.txt | 25b029364984c167dfccde99fadccf4c668b51cb9c270bbec4174b36eb57daeb
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7184_10.4.42.243\meta.json | 0900e65d6086786afe1cc4e0e4e6a316bce23a934ba098abc409f77e618c95df
C06 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\CL1031_STAGE_SECOND_WAITER.sh | 0fb205ecfb5cc100775095df1e38f37405b76e6ac345c8daad9c2e72a0e5759f
C07 | sha | T5\cl1020_mtr_resume_release\RELEASE_CL1017_36_NDP_NOISE.json | f82729b20864585723115030f941fdbc8d159a4bc586acf513730192c0616c86
C08 | sha | T5\cl1031_ndp_noise_wait_limit\RELEASE_CL1031_NDP_NOISE_WAIT.json | 75dbac07452189e6214e276294a0d4ddcf04e1a88dbe24f2636745afdc268f55
C09 | sha | T5\cl1031_ndp_noise_wait_limit\CONFIG_NDP_NOISE_CL1031_WAIT172800.json | 5e5ea03aa26c669f6d341e49e8ee7ce3d2dc8ee3aa3c9dcb8e006e0419f0f242
N01 | nocode | 范围和观察边界。
```
