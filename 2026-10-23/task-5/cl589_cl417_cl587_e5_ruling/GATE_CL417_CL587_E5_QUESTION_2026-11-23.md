# 把关记录：CL417 / CL587 执行方停报（E5 写法不可能成立）

审查方，2026-11-23 18:41。交付：`cl417_exposure_retraining\QUESTION_CL417_CL587_E5.md`（77a9b629…，1,344 行）与 `SHA256SUMS_CL417_CL587_Q.txt`（6ea5cbb1…，166 条，本机 `sha256sum -c` 166 条全 OK）。

读了什么：问题说明第 1–140 行全文；待发送脚本 r2 全文（8d481bc9…，其中第 35–112 行是逐字拷贝的 deep_compare，执行方的字节相等核对输出已看，原函数我此前读过）；判定脚本 r2 全文（127 行）；FIX_r2_REASON.md；独立审查摘要的 9 条成立项标题与 5 条被驳回项；本机测试 r2 的 9 例结果行。没读：附录 E–G（poll4 探测、规则 12 扫描、收尾脚本诊断，第 1018–1344 行）、本机测试的替身世界脚本、r1 各文件。

| 项 | 来源 | 结果 |
|---|---|---|
| checkpoint 的 cl89_meta 含 binding | entry_checkpoint.py:249-254 | 属实 |
| binding 只有四个键 | train_entry.py:706-707 | 属实：binding_config_sha256、manifest_sha256、source_sha256、seed |
| binding_config_sha256 不排除 exp_name、cache_path 等 | entry_checkpoint.py:34-38, 336-343 | 属实 |
| VOLATILE_PATHS 不含该键 | compare_runs.py:23 | 属实 |
| v1→v2 进入该摘要的差异只有名字与目录 | CONFIG_DIFF_restart_r2.json，mx 共 76 条，我的脚本按键归类 | 属实：exp_name、cache_path、h5_path_map.to_prefix、20 个 h5_dir、两份冻结文件的路径与摘要（其内容差异是 basis.path 目录）、运行身份字段；无数值或选数据的字段 |
| 模型是否把超参数存进 checkpoint | 本机 readonly_consumer_binding_20261026 的 base_model.py、autobot.py 中未见 save_hyperparameters | 本机副本未见；241 上打过补丁的副本未比对。脚本会打印每条差异路径，由结果回答 |
| 脚本只读、无 GPU、nice 19、v2 两份增长日志只读前 K 行 | 脚本 r2 第 8 行与 compare_rows | 属实 |
| 判定：E5′ 只放过那一条路径，其余任何路径都判 FAIL；跳过记为 SKIPPED | 判定脚本 r2 ALLOWED_E5_PRIME 与 verdict_prime | 属实 |
| 本机测试 9/9 | records\localtest_02_judge_output.txt | 属实（替身 torch，非真实 checkpoint） |

结论：执行方停得对；E5 是我 14:5x 写派发时没读 entry_checkpoint.py 就写下的预期（审查方错误）。裁定采用 E5′，在任何结果产生之前改定。封存预判中“checkpoint 相等 0.80”此后对应 E5′。
