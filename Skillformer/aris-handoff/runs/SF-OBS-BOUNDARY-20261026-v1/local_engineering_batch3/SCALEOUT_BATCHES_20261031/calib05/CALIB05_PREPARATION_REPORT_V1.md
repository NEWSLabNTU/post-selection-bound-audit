# calib05 本地准备报告 v1

日期：2026-11-01。状态：`LOCAL_PREPARATION_COMPLETE_SERVER_ACTIONS_UNAPPROVED`。

## 1. 目标与身份

- 批次：`calib05`；角色：D0；父日志 `2021.09.10.15.00.33_veh-45`。
- 冻结身份：Pittsburgh / `train_pittsburgh` / 8 个 DB 分片；`grid_points=369`，`valid_anchors_provisional=205`，`metadata_verified=True`。
- D0 账本 revision 4 SHA `72fbaed8b982766daa0b5b64f8b792f06f0287a298d1ee98b7636faea11d4b41` 中为 `NOT_STARTED`，没有 active attempt。

## 2. 构建与固定产物

- Windows Python 3.9.13、`-I -B` 本地调用未修改的 `prepare_scaleout_batch_v1.py`（SHA `206e37917abf0222e4c848d0e121c64d79567907a070a081e91a67df1c7a93f3`），exit 0；底层 builder v2 SHA `054f6a94ef69d7754bddef1e9757e226fb83f421705a4fa072603e331cbe6305`。
- spec 输入与批次副本 SHA 均为 `28cb8633fd1b4c75b52baf166b642e0ec85ea4a2e77e327149491dafc3bcb937`；plan SHA `1dd29c38fb361796e12381fe1e7f65b12a7b1f1d36b31d6ef3635a2f03de1be4`。
- upload script / manifest SHA：`68296ae8974328631ddf03dcdb5d9a159998ea5dc622c2b5faea317f7e2f85e5` / `db580fcde7189cfb7d90bd48092e11d013f0e69d42ea68298811a40a7592ff0f`。
- extraction / control policy / worker request SHA：`2ff2561c3acf772a6e44f439f6bb08e0efddd53510e1111e6e0d9ca657d9113a` / `f4f33e68ecac6389d3a4e8740fddaae7fdf94cbeb1468dd09cc763e1fdb3e67b` / `b207ece33840abf5970652defeef120eda4e7de8845eb7e5faa4c2d6d4c0988b`。

## 3. 上限与四点风险提示

- 8 个 DB 合计 `123,047,936 B`；Pittsburgh map `186,761,216 B`。
- `max_records=388`；fsize `60,817,408 B`；output cap `85,983,232 B`；rchar `1,776,107,520 B`；物理读 `2,457,292,800 B`。
- 四点三个模型给出的 rchar 比例约 `0.609 / 0.634 / 0.670`。calib05 的记录数和分片字节仍超出四点训练范围，因此只作较低风险候选提示，真实超限照旧失败关闭。
- 五点重估计划已固定；只有 calib05 工程验收通过后才加入第五点，不预写结果、不改公式。

## 4. 时间、占用和修正后的请求文字

- 批准后 4 分钟内启动，否则重新确认和批准。
- 最晚开始 `20:30`，驱动截止 `20:25`；`21:30` 明写为 plan 占位，不是另一主线真实安排。
- 占用担保来源按每次批准时事实记录；动作一成功后不释放，占用保持到提取结束。
- 提取结束后的释放只按通用请求 v4 第 5 节；不自动新增服务器动作。
- 最坏 48 分钟窗口到 `21:18`，control policy `22:00` 到期，时钟记录 `23:06:26` 失效。

## 5. policy 与边界

- gate v8 新增全锁 `scaleout_batch_calib05`；before SHA `0c6d339d2f1b3fae2e7b89115ccb592e37e2ec0e035dfeaeda4adedfb5032ddc`，after SHA `ee3c81c8f89ccbaf5e72041a9696a144cd77931477d1487ecd753825d4784f44`。
- audit 显示所有既有条目相等；calib04 条目值未变且仍 `execution_forbidden=true`。calib05 没有 true authorization switch。
- calib04 文件和锁定条目全部保留，未批准、未删除。
- 本轮没有连接服务器、读取真实/mini 数据或数组、安装、使用 GPU 或批准任何动作。

## 6. 本地复核和请求 SHA

- 所有 JSON 可解析；driver v11 的真实 `load_plan()` 接受 plan，时钟仍在 24 小时有效期内，计算截止线为北京时间 `20:25:00`。
- calib05 `execution_forbidden=true`、全部授权开关 false；calib04 条目值在 gate init 前后完全相同并保持锁定。
- `control_upload.sh` 的本机 WSL `bash -n` exit 0。第一次从沙箱启动 WSL 被宿主 `WSL/E_ACCESSDENIED` 拒绝，脚本未执行；随后只对同一条本地、无网络语法检查请求宿主权限后通过。没有服务器连接。
- 请求文档扫描确认没有旧的查询措辞；释放只引用通用请求 v4 第 5 节。
- init / init audit SHA：`29787f97af830e681b0252072e0b852f2990eb440fd3efa2daac789f972cb8ec` / `78b51608db5f14bbab3e6f8c9628ba8bbd957d204a2a2962ce1b8017047cdaae`。
- 动作一请求 SHA：`5cb969efa478960ba69902abdecab69c19087f3c98555be882dd523a72b1b089`。
- 动作二请求 SHA：`237a4433b532982a2ec6c0b3a5a585e8659d9d807bdb241846da86613a68f986`。
- 五点重估计划 SHA：`2772c1a7b88b4faf6cd1c59045ef71d61d8e221fa01278c2e223a7f349a21894`。
- 四点脚本本地复核 SHA：`96d14a3b5542de5a89c33057d7cd887890aab3ed067012f21292778dd26888ca`。
