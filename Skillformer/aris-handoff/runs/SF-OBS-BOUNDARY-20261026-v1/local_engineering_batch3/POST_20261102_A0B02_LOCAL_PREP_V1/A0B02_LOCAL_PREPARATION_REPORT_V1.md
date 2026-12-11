# A0B02 第二批 A 本地准备报告 v1

日期：2026-11-02（Asia/Shanghai）  
合同：`SF-OBS-BOUNDARY-20261026-v1`  
结论：`LOCAL_BUNDLE_VALIDATED / SSH_POPEN_BOUNDARY_PASS / NOT_REVIEWED_FOR_THIS_BATCH / NOT_AUTHORIZED`

## 1. 范围

本轮只使用本地已冻结元数据生成 `a0b02`。没有连接服务器，没有读取 DB、地图、mini、数值数组、排除文件或另一主线文件，没有使用 GPU，也没有初始化真实 policy 条目。真实 execution policy 在全部本地测试后仍为 SHA-256 `2d335dc6560a946471c6c0a071f7f474a3acacf8b15247bbb0a640bde3e6eaf4`；本轮未再修改。

## 2. 选择与固定输入

最新 A 账本为 revision 46，SHA-256 `43b876eb3f2a598a9f577309b97433cec78ff91061e0b3fbea708d2c9befdf58`：23 个 `ENGINEERING_ACCEPTED`、22 个 `NOT_STARTED`。本批准确取全部 22 个 `NOT_STARTED`，由 builder v5 固定为字典序，无重复。

- batch_sources_v3：`e0a8c6af1cdb943b5a82766f1b711731524da9f09b56d554dbaf92b344e461fd`；
- 时钟记录：`88db68b656b738c9b4bc42a2cff4399bdebbab4fbb694226720a09a910b07a03`；
- request spec：`dcb987da215e32240aff1d5bd4df0b3276c92775e8d2dd37aac588957a6c77c2`；
- preparer v5：`dff55d049c950f4eec67d07bde41f4c7124afb1c5f7853c74cc35886904f956c`；
- plan：`8499eabc158244353cb69ec1c5afbbbe2a6989f15a32d013c6468b3391800178`；
- canonical batch spec：`8a5ac6a9e17f12eada26323f78e3f94b4a9c0bf9806dc9b668fb197ab5af55ef`；
- upload list：`11ae05676ef768f6be39fa6af99d07263d7f500871e8cf189f6ec78358aacd01`；
- control manifest：`4c0b838da4ec6b7ec352446230ed81b4e59c813d38aa5db1b72ad419f256634b`；
- control script：`adc59e3522d6862a44da6764ccc6fffcc0d2fbc92b20c37c81b9d05c7c261ddf`，`441,726 B < 1 MiB`。

`batch_spec.json` 是 preparer 结束后从固定 request/plan 字段写出的 canonical 绑定文件；preparer v5 本身不输出它。validator v2 已逐字段核对。

## 3. 严格 bundle 校验

validation spec SHA-256 `c41c84692a416ab6254ab1c92e218eee1de1e3764d4e8a9f9e138aa95c2665ee`；结果 SHA-256 `a59a1e25ab64001898488184aacb072d7b4ccf4e6b990dda632046787ba96886`，退出 0，状态 `STRICT_BUNDLE_VALIDATED_LOCAL_ONLY_NOT_AUTHORIZED`。

校验确认：role A、22 个父日志、字典序、最新 revision 46；所有 worker request、extraction request、control policy、worker argv、公式与 SHA 绑定一致；每个 extraction argv 中 `CUDA_VISIBLE_DEVICES=` 恰好一次且值为空；control upload 有 66 个固定文件；cutoff 为 `17:55+08:00`；最长实际证据路径 232 字符，低于 `<240` 上限；`server_connected=false`、`numeric_arrays_opened=false`、`execution_authorized=false`。

## 4. 真实链路到 SSH 边界

测试 v2 SHA-256 `1d3f6a8f1828243b0d5a48e863ca680ea21e39b69b381aadcb357b20f46898f4`；结果 SHA-256 `797831c7ca24ba86e0105186a9655a5e7341f162513569834a7f27f65c318f85`，PASS。

测试使用与真实 `BATCHES_ROOT/a0b02` 等长的目录，真实 gate v9、runner v4、driver v13、真实时钟记录和 policy 副本，先走 control-upload 的 open/close/record-result，再走 batch-extract。只替换最终 worker SSH 的 `subprocess.Popen`；实际到达 `ssh.exe`、`shell=False` 边界。22 个父日志均完成 `worker_argv → worker_request(path,SHA) → extraction_argv` 核对，CUDA token 均为空值且唯一。真实 policy、真实 plan 和权威 A 账本均未改变。

首次测试尝试在本地编排等待边界被中断，只留下不完整合成证据且没有最终结果；旧目录原样保留。v2 使用新目录完整通过，不把首次尝试冒充 PASS。

## 5. 网格、A 边界和规划

执行请求中的 `grid_points` 明确来自冻结 `parents.csv`，合计 8,127；它不是提取器网格。实际验收必须从固定时间线重算 extractor grid，并验证每父日志 `records + formal_exclusions = extractor_grid`。冻结 `valid_anchors_provisional` 只用于规划，不替代正式等式。

预计物理读约 `15,320,901,984 B`，read_bytes 硬上限合计 `58,546,675,712 B`。无额外等待时预计约 `3,784 s`。两者都是规划量，不是保证。

A input-only 的边界和披露已写入执行请求：requests 固定 `targets=false`；验收要求 `A_future_read=false`、`future_validity=UNCHECKED_A_INPUT_ONLY`、只有 inputs manifest、没有 targets manifest。无 targets 证据来自 extractor v5 A 分支、新输出根和回执工件集合，但回执不枚举远端目录。未来时间戳元数据仍会被 timeline/anchor 使用；跨分片冲突、非整数时间戳和缺 ego-pose 行的既定披露保留。

## 6. 当前锁定状态

- execution request SHA-256：`41c6c62797d55d88f715a1bb47076e6809c8273a4dcbf6ae1990e0fd760f10e7`；
- 全锁 init draft SHA-256：`8e77a13be2862b9fe3fbe4bc2cd1e57b3291eefc63369b203d96dbdaec087ca7`；
- occupancy window 名称仅预留为 `a0b02-hold`；尚未创建或占用；
- 尚未经过本批 Claude 有限复审；没有真实 policy 条目；服务器连接、control-upload、batch-extract、K、A4、训练均未授权。

本报告是工程准备记录，不是科学结论或执行授权。
