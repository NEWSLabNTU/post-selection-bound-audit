# CL240 代码冻结记录（真值读取之前）

写于 2026-11-17（UTC+08:00），执行方 Claude Code。规格 `PLACEBO_TRUTH_SPEC_v1_0.md` `dea61bbb8651bafcfbd70d1942a4f6f17f48302bc1ed96b3b47114dc02502cb7`；派发 `PROMPT_CL240_placebo_truth_and_accounting.md` `e0a5a7ba0892cf159527f820af3abe38eb71a525a9ae490c1f2e1799ea516964`。

下列文件在本记录之后不再修改。真值读取（第二阶段）只运行这里列出的 `cl240_run.py` 与 `config_real.json`；启动脚本在运行前于 241 上逐个核对 SHA，不一致即停止。

| 文件 | SHA-256 |
|---|---|
| `code/cl240_core.py` | `00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40` |
| `code/cl240_run.py` | `59f038e09a86734fa70638f65eb3e9c5f9a0aa9003f74d1f13db55ddc20e10ad` |
| `code/cl240_ac.py` | `0f599cfa3fca872fe39a16b1eae53ce1702cbb7eaaa8a885bd3fd92493513a41` |
| `code/config_real.json` | `bdbf3f86ae9f74e472d03f67c4c3295a1a7cf517d2b1639f977fd58e192c73a5` |
| `code/config_dry.json` | `6680c015394cdf340c2d2cfce14b61f90df92ed06b346f654b3f14634a79a9b2` |
| `code/ac_expect.json` | `6421d46d05fe7650f5999529bce8fc46e452c80a344d3d5f1453aabf1f421509` |
| `code/tests/test_cl240.py` | `fa69666115c95747a3775d0bf82bb9c9bf802645e3f50837eee93f2c41386741` |
| `code/tests/test_driver.py` | `330016c78f35743ee6fd8af177b85493225235a2f7d28320d3a649440721c40f` |
| `deploy_cl240_v1.tar`（以上 8 个文件的确定性 tar） | `8553bea24c2aa03eaa73f8415c5c3911e27a23746910cd1c7544d2e671504a1b` |

冻结前已完成：本机与 241 上的合成测试（10 项）、AC（不读真值）、241 上的干跑（真实账本 + 合成替身真值，每 25 个窗口取 1 个，不构造 H5Truth、不调用 `check_split`）。结果见 `REPORT_CL240.md`。
