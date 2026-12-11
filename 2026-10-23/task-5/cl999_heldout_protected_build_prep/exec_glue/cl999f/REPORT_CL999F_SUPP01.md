# CL999F 补充 01 交回：a1 读取轨迹里 `label` 3 次全在代码根，`scenario` 2 次全是 scenarionet 的两个文件，白名单外 0；植入三条都落对类；r2 演练轨迹身份相符，分类相同 [C13][C14][C18][C20][C21][C22]

Tier 1 - 判错的代价是把一次越界读取当成白名单内的读取；恢复途径：只读 241 上已有的两份轨迹，没有写 241，没有打印路径，工具可随时重跑。[N01]
Action: none
写于 2026-12-08 17:33，会话「留出套用连接」。补充 01 [C01]，回执 [C02]。交给「留出线7b」，抄送统筹。[N01]

## 0 结论

- a1：`label` 成功 3 次，甲类（代码根）3，乙 0，丙 0，白名单外 0 [C11][C13]。`scenario` 成功 2 次，乙类（scenarionet 两个文件）2，甲 0，丙 0，白名单外 0 [C12][C14]。[N01]
- 规范化后能归甲的白名单外命中：两个片段都是 0，因为白名单外本来就是 0 [C13][C14]。路径抽不出的命中也是 0 [C13][C14]。[N01]
- 三条植入都落在要求的类 [C15][C16][C17][C18]。[N01]
- r2 演练轨迹还在。身份证据相符：`parse_trace` 数出 99832 个事件，等于补充 01 记录的值 [C20][C23]。四类计数与 a1 相同 [C21][C22]。[N01]
- 是否据此写接标签 WALK，由「留出线7b」判断；我只交计数。[N01]

## 1 工具

- 生成器 `tools\make_classify_01.py` [C03]，工具 `tools\classify_hits_01.py` [C04]，241 脚本 `launch\g_01_classify_241.sh` [C05]。工具用 heredoc 内联送去，241 上打印的工具摘要与本地相同 [C08]。没有在 241 上写文件。[N01]
- 工具里的常量都从已绑来源取，生成器先核来源摘要再用：[N01]
  - 甲类名单（a1）：`f_00_precheck_a1_241_r2.sh` 里核对的 34 个名字 [C06]，加驱动 `apply_heldout_r3.py`，共 35 个 [C09][C24]；[N01]
  - 甲类名单（r2）：补充 01 P0 核过的驱动 `apply_heldout_r2.py` [C25] 的摘要表加驱动本身，共 35 个 [C09][C26]，与 P0 记录的 35 相同 [C27]；[N01]
  - 乙类两条路径：取自补充 01 记录第 6 行 [C28][C29]；[N01]
  - 丙类前缀：a1 用的解释器环境 [C30]；[N01]
  - `parse_trace`：从 `acceptance_checks_02.py` [C31] 第 83 到 110 行逐字拷入 [C32][C33]。[N01]
- 命中规则照 `trace_tokens_01.py` [C34]：调用文本转小写后包含片段，返回值不小于 0 算成功，只数成功。[N01]
- 分类按路径字符串完全相等比较。路径取调用文本里第一个带引号的参数，用的是 `acceptance_checks_02.py` 的取法，只多允许目录描述符名里有数字 [C35]。抽不出路径的命中算白名单外，并单独计数 [C36]。[N01]

## 2 计数

| 轨迹 | 片段 | 总数 | 甲 代码根 | 乙 scenarionet | 丙 环境 | 白名单外 | 外→规范化归甲 | 证据 |
|---|---|---|---|---|---|---|---|---|
| a1 | `label` | 3 | 3 | 0 | 0 | 0 | 0 | [C13] |
| a1 | `scenario` | 2 | 0 | 2 | 0 | 0 | 0 | [C14] |
| r2 | `label` | 3 | 3 | 0 | 0 | 0 | 0 | [C21] |
| r2 | `scenario` | 2 | 0 | 2 | 0 | 0 | 0 | [C22] |

