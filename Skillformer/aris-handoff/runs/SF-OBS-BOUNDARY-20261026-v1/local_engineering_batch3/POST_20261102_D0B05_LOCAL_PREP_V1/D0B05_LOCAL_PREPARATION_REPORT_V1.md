# D0B05 第三批 D0 本地准备报告 v1

日期：2026-11-02（Asia/Shanghai）  
合同：`SF-OBS-BOUNDARY-20261026-v1`  
结论：`LOCAL_BUNDLE_VALIDATED / SSH_POPEN_BOUNDARY_PASS / NOT_REVIEWED_FOR_THIS_BATCH / NOT_AUTHORIZED`

## 1. 范围

本轮只使用本地已冻结元数据生成 `d0b05`。没有连接服务器，没有读取 DB、地图、mini、数值数组、排除文件或另一主线文件，没有使用 GPU，也没有初始化真实 policy 条目。真实 execution policy 在全部本地测试后仍为 SHA-256 `2d335dc6560a946471c6c0a071f7f474a3acacf8b15247bbb0a640bde3e6eaf4`；本轮未再修改。

## 2. 选择与固定输入

最新 D0 账本为 revision 48，SHA-256 `b1eb2287a1cb5d9df1b2d95f2d1dcd7ddf9f0f4d06349cda63cf229abdb56813`：24 个 `ENGINEERING_ACCEPTED`、150 个 `NOT_STARTED`。排除历史首个 D0 `2021.05.14.00.01.18_veh-30` 后，本批准确取余下 `NOT_STARTED` 中字典序最前的 28 个，无重复。

- batch_sources_v3：`e0a8c6af1cdb943b5a82766f1b711731524da9f09b56d554dbaf92b344e461fd`；
- 时钟记录：`88db68b656b738c9b4bc42a2cff4399bdebbab4fbb694226720a09a910b07a03`；
- request spec：`a2a824ebdf1bcbaef3bdfc84e2ba182a3581abeb29e8199afbee7e0fc7023361`；
- preparer v5：`dff55d049c950f4eec67d07bde41f4c7124afb1c5f7853c74cc35886904f956c`；
- plan：`143da067d650b6715ac959fa6317ba49c93da7056156a89f5a6ae137a3f01745`；
- canonical batch spec：`1efe3a0ba2a5cb526b7c27bef773b4ed8ea783a03daa96751f7ddad5f5f61bf8`；
- upload list：`e5171e7d78d2d5e363b411853147ccd8aa9b450aee726b33195110d3fd2e066b`；
- control manifest：`f6ad932479b5d0d9fe9bfd79f5a4df768307e291b6a711afb8df337c316ddaef`；
- control script：`15772fc37bcc3f6589acd433fa2b7272deb08714c4d7eb3dc20a137df2067cea`，`660,389 B < 1 MiB`。

## 3. 严格 bundle 校验

validation spec SHA-256 `8ddd6c339266b663bbad5f01d4b5b6a20cb41e1c5f8a9c6cf46dcde0355e9377`；结果 SHA-256 `cb61765da55b894b02765d3fbf338be30bb32d323a1f3277e65dbbe81e350fe9`，退出 0，状态 `STRICT_BUNDLE_VALIDATED_LOCAL_ONLY_NOT_AUTHORIZED`。

校验确认：role D0、28 个父日志、字典序、最新 revision 48；历史首个 D0 不在列表；所有 worker request、extraction request、control policy、worker argv、公式与 SHA 绑定一致；每个 extraction argv 中 `CUDA_VISIBLE_DEVICES=` 恰好一次且为空；control upload 有 84 个固定文件；cutoff `17:55+08:00`；最长证据路径 232 字符，低于 `<240`；没有服务器连接或数组读取。

## 4. 真实链路到 SSH 边界

测试 v2 SHA-256 `9edc2a08a0299546053fbd6f4cc1b2e8edbdbb3d8aed83dd18660907c243f733`；结果 SHA-256 `16c123cec9014afebedc21bcbf4ea888e37b52c3ecefdd1307f4770e8f1b9093`，PASS。

测试使用与真实 `BATCHES_ROOT/d0b05` 等长的目录，真实 gate v9、runner v4、driver v13、真实时钟记录和 policy 副本；只替换最终 worker SSH 的 `subprocess.Popen`。实际到达 `ssh.exe`、`shell=False` 边界。28 个父日志的完整 argv/SHA/CUDA 链均通过，真实 policy、plan 与权威 D0 账本未改变。

首次测试编排已创建证据根但没有产生最终结果；该历史原样保留。v2 使用新目录完整通过，不覆盖或把首次尝试记成 PASS。

## 5. 网格、容量和部分完成

执行请求中的冻结 `grid_points` 合计 22,214，来源为 SHA 固定 `parents.csv`，不是 extractor grid；`valid_anchors_provisional` 合计 18,687，也只是规划字段。实际工程验收必须从固定时间线重算 extractor grid，并逐父日志验证 `records + formal_exclusions = extractor_grid`。

预计物理读 `93,782,030,585 B`，read_bytes 硬上限合计 `129,311,358,976 B`。无额外等待时约 `7,483 s`。这些是规划量，不是保证；不保证 28 个或 8 个以上完成。

完整验收固定使用 `validate_full_batch_acceptance_v4.py`（SHA-256 `7e077fd39738b254d1d5f929537e62d5fdd57d1b560c32c2566ce2a2d7e8d067`）。cutoff 造成的未启动父日志保持 `NOT_STARTED`，runner 非成功退出且不得登记 batch PASS/FAILED；validator v4 对不完整批次 fail-closed，须保留证据、停下报告并另行决定。已进入 RUNNING 后失败则转 `FAILED_PRESERVED` 并停止全批。

## 6. 当前锁定状态

- execution request SHA-256：`2cb4e858b0b004b19c644af4d159a6fa6037a5fd89d14b3ae831290d4da286a9`；
- 全锁 init draft SHA-256：`3910d9732ee059f0352b21632bf389157971e2977d5ea03874e3de76e985a3d5`；
- occupancy window 名称仅预留为 `d0b05-hold`；尚未创建或占用；
- 尚未经过本批 Claude 有限复审；没有真实 policy 条目；服务器连接、control-upload、batch-extract、K、A4、训练均未授权。

本报告是工程准备记录，不是科学结论或执行授权。
