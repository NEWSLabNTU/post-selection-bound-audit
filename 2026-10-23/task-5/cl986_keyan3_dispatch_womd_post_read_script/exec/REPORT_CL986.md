# CL986 补充说明 05 读取后脚本定稿与演练

Tier 1 - 本件报告合成真值演练上的检验；正式统计量仍待另行批准。
Action: none

## 交付与披露

定稿为 post_read.py，SHA-256 `3dc9ca80e1e63decd5787132eb4d2a35f93c8fceffb9fcd50006f3ee0caa6bf7` [C01]。定稿在正式读取放行之后，本次对正式根仅执行指定四件的 stat。统筹已记载原定时间次序的偏差。本轮未在正式数据上运行，未推送时间戳。[C03][C10][N01]

第一版验收计划首次运行前固定为 `a148d05032246b93112ec98bcee2e6f80fd6b28017e7934869540dace0ad1e3e` [C11]。定稿验收计划为 `fe832db526b798811ba9001bd4ff915c73a5a5f5782d0096c8262659ae8ef451` [C02]。各次 SSH 请求在启动 Python 前验证计划与脚本 SHA。三版判据相同；终版在演练根复验，SSH 6104 的登记退出码为 0。[C02][C04][C12]

SUPERSEDED-OK ACCEPTANCE.md 首次运行前留存的原始计划用于证明时间先后；终版使用 C02。

## 第一步与冻结代码

241 的 6101 原始输出列出三颗账本 HEADER、INDEX 的六个实测摘要，以及演练 A 对应四件的字节数和 SHA。六个摘要与配置相符。正式种子 06、07、08 的 ARM_GAINS.csv 分别为 2656844、2647586、2606149 字节；正式 joint/READINGS.json 为 46464 字节。正式根只对这四个点名路径取存在性及字节数。[C03]

dev35 的 arms.py 给出场景与行号，readings.py 给出 W1、W2 的对照归约，endpoints.py 作为绑定核对。实际导入 draws.py 生成矩阵并归约。draws.py 第 23 行起的 build_matrix 以最终名单长度为输入，按 compact_ordinal 对齐场景；common.py 中的 PCG64 种子 20261115，先生成 2000 行，后生成 18000 行，按原序拼接。矩阵用于所有场景重抽。重抽内固定组、分点、份额和拟合结果。四份冻结代码摘要见文末 C05–C08。[C01][C05][C06][C07][C08]

## 结果

三颗演练种子均过闸。W1/W2 的点值和两端逐一与演练联合输出比较，最大绝对差见原始输出 anchor_max_abs_mm，小于登记容差 1e-9 mm。三颗违反数均为 0，三项方向条件逐颗成立。安慰剂按登记随机流各做 200 次，各有 200 次可报告，排零次数依种子顺序为 8、15、13。此比例只作描述。[C04]

单变量反例逐一触发预期失败：收益反号使锚点不符；账本侧位移错开一个场景使 4670 个种子－场景对违反界；以等大的最小位移组替换 G 使方向不符；用不同种子构造的矩阵使锚点带不符。这些是对核对的效力测试。演练输出不能用来判定 WOMD 正式结果。[C04][N01]

## 与登记的逐项对照

第 2 节的两个增量、出手的行号、位移、严格大于线性分点、场景等权、种子先平均、固定重抽和边界，按登记实现。第 3 节报告支持、份额、贡献、每毫米收益和描述性带，按不同场景数应用小格规则。第 4 节四项均在合成真值演练实跑；不同之处是定稿时序，见上。第 5 节按两项无标签指示量逐颗出四格，第 6 节的量未计算。反例只在演练入口执行。[C01][C04][C09][N01]

第一次运行后，第二版把未来可选运行根与演练专属反例分开，并补小格打印约束。CL298 仅离线复核第二版；第三版补了小样本下的池化计数、等位移空组的“分组无区分力”、描述性带标签与两句登记方向措辞。审查方用本机合成例复现这些边界，并在 241 将第三版完整重跑。第一次 SSH 连接受沙箱限制，6100 返回 255；随后沿同一包装器通过权限核准，6101、6102、6103、6104 分别完成现场清点和三版演练。本会话无子代理调用。无正式产物读取或摘要计算，无 GPU 运算；写入位置为本机 exec 与 SSH 回执、241 的 CL986 工作目录。[C01][C03][C04][C09][C12][N01]

```claims
C01 | sha | cl986_keyan3_dispatch_womd_post_read_script/exec/post_read.py | 3dc9ca80e1e63decd5787132eb4d2a35f93c8fceffb9fcd50006f3ee0caa6bf7
C02 | sha | cl986_keyan3_dispatch_womd_post_read_script/exec/ACCEPTANCE_R3.md | fe832db526b798811ba9001bd4ff915c73a5a5f5782d0096c8262659ae8ef451
C03 | sha | cl986_keyan3_dispatch_womd_post_read_script/exec/STEP1_RAW.txt | 30e019d0c5b92a9b7136f5f5db03fc539fc8f2794c499a2275608064438205b0
C04 | sha | cl986_keyan3_dispatch_womd_post_read_script/exec/REHEARSAL_FINAL_RAW.txt | c331a1f9d6a11b5df0567170635f4737115da70fc3a08f7670c11d8951137a1c
C05 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/arms.py | acdae238b5a855b1fe33fb16c459f98e7734fc0885dc76a437516819662f8bb7
C06 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/readings.py | b21747f48262a55359320a14e701b647f20c0b31e146774fdffc6dd8474b2bdd
C07 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/draws.py | 526e1b3dfff77039b788549c89ddf8bb434d821c0dbb253629118506928d2b85
C08 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/endpoints.py | bcff38ef2089b4e9dfc3f381d7ff0116231f9d81c9b2dd6c49ebb736c50073b8
C09 | sha | cl986_keyan3_dispatch_womd_post_read_script/exec/EDGE_CASES.json | de5900a376851ce6906afc48d980b36071b49e6b2e89985b36f032e6278ce753
C10 | sha | cl978_keyan3_gate_cl436_formal_terminal/GATE_CL978_CL436_FORMAL_TERMINAL.md | ff60744e43d2838fe1ee7031e36f0ab78f5069465fbefb20f0a45866b8e9a69f
C11 | sha | cl986_keyan3_dispatch_womd_post_read_script/exec/ACCEPTANCE.md | a148d05032246b93112ec98bcee2e6f80fd6b28017e7934869540dace0ad1e3e
C12 | sha | cl131_post_seed2_tools/phase_b/ssh_log/6104_10.4.42.241/request.txt | 59be2f5cd000700c0bf6ca746a5f26f9f85ecf06dda6d928b4213b1fd273a199
N01 | nocode | 本轮执行范围、版本变化及研究解释边界。
```
