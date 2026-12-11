# E v0.12：D/C 接口修复

仅修复 D v0.25 提出的 tiny 绑定和 C v1.8 兄弟目录映射两项。v0.11 保留。原生 AutoBot 预处理、HDF5 限额包装器、共享预占、checker、退出码及 HELD 处理均沿用 v0.11。代码差异见 `WRITER_DELTA_FROM_V011.patch`。

## 调用方式不变

```text
unitraj_cu128/bin/python -B DEPLOYED_E/code/run_dynamic_autobot_sample.py --plan ACTUAL_PLAN --plan-sha256 FULL_SHA256 --batch-id isolated-tiny-01 --reservation-token TOKEN
```

D 每批调用一次；第二批使用 `isolated-tiny-02` 和另一个全新输出目录/token。仍是 D 先经现有隔离 scheduler RPC 预占，再把 token 传给 E；E authorize/commit，失败尝试 hold。没有新增 `--request`/`--result` 参数，也不改变为 E 再 reserve 一次。D 的参数和回执适配层需遵循本实际接口，而非早期 proposed contract。

CLI 返回码继续为 0=PASS且commit成功、1=写入/checker失败并尝试HELD、2=写前校验拒绝。若 D 已预占而得到 2，D 必须保留/标记该预占，不能自动关闭或重试。无有效回执或信号退出仍按结果不确定处理。

## 精确 tiny 分支

计划仍必须 `mode=REAL_SNAPSHOT_ISOLATION`，并保持所有生产授权字段 false。新增 `cohort_kind`：

- `FORMAL_20`（缺省）：沿用固定 D v0.24 SHA 及每批 sample/A/identities/AutoBot table 的严格校验，tiny 不可冒充任何正式批次。
- `REGISTERED_TINY`：只接受本包登记的 `isolated-tiny-01`、`isolated-tiny-02`。新增 `registered_tiny.source` 和 `registered_tiny.registry` 两个 `{path,sha256}` 绑定；SHA 在代码内固定。

原始名单是字节不变的 D v0.5 `tiny_test_batches.json`，SHA256 `0d5ae773555cb97b2939fcc0bdb65bc98979e0203e2cb6f623a26c390b69b096`。本包 registry SHA256 为 `98718f760aeb38eb0bf742d8758f29ca84fa22807bb2979b7ad3fadf33c2e051`。

`config/registered_tiny` 下提供两批可直接重定位的 sample.json、identities.json、autobot_expected.json，其完整 SHA 在 REGISTRY.json 内。四个原始身份、顺序、anchor token 和目标 ID 全部保持原样；sample 只补入从固定 A 同一行读取的 `model_timestamps_sha256`，让现有修正 checker 验证 C 的实际 conversion_binding。没有填入或猜测 start_token。

| 批次 | 逐锚点目标数 | 总目标 | ego 训练目标 |
| --- | --- | --- | --- |
| isolated-tiny-01 | 7、35 | 42 | 2 |
| isolated-tiny-02 | 29、7 | 36 | 2 |

使用 `config/runtime_tiny.template.json`。其中两批文件 SHA、六个代码 SHA、A/read-config SHA 和逻辑/预占字节已填写。D 只重定位路径，填真实 C products 的 SHA、隔离账/源码 SHA、新 H5 输出目录，再将 `replace_before_run` 改为 false 并计算最终计划 SHA。任何改过的 sample/identities/expected bytes 都会失败，即使同时更新了调用侧 SHA。

## 完整 batch artifact root

每批必须新增 `batch_artifact_root`，值为 C dispatch 的完整 batch 输出根，由实际运行计划 SHA 绑定。例如：

```text
batch_artifact_root = /.../isolated-tiny-01
scenario_root      = /.../isolated-tiny-01/index
mapping[name]      = ../recordings/000000/scenarios
```

reader root 保持 C 返回的 `index`；不复制场景、不改 C mapping。writer 先校验完整 artifact root，再规范化 manifest、conversion_binding、dataset_mapping 及场景物理路径。规范化后的 mapping 文件必须与哈希绑定的 manifest 文件完全相同且位于 artifact root 内。合法 `../recordings/...` 允许；artifact root 外拒绝。路径各级的 symlink、Windows reparse/junction，以及多硬链接文件均拒绝。旧的平铺布局可将 `scenario_root` 与 `batch_artifact_root` 设为同一个根；不得将宽泛项目根代替实际 batch 根。

## 回执增量与验收

结果 schema 保持 `task-e-dynamic-autobot-result-v1`，只新增 `cohort_binding`（分支、source/registry 或 formal SHA、tiny request identity SHA/目标数）及规范化 `batch_artifact_root`。原有 `checker_returncode`、完整 checker 证据、limits、commit/hold 和真实退出码保持不变。

11 项原有回归测试通过；11 项接合测试通过：合法兄弟路径、manifest 越界、mapping 越界、错误 tiny SHA、篡改文件/身份、两批 A 目标 42/36、正式 20 批原绑定、tiny/正式模式互斥、非法链接状态拒绝。路径与越界测试使用本机真实临时文件；symlink/hardlink 拒绝使用合成 lstat/stat 状态，Windows 沙箱不允许创建测试链接。未连接服务器，未写原生 H5。

D 的四锚点真实 E2E 仍须验证 fileobj driver 与部署环境；本交付没有声称其已通过。v0.11 的生产模式限制继续存在，未来正式生产 approval/envelope 契约未在本轮实现或授权。
