# 全量工具与 rchar v4 接线设计 v2

状态：`LOCAL_REPAIR_CANDIDATE / NOT_UPLOADED / NOT_EXECUTABLE`。v1 原样保留。

## 1. 修复后的入口与固定依赖

本机 `scaleout_batch_runner_v2.py` 固定 SHA 加载 driver v12；driver v12、服务器 worker
v12、supervisor v10、receipt v4 又分别固定加载已复审前代实现和唯一公式模块。任一
实际字节与写入常量不符都会在实验入口前拒绝；不能再仅凭包装层文件名继续运行。

新公式仍为：

```text
4 * (shard_bytes + map_bytes) + 512 MiB + 12 MiB * pre_run_fixed_max_records
```

物理读公式、I/O/load/内存门槛、输出与地址空间上限、单并发、超时、失败停止、无自动
重试/清理全部不变。

## 2. 服务器闭包与 batch_sources

未来新目录 `tools/scaleout_rchar_v4_v1` 必须恰有七个文件：公式、worker v12/v11、
supervisor v10/v9、receipt v4/v3。`batch_sources_v2.json` 的三个服务器工具 pin 全部指向
这个目录；真实 extractor v5 仍指向已部署且单独 pin 的代码路径。缺依赖或错配即失败。

上传使用 upload-only `rcharv4tools` 控制包，必须单独批准；其 plan 明确
`batch_extract_authorized=false`。上传 PASS 前，不得用 `batch_sources_v2.json` 生成或运行
生产批次。

## 3. 测试边界

正式链路测试运行真实 worker v12、supervisor v10/v9、receipt v4/v3；extractor 是既有
合成 fixture。它证明包装、计量、回执和 A/D0 边界的本地工程接线，不证明真实数据提取、
性能、安全余量或科学结果。首批 plan 仍是 ledger revision 8 的当时快照，运行前必须按
最新 ledger 重新生成；首个 D0 与 calib04 继续 deferred。

## 4. 顺序

Claude 本轮重审 PASS → 用户另批七文件上传 → 回读七个 SHA/mode/nlink → 用
`batch_sources_v2.json` 重建最新 plan/bundle → 用户逐批批准。任一环节失败均停下，不回退
旧公式、不静默改绑定。K/A4、首个 D0 导入和训练仍在本包之外。
