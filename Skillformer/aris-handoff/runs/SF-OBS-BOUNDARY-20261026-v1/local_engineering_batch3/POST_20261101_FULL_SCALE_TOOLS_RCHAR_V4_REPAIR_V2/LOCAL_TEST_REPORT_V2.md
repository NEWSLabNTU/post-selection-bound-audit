# 全量工具 rchar v4 修复轮本地测试报告 v2

状态：`LOCAL_SYNTHETIC_TESTS_PASS / PENDING_ONE_CLAUDE_REREVIEW`。未连接服务器，未读
DB、地图、真实数据或 mini、未打开生产数组、未用 GPU、未开放执行开关。

## 1. 对复审 157 的修复

1. 新增 `scaleout_batch_runner_v2.py`，保留 v1；提取动作固定加载 driver v12。测试同时
   覆盖错误 driver SHA 在 `run_batch` 前拒绝，以及 SHA 相符时确实走到 `run_batch`。
2. driver v12、worker v12、supervisor v10、receipt v4 分别固定校验前代实现与
   `formal_rchar_formula_v4.py` 的 SHA；修改任一依赖字节的负例均拒绝。
3. 新增正式的 Linux 合成链路测试：真实 worker v12 → 真实 supervisor v10/v9 →
   **合成 extractor fixture** → 真实 receipt v4/v3，D0 与 A 均通过。这里“真实”只指
   被测 worker/supervisor/receipt；没有运行真实 extractor v5，也没有读真实数据。
4. 新 `batch_sources_v2.json` 绑定新服务器目录；上传包列齐公式、v12/v11、v10/v9、
   v4/v3 七个同目录文件。

对旧 `LOCAL_TEST_REPORT_V1.md` 的更正：其中“worker→receipt 测试确认……”使用的是
receipt 替身，只能证明 spec/身份接线，不能称为真实 receipt 链路。旧报告保留；本报告
用上述正式链路补齐并收窄表述。

## 2. 最终证据

解释器：Windows CPython 3.9.13；WSL
`/home/thsxw/skillformer_envs/sf_server_cu128/bin/python`，CPython 3.9.25。

- Windows 最终证据目录：`LOCAL_TEST_EVIDENCE_REPAIR_V2_WINDOWS_ATTEMPT4`，
  `SUMMARY.json` SHA `296686ad0c77dc33b57fc2f2cb69f9d0bce5f749157de51b1f028107ea16a336`，PASS；
  原包 9 项（2 Linux-only 跳过）、修复包 8 项（2 Linux-only 跳过）、上传包 3 项均通过。
- WSL 最终证据目录：`LOCAL_TEST_EVIDENCE_REPAIR_V2_WSL_ATTEMPT3`，
  `SUMMARY.json` SHA `462c4e7d7757d9695716cb0cc34003fc9f77ec9fe491f0bca4044d64439d10f9`，PASS；
  原包 9/9、修复包 8/8、上传包 3/3、旧 supervisor v9 回归 25/25、上传脚本
  `bash -n` 全部退出 0。

新修复测试中的真实链路使用 NumPy 生成**临时合成数组**供既有 synthetic extractor
fixture 写入；它不读取任何已有数组。D0 和 A 的 parent receipt 均为
`ENGINEERING_ACCEPTED`，limits 仍恰好五项，rchar 等于新公式，formula/max_records、
canonical、v3 `load_receipt` 和 supervisor v6 schema 均通过。

## 3. 保留的编排失败历史

- Windows `LOCAL_TEST_EVIDENCE_REPAIR_V2_WINDOWS`：把 Linux-only v9 测试放入 Windows，
  导入失败；前三套测试均已通过。
- WSL `LOCAL_TEST_EVIDENCE_REPAIR_V2_WSL_ATTEMPT1`：v9 历史测试本身不支持 `-I`，在
  被测用例前导入失败；前三套测试均已通过。
- 修复后的 evidence runner v3 只对所有**新入口**保持 `-I -B`；未修改的 v9 回归套件
  按其历史入口用 `-B`，最终 25/25 通过。以上是证据编排失败，不是生产实现失败；原始
  目录均保留，未重写或冒充 PASS。

## 4. 尚未解锁

本报告和测试不授权上传、服务器连接、真实 A、D0/V0 全量、calib04、GPU 查询、K、
A4、loader、训练或科学结论。全量工具须再经用户指定的 Claude 重审一次；若仍有
blocking，按用户决定停止并询问，不开下一轮。
