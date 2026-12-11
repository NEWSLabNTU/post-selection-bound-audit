# 全量工具 rchar v4 repair-v3 本地测试报告

状态：`LOCAL_TESTS_PASS / PENDING_ONE_CLAUDE_REREVIEW / NOT_EXECUTABLE`。

本轮没有连接服务器，没有读取真实数据、mini、DB、地图或已有数值数组，没有查询或使用
GPU，没有安装依赖，也没有修改真实 `execution_policy.json`。calib08 GPU v2 已由用户放弃，
没有重试。

## 1. 最终测试证据

### Windows

- 解释器：CPython 3.9.13，固定路径
  `C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`。
- 入口统一为 `-I -B`。
- 最终目录：`LOCAL_TEST_EVIDENCE_WINDOWS_ATTEMPT3`。
- `SUMMARY.json` SHA-256：
  `e916ee31a19dcb5283fc3dd5ae911abb34d027e23613d1d3707adb081c68c1fa`。
- 六套测试全部 return code 0；共 29 项，4 项明确为 Linux-only 跳过。
- Windows 实际覆盖：真实 driver v12 `run_batch` 越过 `validate_policy`；公式 pin 正负例；
  通用 GPU 四项本地门禁；两条真实 gate/runner 到 SSH 启动边界。

### WSL

- 解释器：`/home/thsxw/skillformer_envs/sf_server_cu128/bin/python`，CPython 3.9.25。
- 入口统一为 `-I -B`。
- 最终目录：`LOCAL_TEST_EVIDENCE_WSL_ATTEMPT2`。
- `SUMMARY.json` SHA-256：
  `f9a838d2824e82e8f5d755650dbe15f2f170adaa476a2d5ddc0fd3512fb7038f`。
- 六套测试全部 return code 0；共 29 项，7 项明确为 Windows-only 跳过。
- WSL 实际覆盖：完整包装链；真实 worker v12 → supervisor v10/v9 → 合成 extractor →
  receipt v4/v3 的 D0/A 链；公式 pin 正负例。固定 OpenSSH runner 的 gate/SSH 边界由
  Windows 覆盖，没有在 WSL 冒充覆盖。

## 2. 失败证据保留

- Windows ATTEMPT1 只有测试自身预期字符串写错；实现链已通过。修改测试后重新运行。
- Windows ATTEMPT2 在加平台边界前通过，但其测试文件 SHA 已被后续平台标注取代，故不作
  最终证据。
- WSL ATTEMPT1 的 Windows 固定路径测试在 Linux 启动失败；随后只给这些测试添加准确的
  Windows-only 标注，WSL 实现/包装链测试未放宽。

以上目录原样保留，未改写成 PASS。它们是测试编排/测试预期问题，不是生产执行失败。

## 3. 修复结论和诚实边界

- B1：当前 driver v12 SHA `a3d924ad…7812`；runner v2 SHA `e0a65a68…887f`。Windows
  测试使用真实 `run_batch` 和真实 `validate_policy`，worker 才是注入边界。
- B2：验收器 v3 SHA `b7201c1b…f49b`，从固定 SHA 的公式字节加载；改动公式字节的负例
  在验收逻辑前拒绝。
- 通用 GPU 工具不绑定 calib08，要求已批准且未释放的占用窗口和另一次单独批准；它只做
  汇总查询。测试只到 SSH 启动边界，没有实际 GPU 结果。
- policy→SSH 测试用的是真实 policy **副本**、真实 gate 和真实 runner；只替换
  `subprocess.Popen`，没有服务器连接。真实 policy SHA 始终为
  `37e9e7c99edff9321555ea5ee2282829d68b52ccb7da7e1eb20fde7a1f4ae5d6`。
- 受保护上传文件和七个服务器文件逐一重算 SHA，均与 repair-v2 相同。

## 4. 仍然锁定

本地 PASS 不授权 Claude 重审结论，也不授权上传、服务器连接、GPU 查询、真实提取、全量
批次、calib04、K、A4、loader、训练或科学结论。真实 policy 没有新条目或开放开关。
本包必须由用户转交 Claude 做一次包含新 GPU 工具的跨模型重审；若仍 BLOCK，按用户决定
停止并询问，不继续修复。
