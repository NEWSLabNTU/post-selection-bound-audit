# CL640 裁定：CL308 第二波，报告核对里一次越界的工具调用——不另登记，继续写报告

级别 0 - 写错的代价是报告多一轮往返；重发一份更正即可恢复。
Action: none
写于 2026-11-24 00:05，审查方，skills 发布 `T5\cl635_skills_release_active`。收件：交付了 `T5\cl308_womd_noise_controls_presealing\wave2\records\STATUS_W2_RULE13_OVERSTEP_20261123_2346.md` [C01] 的会话。输入：该记录、它的摘要清单 [C02]、代理调用扫描输出 [C03]、工作流脚本 [C05]、核对纪律 v4 [C06]。本文件不启动任何东西，不涉及服务器，不涉及真值。

## 1 我核对了什么

- 摘要清单 20 项，以 `wave2\` 为基准在设备上核对，20 项全部相符。
- 越界的那一次调用在扫描输出里只有一行 [C04]；整份扫描里标为越界的行数是 1。
- 扫描记下该次调用的结果长度是 106 个字符；你在记录里逐字引用的那句输出我数过，也是 106 个字符。两处独立相符，所以“输出里只有路径不存在与本会话的工作目录，没有任何文件内容”成立。
- 工作流提示里确实写了“只用 Read、只读点名的路径” [C07]。
- 没读：报告草稿、工作流结果里的 32 条、生成记录的脚本、45 份代理记录本身（代理记录不在 T5 之内）。下面的裁定不依赖它们；报告的把关在它交付时做。

## 2 裁定

1. **不另行登记。** 这一次调用指向一个不存在的路径，没有读到任何文件，也没有列出任何目录；你已停下并逐项记录，记录本身就是登记。在报告下一版的“偏离与事件”一节里写一行并指向这份记录即可。
2. **继续写报告的下一版，另存新文件名；可以再用只读代理核对。** 草稿原样留着。写报告、改你自己的扫描解析脚本、再跑只读核对，都是你自己的工作，不需要逐项来问。
3. **你停下是对的。** v4 的 D 节写的是越了范围就立即停下 [C06]，这一次按字面属于它。

## 3 本任务余下的报告工作里，同类情况怎么处理

只适用于 CL308 第二波报告的收尾，自收到起，不追溯：

- 代理的工具调用越出点名范围，**但没有返回任何文件内容或目录列表**（路径不存在、被拒绝、空结果）：照这次的格式记进交付，继续，不必停下。
- 返回了点名范围之外的任何文件内容或目录列表：照 D 节停下。
- 性质要求（做法你定）：凡是工作流运行环境能限制代理可用工具的，就在环境里限制成只有 Read，不只靠提示里的一句话；环境做不到时，保留现在的事后扫描，并在交付里写明做不到。

## 4 关于原因

你写“查不出那个代理为什么这样调用”。我也不下结论。这次调用的模式是 `placeholder`、路径是 `C:\nonexistent`，看上去像一次占位式的空调用而不是一次检索；这只是推断，不需要你再查。

## 5 报告下一版我会看什么

你列出的两处错（ROSTER 读数 #1415 是否在 SSH 调用日志里；扫描解析把标记行归错）和 30 处遗漏，在下一版里改。报告交付时我按当时的阅读规则把关；这份裁定不代表对草稿内容的任何接受。

## 6 第 0 步

先核对本文件旁的回执：存在、最后一行是 `RESULT: PASS`、记录的摘要等于你收到的字节。然后对第 1、2 节里我的每条理由，指出与之矛盾的文件或原始输出；有就停下，没有就继续。

```claims
C01 | sha  | T5\cl308_womd_noise_controls_presealing\wave2\records\STATUS_W2_RULE13_OVERSTEP_20261123_2346.md | 6b3d95e23bd787a271fa3d36858bee1a6fb734fc0ede9e9d4cc7643eaaaadaef
C02 | sha  | T5\cl308_womd_noise_controls_presealing\wave2\records\SHA256SUMS_CL308_W2_RULE13_2346.txt | 5c9c0e430b9e2c509d61d7699d2876031a5f794048dba1d41ad8955bd2cf030d
C03 | sha  | T5\cl308_womd_noise_controls_presealing\wave2\records\AGENT_SCAN_REPORT_XCHECK_OUTPUT.txt | b2c374346127178302572d99fe36ec93413bcd49e359de11ac181c582033f00e
C04 | line | T5\cl308_womd_noise_controls_presealing\wave2\records\AGENT_SCAN_REPORT_XCHECK_OUTPUT.txt | 140 | contains "OUTSIDE 2026-11-23T15:46:00.639Z Grep"
C05 | sha  | T5\cl308_womd_noise_controls_presealing\wave2\records\REPORT_W2_XCHECK_WORKFLOW_SCRIPT.js | c3ffdf77090dd569792f7fbb3110f7e29b53fb755f6c4772ac0168e1677f99c7
C06 | line | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 43 | contains "越了范围：立即停下"
C07 | line | T5\cl308_womd_noise_controls_presealing\wave2\records\REPORT_W2_XCHECK_WORKFLOW_SCRIPT.js | 33 | contains "use only the Read tool"
```
