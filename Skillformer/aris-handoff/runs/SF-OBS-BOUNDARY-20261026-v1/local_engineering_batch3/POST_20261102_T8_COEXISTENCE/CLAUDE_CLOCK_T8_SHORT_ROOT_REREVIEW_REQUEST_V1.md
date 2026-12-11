# Claude cross-family 重审请求：T8 共存时钟短路径链

请做一次只读、限定范围的 cross-family 重审。不要改文件，不要连接服务器，不要读取真实
数据/mini/数组或另一主线目录，不要使用 GPU，不要修改真实 `execution_policy.json`。

## 固定输入

manifest：

`aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261102_T8_COEXISTENCE/CLOCK_T8_SHORT_ROOT_REVIEW_MANIFEST_V1.json`

SHA-256：`095a898fb15f0563580923f6e1d55aca4a970ddf3867d976d419ef2bf1a362a3`

请先核对 manifest 所有 SHA。上一轮回复已归档为 trace182，SHA
`1e8f391a8a4ae061c1e16c840ad8c62e5f658607524fde8463fbdecbaa24e08b`。

## 本轮唯一 blocking 修复范围

上一轮已判 batch gate v10 与首个 D0 metadata gate v3/runner v4 PASS；这些文件本轮不得
重新打开或要求修改，只核对 SHA 未变。本轮只复审：

- `generic_coexistence_evidence_v2.py`；
- clock gate v6、runner v7、preparer v4；
- T8 时钟请求 v2 草案；
- T8 三份证据与真实短路径测试。

用户要求的机械绑定是：running=true 时批准固定 `T8`、
`USER_T8_COEXISTENCE_DECISION.md` 的 SHA 和
`REPLY_SKILLFORMER_DURING_T8.md` 的 SHA；gate 在打开前、runner 在 SSH 前均重哈希固定文件并
核对三项。running=false 时三项必须全为 null。旧 T7 路径和旧版本保留但不用。

记录根已改为：

`aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/CLOCK_GENERIC_V1/`

该目录已建立。测试使用真实 preparer 在真实记录根创建测试实例；四个坏批准均 exit2，
正例经真实 gate/runner 到达最终 shell=false SSH Popen，只有该 Popen 被替换。测试后实例
整体移动到 `test-evidence/CLOCK_T8_SHORT_ROOT_V1_ATTEMPT1/`，真实记录根重新为空。实际/
预计最长路径为 186/187 字符，均小于 240。

## 请重点核对

1. gate v6 / runner v7 / preparer v4 是否只修记录根和 T8 文件绑定，且旧远端 `date` 动作、
   时限、一次性状态、开关集合、占用事实、无重试和写入边界没有放宽；
2. preparer 生成的 init 是否精确绑定 v6/v7/T8 请求，真实路径是否确实可写且最长路径<240；
3. 正负例是否走真实入口，mock 是否只发生在最终 SSH Popen；真实根是否无测试残留；
4. T8 回复副本、用户原文和决定 JSON 是否相互一致，且只使用了用户指定的另一主线回复；
5. 真实 policy 是否保持 `e6c2f256…a1f3`，没有条目初始化或服务器动作。

请按 `BLOCKING`、`NON-BLOCKING` 和总体 `PASS/BLOCK` 输出，并写明审查者身份、模型家族、
会话是否 fresh、实际读取/运行内容。若本轮仍 BLOCK，用户要求停止并询问，不再自动修。

这次重审不授权服务器、时钟测量、批次、数据、GPU、K、A4 或训练。
