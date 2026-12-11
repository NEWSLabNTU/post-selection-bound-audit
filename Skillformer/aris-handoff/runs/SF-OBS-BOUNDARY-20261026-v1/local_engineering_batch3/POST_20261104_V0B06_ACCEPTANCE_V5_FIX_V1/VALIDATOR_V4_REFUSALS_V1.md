# validator v4 两次 fail-closed 记录

旧验收器 `validate_full_batch_acceptance_v4.py` 保持不变。两次拒绝都发生在本地验收工具绑定阶段，没有连接服务器、打开数组或修改真实证据。

1. `LOCAL_ACCEPTANCE_V1`：绑定 receipt v6 后，v4 拒绝：`REFUSED: pinned_receipt tool API differs`。原因是 receipt v6 新增 worker 所需的 `run()` 包装接口，不导出 v4 验收器所期待的 `load_receipt()` 解析接口。
2. `LOCAL_ACCEPTANCE_V2`：改为用已经复审的 receipt v4 仅解析与其兼容的回执 payload 后，v4 拒绝：`REFUSED: hard-limit rchar formula differs from adopted v4`。原因是 v0b06 是采用已批准 V0 rchar ×1.1 公式的首个完整批次，而 v4 固定旧公式。

处理：另存 validator v5，固定 v4 的精确 SHA，并只版本化角色感知 rchar 公式检查；其余 v4 的账本、运行顺序、grid、回执、限额比例、control-upload 与失败关闭检查继续复用。旧版本、两次拒绝证据及所有真实批次证据均保留。
