# Claude cross-family limited review request：v0b01 第一批 V0 bundle

请只读复审 v0b01 的40-parent V0本地 bundle、D0/V0角色等价核对、执行请求和完全上锁的init草案。

- 输入清单：`V0B01_REVIEW_INPUT_MANIFEST_V1.json`
- 输入清单 SHA-256：`82c5c9c71ebd548d0cd6894bcf9eb448dfaa4157fe1cba11d2cf8ebac8033159`

请先逐项核对清单中 29 个原件的 SHA，再给出 `PASS` 或 `BLOCK`，并分开 blocking/non-blocking。请记录审查者身份、模型家族和会话是否 fresh。

## 重点

1. 代码和40组生成物是否证明 V0 与 D0 在 targets、control roles、预算、worker、receipt 和 full-batch acceptance 上语义一致；任何差异均应 BLOCK，不得临时修改。
2. 批次号是否为首个未使用的 `v0b01`；父日志是否精确来自最新V0 ledger revision6 的 `NOT_STARTED` 字典序前40个，全部 Las Vegas、无重复。
3. 996,004B脚本是否小于1MiB并完整容纳40个父日志；request/canonical spec/plan/120个上传文件/manifest是否一致绑定。
4. 时间是否正确：start17:30、next18:50、local basis、cutoff17:25、expiry18:20；最后实际启动 worker 的3,000秒上限是否严格早于18:15返回，且时钟记录在运行上界内未满24小时。
5. verifier v2/static checker是否支持最新账本、字典序、全部NOT_STARTED、worker/extraction argv、公式/工具SHA、`CUDA_VISIBLE_DEVICES=`单一空值和最长路径232<240。
6. init是否精确绑定gate v10、runner v4、driver v13、ledger v2、plan、manifest和请求SHA，并保持完全上锁且尚未初始化。
7. deferred是否从pre-run V0 revision6投影；成功顺序是否为验收→record-result→确认全锁→release。
8. running=false五项共存字段null，以及d0b08无参数rasdial独立提权/fail-closed流程是否完整。
9. cutoff、FAILED_PRESERVED、部分完成和无重试/清理/门槛放宽的规则是否保持。

## 边界

这是本地生成物和执行前绑定的有限核对，不要求重审既有工具全部代码；但若生成物会让真实入口拒绝，必须 BLOCK。允许只读原件和重跑两个本地校验器；不得连接服务器、执行rasdial、读取DB/地图/mini/数组/排除文件/另一主线文件、使用GPU或修改真实policy。PASS仅覆盖local bundle/pre-execution binding，不是policy初始化、服务器动作、数据验收或科学结论。
