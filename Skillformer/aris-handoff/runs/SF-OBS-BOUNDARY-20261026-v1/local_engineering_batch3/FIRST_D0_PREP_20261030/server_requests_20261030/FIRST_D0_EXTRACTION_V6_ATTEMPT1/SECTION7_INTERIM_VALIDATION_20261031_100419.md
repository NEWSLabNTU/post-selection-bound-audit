# 首个 D0 提取动作二：第 7 节中间验收

- 合同：`SF-OBS-BOUNDARY-20261026-v1`
- 动作：`first-d0-extract`，唯一尝试 1/1
- 时间：2026-10-31T10:04:19.2699542+08:00
- 状态：**远端命令退出 0，已上锁；正式验收待单独批准的只读回读**
- loader：**未授权**

## 已独立核对的事实

1. 用户确认另一主线无服务器动作，且下一次 preflight/launch 至少在 30 分钟后；本次只启动固定 argv 一次。
2. 固定输入 SHA 均匹配：执行请求 `296e2e5bb8780cddb67e3c0396da79781483ce95809aa10839ce259f8f8eafe2`，runner v6 `51bc68c19b22000b0e44514814585f216a3e63cec9990ddc14ce2af5d82d76a8`，提取脚本 v2 `71b89750f92644d500ecba32aadd6f975da3fb7c5192f25ce84810be661bbd93`，复审 084 回复 `89f6e6e49823c7333ea4012a713d1ec47890ac154e5ccbf96aff1d27f8cb1a51`。
3. 本机 runner 外层退出码 0；步骤 receipt 为 `returncode=0`、`transport_error=null`、`stream_complete=true`、`shell=false`，SSH stderr 为空。脚本以原始 9212 B 传输，流 SHA 与固定脚本一致。
4. 本机步骤耗时 37.609 秒。这是 SSH 包络耗时，**不冒充** GNU time 记录的受监督子进程墙钟时间。
5. 启动前压力为：`load1=2.01`、`MemAvailable=47113280 KiB`、I/O PSI `some avg60=0.05`、`full avg60=0.05`，四闸通过。
6. SSH stdout 返回 `ACTUAL_RECORDS=239`。请求上限为 248；差值为 9，但在读取 summary 前不把该算术差值冒充正式“排除数”。
7. 远端成功行位于脚本的内置断言之后。因此可确认脚本已检查并通过：v4 receipt schema、`status=completed`、leader exit 0、固定 S/M 与三项限额、`group_clear=true`、最终计量完整且无错误、无 early/final limit trigger、无 monitor error、`errors=[]`、未删除 partial、未重试、PID 复用风险披露、三项实际计量不超限；summary 为 v5/D0/单父日志、未读 A future 或 B、使用 `nearest_grid_v3`；summary 和双 manifest 存在且三个 `.pending` 不存在。
8. 远端运行目录为 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/runs/first_d0_extract_v1_20261031_attempt1`。SSH stdout 返回的工程证据 SHA：
   - supervisor receipt：`a1da6895b0edf710cad333aa07fb4d4e0b27cab9646b943cf4e77b9b08b92148`
   - 远端提取 stdout：`40041f202d47ce25e1eb46637c3785962da6c8857324073b099236d64632b7a3`
   - 远端提取 stderr：`d9467a5e5ae86f2f983cb11f176c3d91264da551ac72edd0b49d3897e5436567`
   - GNU time：`6df8e4b639824935804464eff1069fbff19529a273a23cefb5e4b290cdefd7f0`
   - preflight：`2686f759fe5e1e83b316f8d287666bace21efec5ef9f923b17cbf0c35266b399`
   - postflight：`a68688740d9589dde4cd84b75a561294c93714dceb0172185eb2c9b5753ecf4a`
   - supervisor exit code：`9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa`
   - hard limits：`188be76ce39812326bb38427767c9518aa5f3624f053fb75ec6ddfce42d22310`
   - next-preflight file：`19283d62bffc43bbec2764bc0379e596f849e350fd3f669dad0981bbc9f4e092`
   - output SHA 清单：`74b0bf077b02450c7da285283ffda87f19dbd4be520331ff7af9ccfe1846ac5f`
   - control SHA 清单：`afa92b38af87f35a8ce27d3071486090528500adad502f9a8ae34fa54c6d396a`
9. 固定 request 与脚本中没有 `data/h5` 或 `runtime` 路径；本次没有扩展到其他父日志或角色，没有使用 GPU。
10. runner 返回后、读取本地证据前已关闭动作二、服务器连接/写入、真实数据读取和正式提取开关；`execution_forbidden=true`。没有重试、清理或放宽。

## 仍缺、不得猜测的正式验收项

现有 SSH stdout 只给出以下文件的 SHA，没有给出其内容。未另行获批前不得增加第二次服务器连接，因此当前不能独立报告：

- summary 中的正式排除数及完整 summary SHA/字段；
- `final_cumulative.read_bytes`、`final_cumulative.rchar`、`final_output_bytes`；
- v4 receipt 中每个最终进程的 waitid/proc-io/wait4 记录及物理 I/O 一致性；
- GNU time 的最大 RSS 和子进程墙钟时间；
- postflight 的 load、可用内存和 I/O PSI；
- 双 manifest、输出 SHA 清单和无 pending 状态的独立回读核对。

## 结论与下一权限边界

本次只能登记为 `REMOTE_COMMAND_EXIT_ZERO_PENDING_SEPARATE_READONLY_ACCEPTANCE`，不能登记“首个 D0 正式完成”，也不能给该目录 loader 授权。下一步需要单独批准一次白名单、只读的工程元数据验收；不得打开 `.npy` 等数值产物做科学分析。
