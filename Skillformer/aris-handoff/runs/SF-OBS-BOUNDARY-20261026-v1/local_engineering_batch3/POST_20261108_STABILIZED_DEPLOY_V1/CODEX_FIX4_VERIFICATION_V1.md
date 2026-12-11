# Codex 复审（fix4）：结论记录与延后项

- **复审：** `CODEX_FIX4_REVIEW_RESPONSE_V1.md`（SHA-256 `aea6b00ca30fc0177198193a11f98729ef6902802181d34d7b7ac37271300f18`）
- **复审者：** Codex（GPT-6 家族），已知跨家族，非 fresh 会话。
- **分级：** 按用户采用的分级原则（`USER_FIX4_DECISION_VERBATIM_20261108_V1.md`，`64f5eb88…`）。
- **结论：** **VERDICT: PASS**。0 项 blocking，2 项 non-blocking。三组 WSL 测试 29/29 通过；用内存探针验证了 15 种证据完全一致的组合。
- **核实人：** Claude（实现者）。只核实意见是否属实，不改变分级。

## 已复审通过的交付

- 链 v20：common/gate/runner v20、supervisor v13、remote v14、accept v13、training_accept v8。
- 训练端：run v14、boundary v14、calibration v13、stage v16、prefix v3、artifacts v5；trainer v5、native model v3 未变。
- 草案：`DEPLOY_DRAFTS_V5/MANIFEST_V1.json`（`83153e31…`）。Codex 核对了其中 52 项现有文件的 SHA，全部匹配。

## 延后项（non-blocking，已核实属实；部署之后离线修复）

两项都只影响本地对可选失败证据的标签。原始字节已保存在 RETURNED 目录，可以用改进后的验收器离线重新判定，不需要访问服务器。

1. **N1：** 曲线落后 1 个点、并且失败正发生在该验证点的提交时，计数增量的上限应为 L − b，现在用的是 min(H, L+1) − b。因为下一步必须等这次提交完成才能开始。
2. **N2：** 只回传失败记录时，日志引用要单独补两项检查：
   - 非空日志的 `sha256` 必须是 64 位十六进制；
   - 声明的末尾字节数（bytes − complete_bytes）不得超过在途事件序列化后的整行长度；等于整行长度是合法的，对应 fsync 失败的情形。

离线修复时新建一个仅在本地使用的验收模块；不改动已部署的 bundle，也不改动 v20 链。

## 下一步（每一步都须用户单独批准）

本复审 PASS 不解锁任何服务器动作。服务器动作的顺序：

1. 历史 raw rerun 的 ATTEMPT2 回读。`a4_raw_task_20261107_v1` 在 live policy 中仍是 LAUNCHED；在它释放之前，conflict 规则会拒绝任何新的 launch。
2. upload `a4_stab_bundle_20261108_v1`。
3. raw launch。批准文本须逐字包含 `storage_scope` 原文：110,100,480 字节。
4. raw readback。批准文本须逐字包含新版 `LOG_SCOPE` 原文，其中列有 provenance。
5. output_only launch，然后 output_only readback。
