# calib04 本地准备报告 v1

日期：2026-11-01。状态：`LOCAL_PREPARATION_COMPLETE_SERVER_ACTIONS_UNAPPROVED`。

## 1. 目标与身份

- 批次：`calib04`；角色：D0。
- 父日志：`2021.09.13.13.20.43_veh-45`。
- 冻结表身份：`pittsburgh` / `train_pittsburgh` / 12 个 DB 分片；`grid_points=683`，`valid_anchors_provisional=527`，`metadata_verified=True`。
- D0 账本 revision 4（SHA `72fbaed8b982766daa0b5b64f8b792f06f0287a298d1ee98b7636faea11d4b41`）中状态为 `NOT_STARTED`，没有 active attempt。

## 2. 构建过程

- 使用 Windows Python 3.9.13 的 `-I -B`，只在本地封套中显式加入已锁定工具目录，再调用未修改的 `prepare_scaleout_batch_v1.main()`；exit 0。
- 构建器 `prepare_scaleout_batch_v1.py` SHA `206e37917abf0222e4c848d0e121c64d79567907a070a081e91a67df1c7a93f3`；底层 builder v2 SHA `054f6a94ef69d7754bddef1e9757e226fb83f421705a4fa072603e331cbe6305`。
- 输入 spec 与批次内副本 SHA 均为 `0ad67c97e59e07d9dcfba86dfa8bf843d0e2aa7cf12fcf621cccbc6ce4f2e089`。

## 3. 固定产物

- plan：`4e8feed1d6ee91655536781f6599deb41e9bdaee7c44e2ea34f2428e6bf8541c`。
- control-upload 脚本：`299d387da2963abca7b3244ee693fae037581aa2c192d184e805bd852c70fd4b`。
- control-upload manifest：`184464a4b1f6d38f10469c1fcd4c37862a25eb453d0d36d8ef03c03c644865d7`。
- extraction request：`a14fd04578fe10631077eace6df17169b0f975d50009a9371049f8a02d6891ff`。
- control policy：`85576f9f06c811b607b59501468f5a73d9ededcd8772d329a5cec2b0c9efab29`。
- worker request：`e378386ffd2f6d7efec494d0549cf1080be93b1330c44084708ca12702ae8551`。
- init：`29ed43a8f2d7fbdeae32f799e2dbd18d43d2349288aa96d74a3990c2d65467d1`；init audit：`559baaa391cc7de481998a85a81c4bba7bee70205465e8f8da1ea3745a09bcfc`。

## 4. 资源和上限

- 12 个 DB 合计 `344,297,472 B`；Pittsburgh map `186,761,216 B`。
- `max_records=718`；提取请求 `max_seconds=840`。
- `fsize=112,197,632 B`；output cap `156,237,824 B`。
- rchar 上限 `2,661,105,664 B`；物理读上限 `2,678,542,336 B`。
- 地址空间上限 8 GiB；外层 parent timeout 1,080 s；闸门最多等待 1,800 s。
- CPU-only，`CUDA_VISIBLE_DEVICES` 为空；不用 GPU。

## 5. 时间与另一主线

- 本地保守计划建议最晚开始为北京时间 `2026-11-01 20:30:00`；plan 中 `21:30:00` 只是构建所需的占位边界，不是另一主线的真实安排。按 48 分钟退让和 5 分钟安全余量，驱动截止线为 `20:25:00`。
- 时钟记录在 `2026-10-31 23:06:26` 测得，24 小时有效期于 `2026-11-01 23:06:26` 到期。最坏 48 分钟执行窗到 `21:18:00`，control policy 到期时间为 `22:00:00`；二者分别早于时钟失效约 1 小时 48 分和 1 小时 6 分。
- 当前仅准备文件，没有新的占用确认或动作批准。动作一、动作二批准时都必须重新记录另一主线状态、担保来源、批准行安排和时间窗口；不得沿用 calib03 的旧确认。
- 超过 `20:25:00` 未启动时，本计划不再可执行。若已过 `23:06:26`，后续准备还必须先逐项批准服务器时钟重测。

## 6. policy

- gate v8 只新增 `scaleout_batch_calib04` 锁定条目；before SHA `a7266f34b5c88d40a36a9548c3c8ce015937007258a1187f45d71112ab23bfa9`，after SHA `0c6d339d2f1b3fae2e7b89115ccb592e37e2ec0e035dfeaeda4adedfb5032ddc`。
- audit 证明原 51 个条目完全相等；新条目 `execution_forbidden=true`，没有任何 true authorization switch。
- 本地准备没有连接服务器，没有读取真实/mini 数据或数值数组，没有安装或使用 GPU。

## 7. calib03 证据核对 trace 144

- Claude Opus 5.5（Anthropic）对 calib03 动作一、动作二和释放判断的限定范围跨模型证据核对为 PASS、0 blocking、4 non-blocking；会话不是 fresh。
- trace 144 response 与用户给出的原文件逐字节一致，SHA `4493f40fc74a25dcb6d67b3682d7e20d2e6ed3394ed36ea78832bafdb2cf3d60`。
- 该结论只是工程证据核对，不是工具完整代码复审，不是科学结论，也不授权 calib04 或任何服务器动作。

## 8. 本地复核

- 所有生成 JSON 均可完整解析；driver v11 的真实 `load_plan()` 接受固定 plan SHA，时钟记录校验 PASS，计算出的截止线为 `2026-11-01 20:25:00+08:00`。
- policy 的 calib04 条目保持 `execution_forbidden=true`、全部授权开关为 false；spec 输入和批次副本 SHA 相同。
- `control_upload.sh` 的本机 WSL `bash -n` exit 0。第一次从沙箱启动 WSL 被宿主 `WSL/E_ACCESSDENIED` 拒绝，脚本未执行；随后只对同一条本地、无网络的 `bash -n` 请求宿主权限后通过。两次都没有服务器连接。
- 动作一确切请求 SHA：`e91fec08f83392fcd3757629d20da25c6d2979fbd8158b3366bf0c982a237b02`。
- 动作二确切请求 SHA：`8cff708ac6d6d83d34c6f345191195fd71a96da85ad6fcfb56f68492bd70bc93`。
