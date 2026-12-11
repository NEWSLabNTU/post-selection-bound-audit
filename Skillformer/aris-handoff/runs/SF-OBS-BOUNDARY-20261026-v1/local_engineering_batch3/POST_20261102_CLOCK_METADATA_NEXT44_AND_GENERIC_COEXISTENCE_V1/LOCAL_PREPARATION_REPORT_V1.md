# 2026-11-02 时钟、首个 D0、下一组 44 D0 与通用共存门禁本地准备报告

状态：`LOCAL_PREPARED / GENERIC_TOOLS_REVIEW_PENDING / NO_SERVER / REAL_POLICY_UNCHANGED`。

## 1. 可复用时钟实例（用户指定 v2）

已用 `prepare_reusable_clock_instance_v2.py` 创建
`scaleout_clock_remeasure_20261102a` 的本地 init：

- init：`POST_20261102_D0B04_ACCEPTANCE_AND_NEXT_TOOLS_FIX_V2/REUSABLE_CLOCK_RECORDS/scaleout_clock_remeasure_20261102a/CLOCK_POLICY_INIT_V1.json`；
- init SHA-256：`34aa90b76065424d8533c394c89df737b3d5ec7f477d2238472901d6341a4c11`；
- preparer v2 SHA-256：`7bf365a4ba7ae5f49fd66774ac19c4436bb07e6ff07022963bbda8e9b6ecce6d`；
- 生成结果明确为 `policy_modified=false`、`server_connected=false`。

该 init 仍绑定已复审的 gate v4、runner v5 和请求 v2；没有在真实 policy 初始化该条目。

## 2. 既有首个 D0 元数据绑定核对

只读核对结果相符：

- init v3 SHA-256：`5ccfcf3b453f55da65663d994ade46d595df6d0872cdc9bc2d6586bd1f651ae5`；
- 请求 v4 SHA-256：`9177a81833067b7ceded72724da536b1b9dc17282c355881834a7004644dc4b1`；
- runner v3 SHA-256：`16e781e354a5c9bc041a8f569038caff43d178ff0d60c2a580cb7c20cb2e6079`；
- gate v2 SHA-256：`4d2342faa3ccfcf6e1d51c34d506b7e477bc8da0ebb7c861cba31531d511b1b2`。

init v3 精确固定上述请求、runner 和 gate；请求 v4 的唯一命令也指向 runner v3，并写明
gate v2。真实 policy 没有初始化这个元数据条目。

## 3. 下一组 44 个 D0 的本地规划

来源是当前最新 D0 ledger revision 104，SHA-256
`b2f829357c4efc040696f5bc66340317a47fc872fa024a83c99cfb348739a2e7`。
该账本有 122 个 NOT_STARTED；排除历史首个 D0
`2021.05.14.00.01.18_veh-30` 后剩 121 个，按 parent_log 字典序取前 44 个。

城市分布：Boston 17、Pittsburgh 11、Singapore 16、Las Vegas 0。合计规划量：

- `grid_points=15,090`，`valid_anchors_provisional=11,896`；
- DB 分片 284，分片字节 `10,101,268,480 B`；
- 物理读硬上限合计 `116,045,606,912 B`；
- rchar 硬上限合计 `309,488,107,520 B`；
- 输出硬上限合计 `3,512,729,600 B`；
- 不含门禁等待的 timeout+cooldown 机械包络 50,160 秒（13.93 h）；把每个父日志
  1,800 秒门禁上限机械相加则为 129,360 秒（35.93 h），不是实际排期或消耗预测。

完整 44 条明细及逐城市量见 `NEXT_44_D0_NOT_STARTED_PLANNING_V1.json` 和报告。
新时钟测出之前没有生成 bundle。

## 4. 通用共存证据二级工具

新增版本均保留旧版不动：

- 共用校验模块 `generic_coexistence_evidence_v1.py`：
  `c51cd450bf5b1386b23bb060ef62d7f42a248addcd10a1c43615d5a25fee1d75`；
- 批次 gate v10：
  `be29cc96b62d5a88488494fcf0d9a43be150071be8d2dce979b9c9e14155630b`；
- 时钟 gate v5 / runner v6 / preparer v3：
  `21cf4cfd08024ef903d71360a65b8589d8983beda264a5e805cafdb8a0c25b2c` /
  `d1169459b03982564e94b794f98558351afe3c2f4fd5dd4452e10941ef48d817` /
  `0aba145d50091d9bed5515595f26b82e33421aa6b1fb8f33070d7d637caa4345`；
- 首个 D0 元数据 gate v3 / runner v4：
  `487d99f68c9b0f348d88319f71ca7fef5044c4fc9cfeec66179d01d4b09384c5` /
  `48525288dc93d1197ee82c91fb4d88087f280e4bf1c240d3f7b988f4b6409714`。

running=true 时，批准固定一个普通 JSON 决定文件的绝对路径和 SHA，并逐字重复其中的
另一主线作业名、用户决定原文和另一主线回复 SHA；门禁核对决定文件 SHA、精确 schema/
键集及三项一致。running=false 时，决定路径/SHA和三项重复值共五个字段必须全部为
JSON null。旧 T7 专用版本没有修改。

时钟和元数据 runner 原本会在 SSH 前再次核对旧 T7 字段，因此新增最小 runner 适配器；
其远端命令、读取/写入范围、资源门槛、超时和重试规则不变。相应新请求与 init 都只是
草案，未初始化、未授权。最终测试见 `GENERIC_COEXISTENCE_TEST_EXECUTION_RECORD_V1.md`：
Python 3.9.13、`-I -B`、12/12 PASS，只替换最终 SSH Popen，未联网。

## 5. 边界和状态

- 真实 `execution_policy.json` 在全部本地工作前后均为
  `e6c2f256e06bf7f33c66f5830a9bfbceaa89e6cf2ad90f844bc5efeb28bfa1f3`；
- 未连接服务器、未读取 DB/地图/mini/数组/另一主线文件、未使用 GPU；
- 未初始化任何新真实条目；未生成下一批 bundle；
- 新通用工具必须经 Claude cross-family 复审 PASS 后，才可由用户决定是否在未来请求中
  使用；本报告不是执行授权。
