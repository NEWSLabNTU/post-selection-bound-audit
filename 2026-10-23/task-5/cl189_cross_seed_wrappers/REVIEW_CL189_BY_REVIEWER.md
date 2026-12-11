# 审查方核对记录：CL189 交付（2026-11-14 19:1x，UTC+08:00）

结论：**通过**。CL190 可以执行。

核对内容（审查方在本机逐项重算或读取）：
- `REPORT_CL189.md` a4818de571b713cb38b5b8d99f671dc66ff07b6549deee9c664154aff50164f2；`WRAPPER_BINDING.md`（最终版）79d25e9b86debdc840684fbdb815c5e7330567ae12042e14742fa97357545b1d；`wrap_cl168.py` 2396758924f8eb9dc1498192686e6959fa76d8d3f36faa244618acf0064d5301；`wrap_cl176.py` 73866feb3d791da302740d5d19af0adf165c57a78e8d34d688c072a647ce1dbf；`results/REAL_TESTS.json` 5f1fa152c334e06177e98e3d56668b9c938292da58a3c3b62d46d54a845a3a15。
- 原脚本未改：`cl168_cross.py` ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902，`cl176_cross.py` 20dabc5ac06602f08116a4d72be4981822ed92b9020c1e6b46f78057f0abfc0d。
- `REAL_TESTS.json`：`all_ok = true`；CL176 回放 6 个文件逐字节相同；CL168 回放 6 个文件逐字节相同，`RUN_CHECKS.json` 只差 `checks/started`、`checks/finished`；两个脚本的角色互换全部通过；`read_t3` 新旧源码只差方向字典一行，且对真实 CL168 表 3 返回的字典相同。
- checkpoint：`ckpt\seed2_epoch=100-b32f9d9371c094e85.ckpt` e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645（18,228,455 B）；`ckpt\seed3_epoch=100-b64f61b32ff894cdf.ckpt` 2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381（18,228,519 B）。
- 访问记录追加第 17、18 条后为 984c853bbcfd2b8de9d62ca3faaadc7e654d4465ac143192c2b84595b326b340，第 18 条写明未读真值。
- 接受的说明：本机最初几次测试的临时文件落在系统临时目录、已删除；`wrap_cl168.py` 的测试专用参数正式运行未用，CL183 v4 已禁止使用。
