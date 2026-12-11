# 请 Claude 对全量工具 rchar v4 最后一轮修复做一次跨模型重审

请只读审查；不要修改文件，不要连接服务器，不要读取真实/mini 数据、DB、地图或已有
数值数组，不要运行 GPU 查询，不要修改真实 `execution_policy.json`，也不要发送外部 API
包。可以运行本地合成测试，但须说明实际运行和读取了什么。

这是用户批准的 **review 157 BLOCK 后唯一一轮修复重审**。请给出唯一总判定 `PASS` 或
`BLOCK`。若仍有任何 blocking，执行者会停止并询问用户，不会继续修复或开启下一轮。

## 1. 固定输入

先核对：

- `REVIEW_INPUT_MANIFEST_V2.json`
- SHA-256：`1a52f0daf77b83a999eb4ee775a7d4b86f336142d8c321fa99db3600d47cda34`

清单中的任一 SHA 不符即 `BLOCK`，不要修改文件。前次 canonical 回复为：

- `POST_20261101_FULL_SCALE_TOOLS_RCHAR_V4_REVIEW_PACKAGE/CLAUDE_CROSS_MODEL_REVIEW_RESPONSE_20261101.md`
- SHA-256：`c15eafce3ec3cb3e335409d3a2641bb08a29e9d8668ba7eb30633d20f4748489`

本轮只复审前次 B1、B2、N1、N2 的修复及其直接回归。已决定的 12 MiB 系数不重新开放；
物理读公式和 I/O 门槛不变。GPU-status 已由前次独立回复 PASS，不在本轮重审范围内。

## 2. B1：入口与 driver v12

核对新 `scaleout_batch_runner_v2.py`：

1. v1 是否原样保留；v2 是否固定校验 runner v1 和 driver v12 的实际字节；
2. 提取动作是否确实进入 driver v12，而非只改了常量或 import 名称；
3. 错误 `approved_driver_sha256` 是否在调用 `run_batch` 之前失败关闭；
4. SHA 正确时测试是否真实走到 `run_batch`，并且不是仅验证 import；
5. `python -I -B` 下是否可启动且不依赖工作目录或 `PYTHONPATH`。

## 3. B2：薄包装层的内容绑定

逐一核对 driver v12、worker v12、supervisor v10、receipt v4：

1. 是否以写死的 SHA 校验各自加载的前代实现和 `formal_rchar_formula_v4.py`；
2. 是否在执行前读取并校验实际字节，再从已经校验的字节加载，而不是校验一个路径、
   运行另一个路径；
3. 缺失、改动、错配或 TOCTOU 可见的重新读取路径是否会失败关闭；
4. 固定 SHA 是否与清单和当前文件实际 SHA 一致；
5. 新门禁是否没有改写 v9/v11/v3 的计量、进程组清理、门槛、角色和回执语义。

请特别确认公式模块的固定绑定覆盖所有会实际计算或核对 rchar 的包装层；若还有未绑定的
实际生产入口，列为 blocking。

## 4. N1：正式链路测试与表述边界

核对 `test_scaleout_rchar_v4_repair_v2.py` 和最终证据：

1. Linux 测试是否真实运行 worker v12、supervisor v10/v9、receipt v4/v3；
2. extractor 是否明确只是合成 fixture，没有被报告成真实 extractor v5；
3. D0 和 A 是否都覆盖，limits 是否仍恰好五项，rchar/formula/max_records、canonical、
   v3 `load_receipt` 和 supervisor v6 schema 是否得到实际断言；
4. `LOCAL_TEST_REPORT_V2.md` 是否明确更正旧报告中把 receipt 替身写成 worker→receipt
   真实链的过度表述；
5. Windows/WSL 最终证据是否支持报告，失败的编排尝试是否保留且没有冒充 PASS。

Claude 上次留下的临时 harness 仅作设计参照；正式结论必须以本轮 manifest 中的正式测试
和证据为依据。

## 5. N2：服务器闭包、batch_sources 和上传请求

核对：

1. `batch_sources_v2.json` 是否只把 worker/supervisor/receipt 切到新的固定目录，且新旧
   文件都保留；
2. 上传闭包是否完整且恰好包含公式、worker v12/v11、supervisor v10/v9、receipt v4/v3
   七个同目录文件；
3. `control_upload.sh` 的嵌入内容、manifest、目标路径、SHA、mode 400、单硬链接、partial
   和原子改名是否一致；
4. upload-only plan 是否明确 `batch_extract_authorized=false`，上传 PASS 不能隐含提取；
5. 请求是否仍须用户另行批准，当前没有初始化开放的执行开关，也没有连接服务器；
6. runner v2 和 driver v12 是本机文件，不应误上传；真实 extractor v5 仍由后续每批请求
   另行固定绑定。

## 6. 回归与边界

请确认：

- 公式仍是 `4*(S+M)+512 MiB+12 MiB*pre_run_fixed_max_records`；
- 物理读公式、load/内存/I/O PSI、输出/address-space、超时、单并发、失败停止、无静默
  重试或清理均未放宽；
- 首批 D0 plan 仍只是 ledger revision 8 的历史快照，真正运行前必须按最新 ledger 重建；
- calib04 仍锁定；本轮不授权 A/calib08、GPU、K、A4、loader、训练或科学结论；
- 上传包目前只是未批准请求，服务器上没有因此新增工具。

## 7. 输出要求

请按以下结构回答：

1. `总判定：PASS` 或 `总判定：BLOCK`；
2. blocking（没有则写 0）；
3. non-blocking；
4. 分别给 B1、B2、N1、N2 和门槛回归结论；
5. 记录实际模型、提供方、会话是否 fresh、是否运行检查函数/测试、读取了哪些已存工程
   记录；
6. 明确说明结论不授权任何服务器动作或实验。

本审查按协作本机操作者的既有边界进行；不要引入与上述修复无关的新框架或扩大题目。
发现直接问题应如实列出，但不要修改文件。
