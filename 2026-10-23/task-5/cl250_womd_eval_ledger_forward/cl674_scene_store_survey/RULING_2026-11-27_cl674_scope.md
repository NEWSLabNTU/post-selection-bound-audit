# 用户裁定：CL674 的两处范围（2026-11-27 约 22:40，UTC+08:00，本会话提问框）

## 提问 1（服务器范围）

正式 WOMD 训练从 `/mnt/evo/thsxw/womd_train/converted_v2/` 读转换场景（CL213 运行配置 `9dd4e6ea…` 中的 100 个分片根）；`converted_v1` 只有 CL208 的门测试分片 00008。派发只点名 `converted_v1` 或 `converted` 这一层。可否也列 `converted_v2` 这一层（只列名字，不递归，不打开文件）？

**用户选择：** "Yes, list converted_v2 (Recommended)"，即与 converted_v1 同样只读，只列一层目录名。

## 提问 2（本机记录范围）

100 分片的训练转换由 CL211 产出；CL213 派发第 8 行只以 SHA（`61e3335c…`）引用其报告，CL211 目录不在点名的三个记录目录内。评估一侧的转换器运行是 CL196（`REPORT_CL196_FINAL.md`，CL250 主派发写有路径与 SHA）。可以打开哪些？

**用户选择：** "CL211 report, CL196 final report"。

- **CL211 报告：** 用一次不递归的 `T5\cl211_*` 通配只看名字；只打开 SHA 等于 `61e3335c…` 的那一个文件，那个目录里别的不打开。
- **CL196 最终报告：** 打开 `T5\cl196_womd_probe_stage0\REPORT_CL196_FINAL.md`，先核对 SHA `ac6088c9…`。
