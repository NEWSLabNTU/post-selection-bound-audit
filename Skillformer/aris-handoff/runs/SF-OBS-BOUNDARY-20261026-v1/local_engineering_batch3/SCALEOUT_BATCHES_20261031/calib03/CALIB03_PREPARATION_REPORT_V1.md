# calib03 本地准备报告 v1

日期：2026-11-01。状态：`LOCAL_PREPARATION_COMPLETE_SERVER_ACTIONS_UNAPPROVED`。

## 1. 目标与身份

- 批次：`calib03`；角色：D0。
- 父日志：`2021.09.30.20.55.20_veh-44`。
- 冻结表身份：`pittsburgh` / `train_pittsburgh` / 3 个 DB 分片；`grid_points=181`，`valid_anchors_provisional=58`，`metadata_verified=True`。
- D0 账本 revision 2（SHA `12376e0704a0b0b79dcbc5a28accaf7cea42b9915119ff08af129d0087f50d8b`）中状态为 `NOT_STARTED`，没有 active attempt。

## 2. 构建过程

- 第 1 次本地启动在导入阶段失败，未创建批次、未改 policy；见 `PREPARATION_ATTEMPT1_IMPORT_FAILURE.md`。
- 第 2 次仍使用 Windows Python 3.9 的 `-I -B`，只在封套中显式加入已锁定工具目录，再调用未修改的 `prepare_scaleout_batch_v1.main()`；exit 0。
- 构建器 `prepare_scaleout_batch_v1.py` SHA `206e37917abf0222e4c848d0e121c64d79567907a070a081e91a67df1c7a93f3`；底层 builder v2 SHA `054f6a94ef69d7754bddef1e9757e226fb83f421705a4fa072603e331cbe6305`。
- 输入 spec 与批次内副本 SHA 均为 `10e270ba82e5568a8404f4c4c782ac8d88abad4a0b8b638cb58cd691e61da7b4`。

## 3. 固定产物

- plan：`74ee017554b719508c48466428454ce7af33fda2c71ecfcb8d4240ec86a7dc73`。
- control-upload 脚本：`cfd4b0f94c12a14b0fef27f896c1b973f4e495bb96a012f73c930adb08bdd2b2`。
- control-upload manifest：`d2c78f6e22918dba914b50a4a85d7212048598e0a59adc8a2b4bdebc87043296`。
- extraction request：`74ea903d1ac30546fdfb907fd500109b09b098a894cebfde9893b4cf0ecaca01`。
- control policy：`c98c21cc154cd475e63cc171b145d5fa06b783289ef26956ed44149cb7061f5c`。
- worker request：`b0eefcdc701301ad71c557132ef36676c631465d21ec1b3e9231b2d01625068c`。
- init：`edebcb6be6b81f8fd4f76d35b06be06bb9d64de8803bb048eb9a784c6bd05409`；init audit：`129286a95edaee5eab6e9a5cb26608006d85323956da31a37f379bc3a9da83b2`。

## 4. 资源和上限

- 3 个 DB 合计 `22,495,232 B`；Pittsburgh map `186,761,216 B`。
- `max_records=191`；提取请求 `max_seconds=840`。
- `fsize=30,408,704 B`；output cap `42,991,616 B`。
- rchar 上限 `1,373,896,704 B`；物理读上限 `2,356,740,096 B`。
- 地址空间上限 8 GiB；外层 parent timeout 1,080 s；闸门最多等待 1,800 s。
- CPU-only，`CUDA_VISIBLE_DEVICES` 为空；不用 GPU。

## 5. 时间与另一主线

- 计划建议的最晚开始为北京时间 `2026-11-01 20:30:00`，建议的下一次主线动作边界为 `21:30:00`；按 48 分钟退让和 5 分钟安全余量，驱动截止线是 `20:25:00`。
- 时钟记录在 `2026-10-31 23:06:26` 测得，24 小时有效期于 `2026-11-01 23:06:26` 到期。计划截止线、最坏 48 分钟执行窗和 control policy 的 `22:00:00` 到期时间均早于时钟失效点。
- 上述时间只是待用户确认的保守计划。若用户不能确认另一主线在释放前不启动、不连接，或不能确认对应 20/60 分钟窗口，本批次不得运行。
- 超过 `20:25:00` 未启动时，本计划不再可执行；不得用过期时钟记录。需要继续时另行本地准备，若已过 `23:06:26`，还必须先逐项批准服务器时钟重测。

## 6. policy

- gate v8 只新增 `scaleout_batch_calib03` 锁定条目；before SHA `b3651a45be010b48ad6548f4eafd960a2af0e28b9193f963eddbb886e8d2a76c`，after SHA `bb6e53edf1e262522c1a3a5641bb49493b3aeea03563b423a75a8e06ec2b2610`。
- audit 证明原 50 个条目完全相等；新条目 `execution_forbidden=true`，没有任何 true authorization switch。
- 本地准备没有连接服务器，没有读取真实/mini 数据或数值数组，没有安装或使用 GPU。

## 7. 复审 143 的关系

本批次是 D0 提取，不调用 A lidar filter。复审 143 的 PASS 仍只限独立过滤模块和合成数据，不把过滤器视为可用。R1–R3 留到 K 集成并另做跨模型复审；真实过滤发生匹配偏差时必须停下问用户，不放宽容差。

## 8. 本地复核

- plan、请求、policy、worker、manifest、spec、init 和 audit 均可完整解析为 JSON。
- driver v11 的真实 `load_plan()` 接受固定 plan SHA；真实时钟校验在复核时 PASS，计算出的截止线为 `2026-11-01 20:25:00+08:00`。
- `control_upload.sh` 的本机 WSL `bash -n` exit 0。第一次从沙箱启动 WSL 被宿主 `E_ACCESSDENIED` 拒绝，脚本未执行；随后只对同一条本地、无网络的 `bash -n` 请求宿主权限后通过。两次都没有服务器连接。
- 动作一确切请求 SHA：`3890a0e8d7fb6d85eb11eb12197b6a8ea18f6b3130e5f4bcd48f9d802f1bab40`。
- 动作二确切请求 SHA：`5aff265312236237c471a4cdb59d1685db7d09ef7daddc295fb4c420a224b21e`。

## 9. 用户占用确认与 v2 请求

- 用户确认另一主线当前没有服务器任务；本次占用由用户本人担保，另一主线没有自行确认；在执行者通知释放前，用户不给另一主线服务器批准行，到时间不算释放；记录时距下一次 preflight/launch 至少 60 分钟。
- 用户明确说明这些只是确认、不是动作批准。原话逐字写入 `HOLD_TEXT.txt`，SHA `441de51dcfbb81ff70f934629920986d8f85ce563b258b30619bcdcb1f62de4e`。
- 动作一 v2 请求 SHA：`c070d2186aa6f74cf4c461b82e01d7dd6390649cb428e1ada996fd07a8784523`。
- 动作二 v2 请求 SHA：`2cb6d8cf85a60471da1d24f3f05b39541121677fcd42b7b37b11baebc63e0975`。动作二仍须在动作一 PASS 后重新确认当时的 60 分钟窗口并单独批准。
- policy 未改，仍为 `bb6e53edf1e262522c1a3a5641bb49493b3aeea03563b423a75a8e06ec2b2610`；全部 calib03 操作开关关闭。
