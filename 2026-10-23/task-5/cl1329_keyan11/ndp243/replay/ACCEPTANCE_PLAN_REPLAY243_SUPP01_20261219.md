# 验收计划补充 01：预演脚本第 2 版

接 ACCEPTANCE_PLAN_REPLAY243_20261219.md（0794e7ecb835d9f97672f9a49be2e11c2028135c4b71551d09cfa1ca074557f2）。本补充的摘要在第 2 版运行之前记下。

- 起因：第一次预演（SSH 记录 #9930）在 A1 停下，JOB_END rc=40。原检查器报两项身份不符：checkpoint_sha256 为空、predictor 为 marker；我的预演只写了后一项。
- 原因：n0_ledger_r5.py 在无模型模式不读权重，checkpoint_sha256 写空值。这是入口既有的行为，和正式复放无关。
- 改动两处：预演期望改为严格等于这两项；预演目录改名 rehearsal_02，第一次的产物原样留着。
- 没有改的：正式复放的期望（退出 0、零项不符）、比较脚本、判读、遍数、对象、次序。
- replay243_02.py 取代 replay243.py，SHA-256 f1e3b1d81e0435687e048bd3aab590a63eed3cc6b1774710f432cbf4c458c5f4。其余脚本摘要不变。

```
--- replay243.py
+++ replay243_02.py
@@ -16 +16 @@
-W = D / ('rehearsal' if DRY else 'real')
+W = D / ('rehearsal_02' if DRY else 'real')
@@ -131 +131 @@
-    want = (2, ["predictor 'marker'"]) if DRY else (0, [])
+    want = (2, ['checkpoint_sha256 None', "predictor 'marker'"]) if DRY else (0, [])  # without the model the entry reads no weight (n0_ledger_r5.py main: checkpoint_hash None)
```