- a1 轨迹摘要先核：等于封存清单里的值 294503ae…caf9cee8，34922664 字节，MATCH [C10][C37]。两个片段的总数等于 3 和 2，MATCH [C11][C12]。[N01]
- r2 轨迹：摘要 10105edc…4258b47c，24211116 字节 [C19]。[N01]

## 3 植入

| 植入 | 落入 | 要求 | 结果 | 证据 |
|---|---|---|---|---|
| 代码根下不在名单里的 `postlabel.py` | 白名单外 | 白名单外 | PASS | [C15] |
| 环境前缀下另一个含 `scenario` 的路径 | 丙 | 丙 | PASS | [C16] |
| `/home/thsxw/x/label_dummy.npy` | 白名单外 | 白名单外 | PASS | [C17] |

## 4 说明

- **网络断了一次。** 第一次发送连不上 241，SSH 超时，没有到达服务器 [C38]。按掉线规则先只读查看：两个 VPN 显示已连，142 通，241 不通。等一分钟复测仍不通，于是重连 WiFi 一次再连两个 VPN，之后 241 通 [C39]。重发的是同一份只读脚本 [C05][C40]。[N01]
- 重连脚本按它的固定写法，在 `T5\net_tools\records` 留了一份记录 [C39]。这一处不在补充 01 的写入范围里，如实写明。[N01]
- 没有打开轨迹以外的文件，没有打印路径，没有改片段表。[N01]

## 5 交回清单

