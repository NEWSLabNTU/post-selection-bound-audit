# K 方案 B 有界夹逼敏感性：本地实现与测试报告 V1

状态：`LOCAL_IMPLEMENTED_REVIEW_PENDING_NOT_EXECUTABLE`。本报告不表示敏感性检查已在真实数据上运行，不表示 K 已冻结，也不授权服务器、policy、A4、GPU 或训练。

## 1. 用户决定和不变量

用户决定原文：

> 批准按方案 B 做有界夹逼敏感性检查；不改变注册 K 规则，检查通过后仍须由我明确冻结 K。

实现保持原注册候选、`n_min=30`、seeds 0–4、seed0 中心、1000 轮、父 cell 等权 ARI、90% 含空 cell 占用和最小候选退路。注册 proxy 分支仍是唯一主结果；完整 A input-only 只生成诊断上界。任一输出均固定 `actual_K_frozen=false`。

## 2. 实现

- `formal_k_bracket_v1.py`（SHA `b82345c0677f58a00ab3013f0f543e6b89ec44bad690cb4631aca91a6a75d3ca`）：单次流式提取完整 A 特征和 proxy 子集特征。逐候选只拟合一次 D0；两个人口分配到相同中心。注册主结果使用与 `formal_k_select_v3` 相同的选择逻辑；诊断在首个 K 不同或最小候选无效层停止。
- `k_select_worker_v3.py`（SHA `f81c8136d8b46bdfb9df9ecfd399aaffc4636997284c59c350aa6b01ab04fd64`）：复用原 catalog→receipt→manifest→INPUT_SPEC、固定 A timeline/filter、boundary v6 与 run v6；不新增 DB、B、targets、exclusions 或 GPU 入口。回传 `GO_REQUIRES_USER` 或 `STOP_REQUIRES_USER`，从不冻结。
- `k_select_common/gate/runner/remote_v3`：分别 SHA `fb384946ae80ecdeb57302ec32a3e34ceb31ab58d89163c18ef72f33bec4277c` / `7b572e55e5346400f540967681632d18bfbe99e88507b45112bc22e15c4ca259` / `c6249732f29dfa088f6c7272913ec444fcbee1c56b131ddcdb0942d1ad0dc054` / `4d4ea540a4ab83106b16e5a9cc76c177ffffc3ec335f1fd4054a5702b33233b1`。保持一次性 gate、先 close 后读证据、固定 SHA、CPU/CUDA 空、原压力门槛、1800 秒等待和 fail-closed。
- 原 `formal_k_select_v3.py`、`formal_k_math_v2.py`、`formal_k_boundary_v6.py`、`formal_k_run_v6.py`、A filter、input stream v1 均未修改；input stream v1 继续要求原 SHA `19068b4c5e396f372e5df5989b7d113d082871a7b24ed58852d5cc242bbce4e0`。

诊断逐层报告：两个人口所选 K；每个候选的 `planned_cells`、`cells_ge_30`、占用比例；每个 cell 的实际计数；距阈值 30 的 `-3..+3` cell 数；missing-pose 固定报告 SHA/计数；共享 D0 无效候选原因及“新引入原因”空集合。

## 3. 17,620 与旧约 17,501

17,620 是 read2 固定 `reason_counts.json` 对当前 45 个已验收 A input-only 父日志的精确记录数。约 17,501 来自旧的、未复审规划脚本按已存分段边界作出的估计，不是经过当前 catalog/receipt/manifest 链认证的行集合，也不是本检查的上界定义。本实现从同一实际 A input stream 逐行同时导出完整人口和 proxy 子集，因此真实运行时以报告中的实际 `complete_A_input_only_rows` 和 `registered_proxy_rows` 为准；17,501 仅作历史披露，不参加 GO/STOP。

read2 的 28,209 条 reason-only 差异仍披露为分类/报告局限；本诊断不把它们改写成 eligibility 差异。

## 4. GO / STOP

只有 E/M/N 三层所选 K 全部相同、missing ego pose 为 0、且没有人口引入的新无效候选原因时，状态才是 `K_BRACKET_SENSITIVITY_GO_REQUIRES_USER`。否则为 `...STOP_REQUIRES_USER`。两者都要求用户后续明确决定；执行者不得冻结、改人口、改候选或切换规则。

## 5. 本地测试

解释器：Windows Python 3.9，均使用 `-I -B`。入口 `run_tests_v1.ps1` SHA `a72aa4aa891f8e583615f2ac8135dbe50c7ecd80a1d5687fd3e7e376c8b2737d`，最终 exit 0。

1. 算法测试：注册主结果移除诊断字段后与原 `select_k v3` canonical 字节完全相等；GO、E 层 K 分歧 STOP、missing-pose STOP、阈值 29/30 cell 统计均通过。结果 SHA `de1a0feb492240be0f494fc482b4e467800096778b01ad551df34e36b039dd53`。
2. 真实 worker 合成链：使用原真实 per-parent store/receipt/manifest/load_group/_validated_rows、真实 A classifier、boundary v6/run v6，32 条完整 A、31 条 proxy；注册 result 与 worker v2 字节相等，诊断 GO；篡改 bracket 模块 1 字节被固定 SHA 拒绝。结果 SHA `9a4d32fb80f8f44ba3d8ae8470910657b1224bd6f58084e249ede24f7c18451e`，worker report SHA `3cd384800ca1974c26dafbe5b3466faa815169278ad8100427288681b45f1534`。
3. 真实 gate/runner 边界：真实 policy 副本、真实 gate v3、runner v3、worker report、close 与 record-result；只替换最终 SSH `Popen`。mutex=false 被拒，`actual_K_frozen` 篡改被拒。结果 SHA `228dc19735c4ecedc6c8371f71a8d31e1b9e2c4fabe85953673aa6e68bbd8d7c`。

测试没有连接服务器、没有读真实数组、没有使用 GPU、没有修改真实 policy。测试运行产生的新唯一证据目录均保留；历史测试证据未清理。

## 6. 仍未授权/未完成

当前没有真实 upload/read plan、真实 approval、有效时钟/静默窗口或 policy 条目；也没有服务器执行授权。下一步必须先完成 fresh reviewer 的代码复审。即使复审 PASS，真实工具上传和真实数组读取仍分别需要用户批准；真实结果为 GO 后仍必须由用户明确冻结 K。
