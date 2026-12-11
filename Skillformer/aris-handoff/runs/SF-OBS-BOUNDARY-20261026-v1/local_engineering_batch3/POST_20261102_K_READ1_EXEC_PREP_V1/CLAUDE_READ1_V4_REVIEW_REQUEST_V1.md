# Claude 交付复审请求：读取一执行链 v4 共存分支

日期2026-11-03。请核对用户指定的这一个第2级行为变更，给唯一PASS/BLOCK；记录实际审查者身份、provider/family、是否fresh和cross-family。本次代码作者Codex/OpenAI，不把旧工具或B1复审当作v4已通过。

## 新原件

| 文件 | 字节 | SHA-256 |
|---|---:|---|
| `k_read1_common_v4.py` | 8038 | `ff320aca2b9b71946311989520b3681387da9dfd70d537bbf228247fdd461a3d` |
| `k_read1_gate_v4.py` | 7778 | `2e0f3c92882622ba2a0dc503d1d25da4010ef9e116f297bdbc46ffe673f26723` |
| `k_read1_runner_v4.py` | 12614 | `862cf4e8636714f195a6d485f3f86b70a9a0b0053123f7bd74eed0dfa3fb3f74` |
| `prepare_read1_v4_bindings_v1.py` | 1272 | `02fe335acde695065b846245b2c5dbd0fc5e4119da3fdfddf0e5d53d083d2741` |
| `test_k_read1_execution_v4.py` | 19871 | `e6c93533ed68bf10b3dac60a8ad49d40fc05e5baccc215d04fe7df9ce233a36f` |
| `run_tests_v4.ps1` | 209 | `196f652797fad40bf11a3c97617721ec2ea9867de5ad3d65a95f6672ca2433d5` |
| `V4_TEST_OUTPUT_V1.txt` | 1260 | `a86cd92a936ed89d5e1ce11389d19d1bc22dc3977617d16a1c8560189e72a770` |
| `V4_MECHANICAL_DIFF_CHECK_V1.json` | 131 | `26497c0cd215db9db612498df332362c8e59c5bdafac2f927ef93f50bb6e7f45` |
| `APPROVAL_TEMPLATE_V4_NOT_AUTHORIZED.json` | 918 | `9250808dc5a6c535446483a328f1173e9d950416d68b8433bcf58b9d21aacac1` |
| `READ1_FULL_V2_EXECUTION_REQUEST_V4.md` | 9221 | `ab9fe1da819716d47eb57989c3ece7876a3aa7e10a2088b8b527e4d4cc8fabbd` |
| `V4_COEXISTENCE_CHANGE_REPORT_V1.md` | 3611 | `4e442a3a0e688f183f2b83285773bb240eed1d8622949d83957771fec7ea60e9` |
| `FULL_V2_V4/full_v2_read_plan_v4.json` | 3342 | `4ab39c64044045e25b9d47237cca0f948f97ea3ef73c5946c01a9e2132829bcc` |
| `FULL_V2_V4/full_v2_upload_plan_v4.json` | 3344 | `9c3291a94f6dfd844db1e3c7286035bb0379a8f81653c4c29bf623dd0b47631c` |

## 唯一变更与必审项

1. common v4先交固定SHA evidence v1的validate_approval_fields：running=false时五项必须全部null；running=true时仍固定原T8路径/SHA及JSON内容。evidence v1原件SHA为 `c51cd450bf5b1386b23bb060ef62d7f42a248addcd10a1c43615d5a25fee1d75`；没有修改该模块。无其它job泛化或不诚实running值。
2. gate/runner v4与v3的机械diff是否只有模块/版本引用；common除引用之外是否只有该共存块变更。机械检查JSON三项均true。quiet window、hold/VPN/awake、expiry/clock、PSI/等待、4500秒、单次SSH、无重试/清理/重连、先close、10文件、读写根、回传限额均不改。
3. 两份FULL_V2_V4 plan是否只改变chain_sha256，其余字段与B1轮v3 plan逐项相等；请求是否另存并绑定新SHA；旧文件均保留。原验收器v2/remote v1不改，false的read路径不能通过其导入旧common而重新强制true。
4. 真实gate+runner测试只替换SSH Popen，新测试证据仍在test-evidence。正例false且五项全null，走通upload/read；三个反例false带字段、true五项null、true非T8同时在gate及runner边界被拒绝且Popen0次。旧true固定T8正例应继续通过。
5. 复跑run_tests_v4.ps1（固定Python3.9.13 -I -B），本轮实际12/12 PASS、exit0。原D2映射/exit3/超时/超限/前置/一次性和全量合成CLI回归未被跳过或替换验证器。

## 严格边界

**d0b09从init到收尾期间，K线禁止init/open任何真实条目。** 本次仅本地审查与合成policy副本测试；不得连接服务器、修改真实policy、初始化真实条目、读真实DB/数组/排除文件或使用GPU。不得执行runner真实SSH、K、A4、训练或干预d0b09。

本轮观察真实policy SHA `ca95213b32972b7199960d4960dae5a6b937949dce23f14c1d2063b222e13dc4`；真实policy不是本测试输入。若另一个任务正常推进其policy，不能反向恢复或覆盖它。

请输出PASS/BLOCK、blocking/non-blocking、逐项证据、实际命令/退出码、身份及禁止动作未执行声明。PASS只表示交付复审通过，不解除d0b09禁令，也不授权全量upload/read。若有blocking，依用户三级规则仅修一轮；修完仍BLOCK则停问用户。