- 本目录 `exec_glue\cl999f`：工具在 `tools`，脚本在 `launch`，241 原始记录 #6496、#6497 在 `records`，摘要清单 [C07]。[N01]
- 交回后我停下。[N01]

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_01_CL999F.md | e8c45e1018046c0fb564378efce08074d9f1568327883903b950d0eb977ae176
C02 | output | T5\cl999_heldout_protected_build_prep\CLAIMS_SUPPLEMENT_01_CL999F.txt | regex ^RESULT: PASS$ | exactly 1
C03 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\tools\make_classify_01.py | 556ac917ee2757b4f41cb72edecf811641a02ce1a3bf00c46672090c4e47e0c8
C04 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\tools\classify_hits_01.py | bdde9f373af94da80b09580dc2df631b6922a208fa96edf5cbe5c7e55841a389
C05 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\launch\g_01_classify_241.sh | cc52e1b7f14f936d603a7c272d2b5892f8bab962becf1a6590cceb5e28e28cf5
C06 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\launch\f_00_precheck_a1_241_r2.sh | 6365187e8074783e939bedc9b068d924df80886453bc11176915cf7b7bee3960
C07 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\SHA256SUMS_CL999F_SUPP01.txt | 825d3970d7a095d3052cc2aaeac3a3f43578301cf106e612771357d3b3f19f8d
C08 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6497_stdout.txt | 8 | contains "tool classify_hits_01.py sha256 bdde9f373af94da80b09580dc2df631b6922a208fa96edf5cbe5c7e55841a389"
C09 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6497_stdout.txt | 9 | contains "a1 names 35, r2 names 35, scenarionet paths 2"
C10 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6497_stdout.txt | 10 | contains "a1 trace sha256 294503ae8af95df8b0b885f4b1e38e3dd6c3a7ed16466f58d8db9db9caf9cee8 bytes 34922664 MATCH"
C11 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6497_stdout.txt | 11 | contains "a1 fragment 'label' succeeded total 3, expected 3: MATCH"
C12 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6497_stdout.txt | 12 | contains "a1 fragment 'scenario' succeeded total 2, expected 2: MATCH"
C13 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6497_stdout.txt | 13 | contains "a1 fragment 'label': total 3, A_code_root 3, B_scenarionet 0, C_environment 0, outside 0, outside_normpath_in_A 0, outside_path_unparsed 0"
C14 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6497_stdout.txt | 14 | contains "a1 fragment 'scenario': total 2, A_code_root 0, B_scenarionet 2, C_environment 0, outside 0, outside_normpath_in_A 0, outside_path_unparsed 0"
C15 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6497_stdout.txt | 15 | contains "plant code_root_postlabel_py: gained outside, expected outside: PASS"
C16 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6497_stdout.txt | 16 | contains "plant environment_scenario_other: gained C_environment, expected C_environment: PASS"
C17 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6497_stdout.txt | 17 | contains "plant home_label_dummy_npy: gained outside, expected outside: PASS"
C18 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6497_stdout.txt | 18 | contains "plants PASS"
C19 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6497_stdout.txt | 19 | contains "r2 trace sha256 10105edcf779e70f76c120859cc1eb2145d41df997332ba650a7ad614258b47c bytes 24211116"
C20 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6497_stdout.txt | 20 | contains "r2 parse_trace events 99832, expected 99832: MATCH"
C21 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6497_stdout.txt | 21 | contains "r2 fragment 'label': total 3, A_code_root 3, B_scenarionet 0, C_environment 0, outside 0, outside_normpath_in_A 0, outside_path_unparsed 0"
C22 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6497_stdout.txt | 22 | contains "r2 fragment 'scenario': total 2, A_code_root 0, B_scenarionet 2, C_environment 0, outside 0, outside_normpath_in_A 0, outside_path_unparsed 0"
C23 | output | T5\cl999_heldout_protected_build_prep\exec_glue\records\ssh_6201_stdout.txt | regex .events.: 99832 | exactly 1
C24 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\tools\make_classify_01.py | 37 | contains "a1_names = [line.split('  ', 1)[1] for line in pre if re.fullmatch("
C25 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r2.py | 61dab67dd90bac715e0ed10ad79032fb49f1fd8eb52946b9830063a2cf56c596
C26 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\tools\make_classify_01.py | 45 | contains "r2_names = sorted(list(r2.expected_code()) + ['apply_heldout_r2.py'])"
C27 | output | T5\cl999_heldout_protected_build_prep\exec_glue\records\ssh_6190_stdout.txt | regex .pass_case_files_checked.: 35 | exactly 1
C28 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\tools\make_classify_01.py | 50 | contains "scenarionet = json.loads(rec[5])['scenarionet_metadata_opened_and_token_checked']"
C29 | line | T5\cl999_heldout_protected_build_prep\exec_glue\records\ssh_6201_stdout.txt | 6 | contains "__editable__.scenarionet-0.0.1.pth"
C30 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\launch\f_01_start_a1_241.sh | 21 | contains "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python"
C31 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\tools\acceptance_checks_02.py | a5b18b134348068d5338cd13dff405b93c032365da027ae1e3e746b3626a5754
C32 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\tools\make_classify_01.py | 55 | contains "block = acc[82:110]"
C33 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\tools\classify_hits_01.py | 118 | contains "def parse_trace(lines):"
C34 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\tools\trace_tokens_01.py | ff8d9459ff3349e87bf808cbf98c3abdc159a3e30e43e1e43d2d89a77bea0786
C35 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\tools\classify_hits_01.py | 109 | contains "PATH = re.compile(r'^(?:[A-Z_0-9]+(?:<[^>]*>)?, )?"
C36 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\tools\classify_hits_01.py | 177 | contains "kind = 'outside'"
C37 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 25 | contains "294503ae8af95df8b0b885f4b1e38e3dd6c3a7ed16466f58d8db9db9caf9cee8 34922664 ./read.trace"
C38 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6496_meta.json | regex .rc.: 255 | exactly 1
C39 | sha | T5\net_tools\records\reconnect_20261208_173159.txt | 6df9fe5e6be10ef343da242115f8b961718b4946d8ffb2f8550b181de0af2432
C40 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6497_meta.json | regex .request_sha256.: .cc52e1b7f14f936d603a7c272d2b5892f8bab962becf1a6590cceb5e28e28cf5 | exactly 1
N01 | nocode | supplement 01 classification counts of trace hits, tool provenance, plants, r2 identity and the network reconnect
```
