# K B2 返回路径 blocking 修复报告 v3

## 结论

本轮没有改变 K 规则、候选、seed、ARI、占用、数据角色或任何生产 v2 文件。上次 Opus 的唯一 blocking 是证据缺口：worker 使用的生产 canonical 与 runner 使用的 local canon 没有同时提供，且真实 worker 返回值没有通过 runner `validate_result` 和 gate `record-result`。

## canonical 核对

`formal_data_boundary_v5.py` 从 `formal_data_boundary_v3.py` 直接导入 `canonical`。生产函数和 `k_select_common_v2.canon` 均使用：`sort_keys=True`、`ensure_ascii=True`、`allow_nan=False`、`separators=(",", ":")`、UTF-8、结尾一个换行。

新版测试导入真实 `formal_data_boundary_v5.canonical` 和真实 `k_select_common_v2.canon`，对真实合成 worker 产生的 32 条 `A_proxy_decisions` 比较完整字节，并核对两者的 SHA 与 selection provenance 一致。

## 返回闭环

`test_k_select_execution_v3.py` 先完整运行保留的 v2 测试，取得真实 `k_select_worker_v2.py` 输出；随后：

1. 将该输出装入 `skillformer_k_select_remote_result_v1` 的真实格式 envelope；
2. 交给未修改的 `k_select_runner_v2.validate_result`；
3. 将同一 envelope、report、SUMMARY 写入合成记录目录；
4. 用未修改的 `k_select_gate_v2.py record-result` 完成真实 gate 校验；
5. 单独篡改一条 decision 的 `reason`，同步更新 envelope 内层 report size/SHA，但不可能同步冻结的 selection provenance SHA，runner 明确以 `returned per-row proxy decisions SHA differs` 拒绝。

结果见 `test-evidence/KS2_79a43a85/TEST_RESULT_V3.json`：canonical 相等、runner 返回校验 PASS、gate record-result PASS、单条篡改 REFUSED、`actual_K_frozen=false`、没有服务器连接、没有真实 policy 修改。

## 范围补全

本次 Opus 白名单补入上次回复明确点名缺失的生产模块：store/load/boundary、A adapter/filter、K boundary/select/run/math，以及全部八个 worker 负例 stderr、METHOD/SUMMARY/audit、真实 worker report 和 remote envelope。空 stderr 不作为论证，正例以返回值、SHA 和 audit 为准。

## 边界

仅本地合成数据；没有读取真实数组、DB、timeline、排除或 B；没有连接服务器；没有使用 GPU；K 仍未冻结，也没有初始化或打开真实 policy 条目。
