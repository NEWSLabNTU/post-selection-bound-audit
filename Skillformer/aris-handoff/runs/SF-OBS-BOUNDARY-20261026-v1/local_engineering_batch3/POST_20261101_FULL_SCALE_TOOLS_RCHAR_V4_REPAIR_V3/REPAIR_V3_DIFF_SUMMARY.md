# 全量工具 rchar v4 repair-v3 变更摘要

状态：`LOCAL_ONLY / PENDING_CLAUDE_REREVIEW / NOT_EXECUTABLE`

本轮只实现用户指定的三个修复面和两条本地真实 gate/runner 边界测试。旧文件、复审
回复和失败证据均保留；没有连接服务器或修改真实 `execution_policy.json`。

## 1. 复审 159 B1

- `formal_scaleout_driver_v12.py`
  - 前版 SHA：`34195a65d57cc6448eb796e7f665b7fae106329a449994fdef978a6c488b938f`。
  - 当前 SHA：`a3d924ad7c95a082730169ec3eada07edfc30ce7aef1fb256bafa194edd57812`。
  - 唯一语义改动：校验并加载 v11 字节后执行 `_v11.__file__ = __file__`，使继承的
    `validate_policy` 按 driver v12 身份核对。
- `scaleout_batch_runner_v2.py`
  - 前版 SHA：`834e45952be3fb0c2a5a98a42158d8e59adb867ce90b458e2c661e3311ef2a60`。
  - 当前 SHA：`e0a65a684c4c027233b2f57e1c2dee735a70ddc34f52fef7fbbf5f6d815d887f`。
  - 只更新固定的 driver v12 SHA。
- `test_scaleout_rchar_v4_repair_v3.py`
  - 当前 SHA：`68d379b012ab4e660657b95cb8f5a43765fd9b581bc04efd1ee96335cd4f3a2f`。
  - Windows 上用真实 v12 `run_batch`、真实 `validate_policy` 和 v12 SHA 运行；worker
    注入为合成实现。测试不是只到 import 或替身 driver。
- 上传请求 v2 只更新第 3 节的 runner/driver 本机绑定和准确表述；七个服务器文件及上传
  控制文件没有改变。

## 2. 复审 159 B2

- `validate_full_batch_acceptance_v3.py`
  - 前版 SHA：`ceaa9ec19d60bfdf2aac7fec5e324d0fe174569545d62dcb00118c1d914781e7`。
  - 当前 SHA：`b7201c1b93a5fd1e8d95bdce96a6735f3b9b49b616b840f54015e745acbff49b`。
  - 不再按模块名普通 import 公式；先读取并核对固定 SHA
    `ceb1e253648d410ae567c7c006541b7aa0b8c5733681c48d8cb0ea3d79c954a6`，再只从已核对
    字节 `compile/exec` 加载。
  - 正例证明固定字节被加载；负例证明公式字节改变时在验收逻辑前拒绝。

## 3. 通用只读 GPU 状态 v2

旧 calib08 runner、gate、请求和本机拒绝证据均保留。新增文件：

- `readonly_gpu_status_runner_v2.py`：
  `31b9d0fc52994fac2dc808a67a4f015c661ce5452375044266a64b87eb57ac13`；
- `update_readonly_gpu_status_gate_v2.py`：
  `444b351d4835d9d9277a1d17b6115c2813d9251fe4af5ac9bf7d55583d337041`；
- `gpu_status_readonly_v2.sh`：
  `61cb6f5dcd485e0ad8c71ee8b609dbaf876203a6fdce73a56b113e092452326c`；
- `READONLY_GPU_STATUS_EXECUTION_REQUEST_V1.md`：
  `55d6d2d362c20c1e1552d8e3add8237246ef5b668d4d4475039f9a7a52e47881`。

新动作不绑定 calib08。它只接受用户已批准、亲自担保且尚未释放的非空
`occupancy_window_id`，还须为 GPU 动作另行逐字批准。runner、request、script、review
SHA 与 policy/approval 必须一致；只查询 GPU 汇总字段，不查询进程明细。真实 policy 在
重审 PASS 前没有初始化新条目。

## 4. policy 到 SSH 启动边界

`test_policy_to_ssh_launch_boundary_v1.py`
（SHA `e55615c799ab7968d5573cb401a1d9dc36040414ce2eac6157925777d27ccac9`）在 Windows
policy 副本上：

1. 对 rcharv4tools control-upload 使用真实 gate v8 `init/open`、真实 runner v2、真实
   control script/manifest/plan，只把 `subprocess.Popen` 的 SSH 启动替换成哨兵；
2. 对通用 GPU 使用真实 gate v2 `init/open` 和真实 runner v2，同样只替换 SSH 启动；
3. 两条链都走到 SSH argv/stdin 形成处，再用真实 gate `close`；不连接服务器，不碰真实
   policy，不使用替身 runner 或替身 driver。

## 5. 明确未改变的文件

以下 SHA 与 repair-v2 完全一致：

- `control_upload.sh`：`599228b0b437d9aeed4717190d62b8b029563761f184d89e1b23c70b8fbcdc2b`；
- `control_upload_manifest.json`：`f8bf004b5ef5bf391e9bef7b9457d71a68448303c7d1f33285c8c06ff1428f3c`；
- upload-only `plan.json`：`a0320113c4e863f590ea3ad0d4a140936e0cc00533c0a6fb85c8b43e09f9de41`；
- 七个服务器文件：formula `ceb1e253…54a6`、worker v12 `e385043c…4132`、worker v11
  `f59a2208…cef4`、supervisor v10 `8c4061c1…d154`、supervisor v9 `16b4fb05…8ffe`、
  receipt v4 `4c226983…d863`、receipt v3 `8fe86a59…beab`。

没有修改任何门槛、物理读公式、I/O PSI、超时、角色、提取器或既有服务器文件。
