# calib07 本地准备报告 v1

日期：2026-11-01。状态：`LOCAL_PREPARATION_COMPLETE_SERVER_ACTIONS_UNAPPROVED`。

## 1. 目标与身份

- 批次 `calib07`；角色 V0；父日志 `2021.06.12.11.48.53_veh-35`。
- 冻结身份：Las Vegas / `train_vegas_3` / 24 个 DB 分片；`grid_points=1140`、`valid_anchors_provisional=1013`、`metadata_verified=True`。
- V0 ledger revision 4 SHA `081bf416e9c232b9c1fb3a7ea50540f34fd3c4a50f76fff3caf6c31c411c842c` 中目标为 `NOT_STARTED`，无 active attempt；2 个父日志已工程接受，131 个仍未开始。

## 2. 本地构建与固定产物

- Windows CPython 3.9.13 本地运行未修改的 `prepare_scaleout_batch_v1.py`（SHA `206e37917abf0222e4c848d0e121c64d79567907a070a081e91a67df1c7a93f3`），exit 0；未连接服务器。
- spec 输入与批次副本逐字节相同，SHA 均为 `ab2c0321a61a8c51bdc997a4b34934b570be4d1b57de0c5caa91965aeaaa7792`；plan SHA `6625b32d9bcb1fef7cac562a04940379e43a7162591d2210bd96352d7ffa8432`。
- upload script / manifest SHA：`2da2032741d64bd7f0fa645226985b842473a3d36b76842b776d03ff688f513d` / `493b217bd74c4f4e386b4333a95cac8e579bdf3493e8ddb41db743044adee25d`。
- extraction / control policy / worker request SHA：`c25eb24cb8adb7bd15ba914756d13d807ccb956c6ddf9686039117191c5992ed` / `7aea2487e894339738f533ee1795aaa0c2080f39dced7494125ce858ea00c9b2` / `1218acc2b23a0ebc1382c5641ba3aa4289beb7e84444fe6dc1b35f0dcdef769d`。

## 3. 单独资源风险

- DB `3,168,514,048 B`，map `523,767,808 B`；24 个分片和 3.17 GB DB 对共享磁盘的负担明显高于前六个校准父日志。
- 当前硬上限：max records `1197`、fsize `185,597,952 B`、output `258,998,272 B`、physical read `5,839,765,504 B`、rchar `15,305,998,336 B`、地址空间 8 GiB。
- 规划：物理读 `3.69–5.01 GB`，活跃提取 `60–180 s`，最大 RSS `1.16–2.24 GiB`，输出 cap 占比 `66.97%`，rchar 三模型占比 `32.93% / 69.92% / 81.25%`。
- 六点样本不足且目标远外推，没有模型被选择；现行公式不改，实际超限失败关闭。详细报告 SHA `3546f31654b8977f7e0a8593991a296563a4c18a43a42e6d2468818488233c90`。

## 4. 时间和占用

- 批准后 4 分钟内启动，否则须重新确认和批准。
- 最晚开始 `20:30`，驱动截止 `20:25`；`21:30` 是 plan 占位，不是另一主线真实安排。
- 最坏 48 分钟窗口到 `21:18`，control policy `22:00` 到期，均早于时钟记录今晚 `23:06:26` 的失效点；仍须在每次批准时确认时钟未过期。
- 占用担保来源按批准时事实逐字记录。动作一通过后不释放；占用保持到动作二结束并按通用请求 v4 第 5 节作出释放判断。释放不使用“残留查询”，不自动连接服务器。

## 5. policy 状态

- gate v8 只新增全锁 `scaleout_batch_calib07`：policy `0d3152b54112a6e0d5274da79e74f625b20629e868df7e72fa801cee00216512` → `c20fe99e135040813fde9b0c0d0c746a8a9e561ad35412e4067a20f146e7af36`。
- init audit 显示其他 54 个顶层条目相等；calib07 没有 true authorization switch，`execution_forbidden=true`。calib04 继续锁定。
- calib07 下 10 个 JSON 全部可解析；driver v11 的真实 `load_plan()` 接受 plan，时钟在检查时仍有效；24 个 DB 的本地登记字节求和为 `3,168,514,048 B`。
- `control_upload.sh` 首次本机 WSL 启动被受限宿主以 `WSL/E_ACCESSDENIED` 拒绝，没有运行 shell；随后只对同一条本地、无网络的 `bash -n` 语法检查取得宿主权限并 exit 0。脚本正文未执行，未连接服务器。
- 动作一和动作二请求均为 `UNAPPROVED_DO_NOT_EXECUTE`；本轮未执行服务器动作、读取真实/mini/数组、安装或 GPU。

## 6. calib06 后续记录

- Claude 对 calib06 动作一、动作二和释放判断的限定范围 cross-family 证据核对已归档为 trace 147；回复与源文件逐字节一致，SHA `83ca55de2c7bc073c2d9bc187995524ee1fccee85fa4b00eb76f2241100b48f0`。审查者自报 Claude Opus 5.5 / Anthropic；会话不是 fresh；不是完整工具代码复审或科学结论。
- `calib06/RELEASE_RECORD.md` 已记：calib06 已恢复给另一主线批准行，确切时刻没有记录。
- veh-53 的 `436` 条记录与 lidar 代理 `431` 相差 `+5`；带内点也为 5，但其他父日志存在带内点而没有记录差异，故原因未知。这不修改 K 规则、不算逐条比较；用户当前不把它认定为“差异明显”，K 冻结前逐条比较仍保留。
