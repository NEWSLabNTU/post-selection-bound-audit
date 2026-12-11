# 第1项 Claude 独立交付复审请求：K选择执行链

请审本包新worker/common/remote/runner/gate，核manifest后读取原代码及证据，独立复跑 `test_k_select_execution_v1.py`（Windows Python3.9.13，-I -B）。只做本地；不得连接服务器、用GPU、读真实数组/DB/排除/目标，不能改真实policy、init/open真实条目。复跑证据原样保留test-evidence。

重点：是否真正保留原boundary v6全部门禁及select v3/math v2候选、seeds0–4、ARI方案二、1000轮、n_min/占用/退路；新input stream是否只读D0/A的INPUT_SPEC且完整冻结角色，未借读exclusions/targets/时间线/B；已存A代理是否完整按parent/record/anchor绑定且来源于adapter v2/filter v4；selection/completion回传、无自动freeze；upload/read独立one-shot、同root/spec上传PASS前置、clock/hold/共存/互斥/负载/资源/回传验证是否完整。特别检查新worker不调用旧run的更宽读取函数，却保留原gate及报告机制；这是新接线，不因旧文件已审而自动PASS。

实际正例用生产store写法和真实adapter/filter/worker；负例和policy副本gate/runner均走真实入口，仅SSH Popen被替换。原证据 test-evidence/KS1_5e35eb49，边界中断仅证明到达Popen，不证明服务器结果。真实A判定、读取二比较、D4 schema衔接、完整manifest/预算/clock/批准均缺，请确认草案不能执行，不能用合成值补齐。

请另存 CLAUDE_REVIEW_RESPONSE_V1.md，明确PASS/BLOCK、逐条blocking/non-blocking、实际复跑命令和证据、审查者身份、实际模型/家族、是否cross-family、是否fresh。按三级规则首轮BLOCK仅直接修一轮blocking再交回；non-blocking只登记，重审仍BLOCK停交用户。此请求不是复审结果或执行批准。
