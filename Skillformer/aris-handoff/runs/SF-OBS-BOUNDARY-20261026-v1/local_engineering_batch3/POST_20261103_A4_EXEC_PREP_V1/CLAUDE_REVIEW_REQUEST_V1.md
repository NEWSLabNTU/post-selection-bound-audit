# 第2项独立Claude复审请求：A4远端入口与GPU空闲只读probe

请核本包manifest后审a4_remote_stage_v1.py、a4_gpu_idle_probe_v1.py、三个DRAFT模板、请求与测试。依据原A4_CALIBRATION_GATE_DESIGN_V1和codec复用决定/检查清单，不改原规则。只做本地，不连接服务器、读真实数组/DB或用GPU，不改真实policy、init/open真实条目；v0b04禁令仍有效。

请复跑run_tests_v1.ps1，证据原样保留。三个stage真实CLI preflight均用合成controls通过原calibration gate；正例不训练、不打开数组，K未冻结/缺5条件和真实DRAFT分别拒绝。GPU真实main只替换Popen，检查命令恰为memory.used和compute-apps pid，0计算进程+严格<1024MiB，不创建CUDAcontext、不查询进程详情/路径、不重试。请检查old completion真实status/同codec引用、codec400过程、共享provisional U/预算和原专用授权/角色/输出/超时未被绕开。

真实请求K依然未冻结，所有结果证据/最终manifest/codec/预算/批准均空。五复用条件逐条有预定证据位置，不能把合成freeze或证据字符串当成真实满足。此包不宣称已完成transport授权或真实训练，未来执行仍须逐任务批准和具体验收；若认为准备范围存在缺项请明确列blocking。

另存CLAUDE_REVIEW_RESPONSE_V1.md，写PASS/BLOCK、blocking/non-blocking、实际复跑证据、身份、实际模型/家族、是否cross-family/fresh。首轮blocking仅修一轮再交回，non-blocking仅登记；本请求不是复审结果。
