VERDICT: PASS（读取一执行链交付复审，无 blocking）

这个 PASS 只针对执行链的交付。试跑的 upload、试跑的 read 和全量读取，各自都还要用户单独批准；全量请求的时间预算现在是 null，gate 会拒绝。

请求列出的 13 个原件 SHA 全部相符。reader v2 和 8 个生产模块都没有被改动。

## 实际走查（用真实的下一步输入）

1. **远端控制程序真的跑了一遍。** Codex 的测试里，远端程序只是替身，没有执行过。我在 WSL 里用 `sf_server_cu128` 的 python，按 runner 的原样命令（`nice` / `timeout -k` / `env -i` / `CUDA_VISIBLE_DEVICES=` / `-E -s -B -`，配置从 stdin 传入）执行远端控制程序的副本。副本只改了一处：固定写入根的父目录改指向 `/tmp`。DB 用合成 SQLite，D0/V0/A 各一个。
   - upload：门禁取样 2 次，约 30 s，`UPLOAD_VERIFIED`；10 个文件全部 mode 400。真实的 `runner.validate_result` 判 PASS。
   - read：reader 在 `RLIMIT_AS` 8 GiB 下导入 8 个生产模块成功，exit 3。返回 `MISSING_POSE_REQUIRES_USER`，D4 三个角色各缺 1 行，D2 有 4 行；`reader.stderr` 为 0 B。真实的 `validate_result` 判 `MISSING_POSE_REQUIRES_USER`。
   - 对同一根目录再上传一次：远端 `mkdir` 是独占的，报 `File exists`，`validate_result` 拒绝。
2. **真实的 BUNDLES_V3 plan 走 gate 和 runner。**
   - 四份真实 plan 都能通过 `load_plan`，其中 full 草案用的是 `concrete=False`。sanity 范围 6 个父日志、13 个分片，600 s；full 范围 352 个父日志、3,295 个分片。
   - 把 full 草案当作具体 plan 加载时被拒：`reader time limit is not concrete`。
   - 在 policy 副本上用真实 sanity upload plan 走了 init → open。open 用的批准基于 template 填写，绑定真实的 t8c1102b 时钟记录和 T8 五项字段。runner 走到 `ssh.exe` 的 `Popen`，参数为 `shell=False`、stdin 用 PIPE；payload 112,840 B。远端命令里有 `CUDA_VISIBLE_DEVICES=` 和 `-E -s -B -`。随后 close，状态变为 `CLOSED_PENDING_RESULT`，再次 open 被拒。
   - 记录目录我重定向到了 scratchpad。真实路径长 127 字符。全量 upload 的 base64 约 1.24 MB，低于 2 MiB 上限。真实 policy 没有变。
3. Codex 的 7 个测试我复跑了，用 `python -I -B test_k_read1_execution_v1.py`，7/7 OK，exit 0。

## 必审项对照

1. **一次性 gate：成立。** 用固定 SHA 的 gate v8 writer。init/open/close/record-result 按动作分开，每个动作只尝试一次；read 前要求同一根目录和 spec 的 upload 已登记 PASS；close 之后不能重开；record-result 必须在 close 之后。
2. **共存字段和时钟：成立。** open 时和 SSH 边界前各核一次 evidence v1 的五项字段，T8 JSON 固定。时钟测量须在 24 小时以内，server 和 local 的 expiry 用 offset 换算，误差 ≤1 s；runner 再扣掉 RTT、30 s 漂移和 300 s 余量。
3. **负载门禁：成立。** 阈值、30 s 取样、连续两次通过、1,800 s 等待都和现有链一致，并且在建目录、读数据之前执行。runner 会用固定 SHA 的远端代码重算每个样本的 flag。
4. **写入和读取范围：成立。** 白名单正好 10 个文件，远端逐个回读 SHA。写入限定在自己的新目录里，该目录的父目录固定为工作目录；DB 路径限定在 extracted 下；控制程序通过 stdin 传入。没有 B、GPU 或另一主线路径。
5. **大小上限和 exit 3：成立。** stdout、stderr 流式读取，超出上限就 kill；回传数据核对声明大小、base64、SHA，落盘后再核一次 SHA。exit 3 单独成一种状态。SSH 失败时服务器时刻记为不可得。
6. **两份请求：成立，内容可审。** full 草案的预算是 null，会被阻断；外推方法按分片和帧两种算法取较大值，并注明了冷缓存、暖缓存和 T8 争用。
7. **测试：成立。** 只替换了 `Popen`。测试没有执行远端程序这一点已在报告中写明，我用上面第 1 项补上了。
8. **提权：成立。** 只对两条 runner 命令分别申请提权；METHOD.json 不冒充外层审批记录。
9. **没有越权：成立。** reader、8 个模块、K 和过滤规则、统计方法、合同与预注册、读取二的范围都没有改变。

## Non-blocking（只登记）

1. Codex 的测试把合成记录写进了真实记录根 `local_engineering_batch3/KR1/`（目录名形如 `k_read1_t…`）。名字和真实条目 `sup/sur/fup/fur` 不冲突，但合成证据和真实证据混在同一目录里，以后建议把测试记录放到 `test-evidence`。
2. 我的 WSL 走查用的是本机 WSL 内核的 `/proc`。服务器上的 PSI 和 rlimit 行为只能等试跑时确认。之前批次已经在服务器上用过同样的 PSI 门禁。
3. 全量预算等试跑实测后，要另存新版本的 spec、plan 和请求，并重新做一次复审。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，Claude 家族。作者是 Codex，属于 cross-family。会话不是 fresh。

**没有做：** 没有连接服务器，没有读真实 DB、数组或排除文件，没有改真实 policy，也没有初始化真实条目。WSL 和 scratchpad 里的临时文件已经删除。没有用 GPU，也没有运行 K、A4 或训练。
