# 读取一执行链v4：共存状态修复报告

日期2026-11-03；合同SF-OBS-BOUNDARY-20261026-v1。状态LOCAL_PREP_ONLY / CLAUDE_REVIEW_PENDING。

## 唯一行为变更

common v3强制running=true并先检查T8路径/SHA，导致T8结束后如实false无法通过。新增common v4：先调用固定SHA的generic_coexistence_evidence_v1.validate_approval_fields；false必须五项全部null；true通过通用验证后，继续原固定T8路径和SHA检查。evidence v1本身未改，其固定JSON内容还要求job=T8及原文/回复SHA一致，不能换其它job。

新增gate v4、runner v4仅切换模块和源码版本引用；全部原有hold/VPN/awake、至少60分钟窗口、时钟/expiry、具体预算、PSI等待、上传白名单/读取根/回传、一次attempt、close优先等门禁原样保留。机械归一化diff核对已通过：gate/runner只有v3→v4引用；common除引用外只有共存校验块变化，证据V4_MECHANICAL_DIFF_CHECK_V1.json。

既有verify_read1_d2_certificate_v2.py原件不改，继续使用固定filter映射验收；它仍导入旧common v3做本地读文件/常量/固定模块加载，不调用该common的validate_approval，不参与共存判断。v4真实read正例证明common v4的false不会被验收器重新强制成true。remote controller、reader和8生产模块也不改。

FULL_V2_V4下两份plan只重绑chain_sha256，其余键逐一相等；4500秒spec、原certificate、fv2up/fv2rd条目和未创建的remote root保留原值。请求另存READ1_FULL_V2_EXECUTION_REQUEST_V4.md，明确两种状态及d0b09禁令。新增未批准模板默认false/五项null，其余必要批准字段仍为空或锁定，不能直接执行。

## 真实入口测试

实际执行run_tests_v4.ps1，固定Python3.9.13 -I -B：12/12 PASS，exit0，完整输出V4_TEST_OUTPUT_V1.txt。

默认false且五项全null走真实gate init/open/close/record-result和真实runner upload/read；只有SSH Popen替换。true且固定T8完整证据的正例也通过。三个用户指定反例在两个位置均被拒绝：

| 情况 | gate-open | runner边界再校验 |
|---|---|---|
| false但带非null job字段 | 拒绝、保持锁定 | exit2，Popen未调用 |
| true但五项全null | 拒绝、保持锁定 | exit2，Popen未调用 |
| true但job=T9 | 拒绝、保持锁定 | exit2，Popen未调用 |

runner反例先在合成policy副本真实open合法批准，再仅故障注入active_approval字段；没有替换gate、runner、evidence或其它检查函数。正常/exit3/网格不符/超时/回传超限/一次性终态及307父合成checker CLI回归继续通过。新动作记录在test-evidence/KR1，fixture在test-evidence/fixtures；未向真实KR1写测试记录或改动旧合成目录。

## 边界与禁令

**d0b09从init到收尾期间，K线不得init或open任何真实条目。** T8结束/running=false、本地修复完成或未来Claude PASS均不解除这条禁令。本轮不检查或干预d0b09执行，不自动宣告其收尾。

未连接服务器，未读DB/数组/真实排除文件，未用GPU，未init/open真实条目，未改真实policy。真实policy本轮前后观察SHA均为ca95213b32972b7199960d4960dae5a6b937949dce23f14c1d2063b222e13dc4；如果其它任务随后正常推进policy，以其记录为准，本轮不将旧SHA当作可执行批准。

旧v3和所有已审旧文件按历史保留。合同、预注册、K规则、统计方法及builder/adapter/组装器不改。本轮无实际动作批准。新原件/计划/请求SHA见manifest，交Claude做第2级交付复审后等待用户决定。
