# 复审 097 后 policy gate v3 本地实现与测试报告

日期：2026-10-31  
范围：仅本地实现、合成 policy 测试、真实 policy 字节副本测试与记录整理。未连接服务器、未探测端口、未读取真实数据或 mini、未安装、未使用 GPU、未修改真实 `execution_policy.json`。

## 1. 复审与边界

- Claude cross-family 复审 097 回复 SHA-256：`a8cf410f5f6a5239c1f5095967fe4b9872514731ad1a395dd98b222c21bf1a51`。
- 复审结论：第 2 次失败处理 PASS；full-stat 未通过；第 3 次未批准。
- 本批没有生成或执行第 3 次 full-stat 请求，也没有运行 runner、SSH、端口探测或其他服务器动作。
- 真实 policy 测试前后 SHA-256 均为 `ffa1c2e188563f48d33d03a8bea50fac0bb23881d5766b95a49a50847261f171`，字节未变，全部真实执行开关保持 false。

## 2. 两次尝试的执行权限结论

单独说明：`FULL_STAT_ATTEMPT_EXECUTION_PERMISSION_COMPARISON_20261031.md`，SHA-256 `c0978ade7881516325aeecac43f6c639fae1144aacc35819401bcde1c6216611`。

结论摘要：

- 两次本地 command 都能证明 `shell=false`，SSH argv 与脚本相同。
- 第 1 次实际执行到远端 preflight；第 2 次在 SSH 连接层得到 `Permission denied`。
- 两次证据都没有宿主 `sandbox_permissions`、沙箱模式或审批回执，因此各自是否提权、具体沙箱模式和网络授权来源均“无法确定”，不能用结果反推。
- 当前会话网络受限；以后第 3 次若另获用户批准，确切 runner 启动还必须向宿主申请 `sandbox_permissions=require_escalated`。是否弹出人工确认由宿主审批路由决定，项目本地文件无法确定；提升被拒绝时就无法获得网络权限，必须保持上锁。
- 说明中没有记录本机私钥路径。

## 3. updater v3

新文件：`update_execution_policy_target_v3.py`  
SHA-256：`91ce619c8ee56a79e6d114b4b972b4f1b4d37d180f9dfb8da7ffedb42c82258b`  
字节数：24,893

v2 原样保留。v3 的主要门禁：

1. 从批准 JSON 的 `full_stat_attempt_number` 读取 n，要求为正整数。
2. open 前要求 `full_stat_attempt_limit`、`full_stat_attempts_started`、`full_stat_attempt_number` 都等于 n−1，因而 n 必须等于 started+1。
3. open 前要求 `FULL_STAT_EXECUTE_V2_ATTEMPT<n-1>` 是普通目录，`FULL_STAT_EXECUTE_V2_ATTEMPT<n>` 不存在。
4. open 后三个计数都设为 n；批准原文写入 `full_stat_action3_attempt<n>_user_approval_verbatim`，已有第 2 次原文不覆盖；新键已存在时拒绝。
5. open 和 close 都同步更新 `status`、`claude_cross_family_review_status`、`full_stat_v2_preparation.status`。close 状态明确为门已关闭、结果等待证据解释。
6. 写入并核对复审 097 SHA；保留复审 095、runner v2、request v2 的绑定。
7. 其余 v2 门禁保留：恰好四项授权为 true、其余授权 false；close 的 before SHA 从 open audit 读取；非目标顶层条目相等；目标值外原始前后缀字节不变；audit 路径不得已存在。

完整 v2→v3 diff：`UPDATE_EXECUTION_POLICY_TARGET_V2_TO_V3_FULL.diff`  
SHA-256：`6549e7093ba5c82a3f24c2e05cbc40477cc5b8e97acb2cd010cbbb3060ed8493`

## 4. 测试

解释器：`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`（CPython 3.9.13）。  
命令记录：`run_policy_gate_v3_tests_v1.ps1`，SHA-256 `89de2ba1aa0d99b30d924f067f383ca4ffb83ec2ea4016c61201d683233b527c`。  
测试 wrapper 唯一运行 exit 0；运行前 AST 检查 3/3 PASS。

### 4.1 合成 policy

- 测试：`test_update_execution_policy_target_v3_synthetic.py`
- SHA-256：`d4330fdeca8849d42cf132889d1cee53ec4a27b94dfbec154f0728ab2f587f7f`
- 结果：6/6 PASS，1.867 s，exit 0。
- 覆盖：n=3 open→close；编号跳号；编号回退；第 n 目录已存在；第 n−1 目录缺失；第五个授权开关为 true。
- stderr SHA-256：`c291787f3c3ea6185e083562bf462814aeb8cae6487423e661ba75c8370a5630`（unittest 正常进度输出）。
- exit 文件 SHA-256：`5feceb66ffc86f38d952786c6d696c79c2dbc239dd4e91b46729d73a27fb57e9`。

### 4.2 真实 policy 字节副本

- 测试：`test_update_execution_policy_target_v3_real_policy_copy.py`
- SHA-256：`ed49a08c8b522daed8605fa38b9d6d925633214051a0efc51869af324036a0b0`
- 结果：1/1 PASS，0.466 s，exit 0。
- 在副本上完成 n=3 open→close；open 时恰好四个开关 true 且 `execution_forbidden=false`；close 后 19 个授权全 false 且 `execution_forbidden=true`。
- open 与 close audit 均报告 45 个非目标顶层条目相等，canonical aggregate 前后一致，目标外原始前后缀字节不变。
- 第 2 次批准原文在副本中保持不变；第 3 次批准写入独立键。
- 三处状态文字在 open 和 close 后都与门的实际状态一致。
- stderr SHA-256：`4e7230b18d5cd7909179fc0af74a2358f7df515e1d82f96f26ababee695a6443`（unittest 正常进度输出）。
- exit 文件 SHA-256：`5feceb66ffc86f38d952786c6d696c79c2dbc239dd4e91b46729d73a27fb57e9`。
- 真实 policy 前后核对记录 SHA-256：`5dd2d952b20561b6c48f6a18bf623c19ad512b45a88ca75d33cf11fa8cab9def`。

## 5. 明确未改的文件

以下文件只核对 SHA，未修改：

- runner v2：`588531bff9d976e222a2a6fd418eea43d6948771782c7aa02eb32b85f244ac47`
- request v2：`a30363733918c50478b79153bfbf5205eaa0421c7e1053537bfb705b43e1686a`
- `full_stat_execute_v1.sh`：`114d7d687a47ca1cf666f69e4f0e066f55caf87766f73245e658c7487cc8bffe`
- full-stat request JSON：`098d537442ecb117abe9461a546e59bff1049a0f552d6a4aebd6374c22c01647`
- driver v3：`9e814c889a96e5b87bb1b377108b75b5165ad271a322dcde0264cda52ccb41e9`
- worker v2：`d5ea9b1b9ab3ab19004bfa93f3b93314e22803aa5824ea4bee89ade8dc21d5a4`

## 6. 当前状态

- 真实 policy 未修改，SHA-256 仍为 `ffa1c2e188563f48d33d03a8bea50fac0bb23881d5766b95a49a50847261f171`。
- 所有真实执行开关保持 false；第 3 次没有批准、没有启动。
- 未自审；本批停在交付 Claude 复审之前。
