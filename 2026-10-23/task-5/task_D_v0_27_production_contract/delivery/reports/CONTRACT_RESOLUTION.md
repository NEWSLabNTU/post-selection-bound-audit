# E v0.13 对接结果（保留原提议，不覆盖）

先前 D_EXTERNAL_APPROVAL_CONTRACT.md 的外部批准 JSON 字段继续有效；E 实际交付使用原 v0.26 authorize 字段，不是另一套批准制度。其 transport 与最初建议不同：

- D ereq 新增 `external_approval`，与原 `approval` 完全相同，且保存为计费的 e_writer.request.json。
- E runtime 使用 `controller_plan` 与 `controller_request`，不用 d_execution；D adapter 对 runtime 的构造已与 E 实际 validate_production 的完整重建规则逐项对齐。
- E CLI 增加 production-only `--approval` / `--approval-sha256`；隔离调用不传这两个参数。
- E 回执是 `external_authorization`，D 比较其与写前实际 E 校验返回值一致。
- D 仍额外验证已保存 admission 的 state/batch/plan SHA；E 批准证明不是替代 D admission 或实际账本闸。
- E checker 的标签为 READ_ONLY_PRODUCTION，readonly evaluate 未改。不是扩大 writer 权限。

本次接合实际调用了 E 的 production 校验函数与 boundary 函数，负例到正确拒绝位置，正例到原生进程调用边界后由隔离测试钩子硬停止。没有改 E/C 源文件，没有执行正式批准，也没有重跑原生 H5。
