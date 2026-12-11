# CL308 勘误补充 01：计划的正确摘要已在第 58 次推送里公开

写于 2026-11-22 15:51:57（+08:00，由脚本读时钟写入）。依据 `cl492_cl308_errata\PROMPT_CL308_W2_SUPPLEMENT_01.md`（`225802d7b87581c5e71ccd43bde3ffbe6a467072aace16a01222eb7c9446f4c7`）决定 1。

本文件补在 `ERRATA_CL308_RECORDS_2026-11-22.md`（`ab66dfbd9bf5a4e0e5823ba554416a0a95a28251effe25212ce0d688e4c2f23c`）第 1 节之后，**不取代、不修改**该文件，也不改任何已交付文件。偏离记录不重出、不重新绑定。

计划 `wave2_plan\WAVE2_RUN_PLAN.md` 本身已在第 58 次推送里以正确摘要公开：提交 `54160bbaa6a551a3cea50c8221f2235990d45854`，文件 `push58_2026-11-22/SHA256SUMS_push58.txt`（`65b58deeab8d6f964bb9ad7bc917dee0588f00f9dbd2fd7180f625e0e40ffc55`）第 6 行，原文：

```
0dfcb4ea0d405c006bd8b3aa6d3dd67fe7309920171dc73e0842fa7c6313229b  cl308_womd_noise_controls_presealing/wave2_plan/WAVE2_RUN_PLAN.md
```

偏离记录 `DEVIATION_WAVE2.md`（`06e8668acb72c168615a90ad1b43330755309871b3c6d62290d5cda2991b6349`）第 6 行误写的值：

```
0dfcb4ea4d405c006bd8b3aa6d3dd67fe7309920171dc73e0842fa7c6313229b
```

以上摘要、提交号与该行原文都由 `wave2\launcher\make_addendum_01.py`（`4ec55ffe37541b1fe5435578e7ed11a7e56b24e3737b8664f7ec2d67532bc230`）从真实文件读出或计算，没有手抄。

**核对范围（5 项，全部相同）：**

1. 提交里的摘要清单与 `cl479_push58\staging\` 里的同名文件逐字节相同。
2. 第 6 行指的是本计划。
3. 该行摘要等于提交里计划文件的摘要。
4. 该行摘要等于本机计划文件的摘要。
5. 勘误文件的摘要以补充 01 所写的 `ab66dfbd` 开头。

**没有核的：** 远端仓库（没有 fetch，只读本机提交对象）；该清单的其余各行。

原始输出：`wave2\records\ADDENDUM_01_CHECK_OUTPUT.txt`。
