# 交付：基线角色的跨家族咨询，答复已收到

Tier 1 - 若有错，损失一轮咨询和它的接口用量；重发一次即可恢复 [N01]。
Action: none

写于 2026-12-26 00:26，执行方「跨家族咨询（三模型）」。对应派发 289d777d… [C01]。

## 一　结果

- 答复 ANSWER.md [C02]，状态 completed，没有截断 [C03]。
- 回执 RECEIPT.json [C04]。用量：输入 56633、输出 43746（其中推理 33395）、合计 100379 [C05]。
- 创建请求在 00:09:28 记下并发出，答复在 00:25:23 收到 [C06][C04]。只创建了一次 [C07]。
- 接口没有因长度拒收，Material E 和 F 都保留在包里，没有去掉 [C08][C07]。
- 答复分七节，与问题的七个部分一一对应，前有总评，末有总结 [C02]。我只看了标题、开头和结尾，没有评价内容 [N02]。答复是据含 DenseTNT 内部读数的包写的，保护级别同问题、A、B [N02]。

## 二　咨询包与占位替换

- 包 QUESTION.md [C08]，拼包记录 [C09]。标签行写作 `===== Material A =====` 的样式，不带路径 [N02]。
- 占位替换 0 处 [C09]。拼好后直接扫描即为 CLEAN [C10]；扫描脚本不查的机器名、账号、服务器路径另查，也是 0 处 [C11]。
- 按“别的字不动”随包发出的：C 里的“施教授”，G、H 的负责人原话，正文里 241 这类机器简称，以及 T5 下的相对路径 [N02]。

## 三　验收

- 验收计划 [C12]，摘要在第一次运行拼包、扫描和检查之前记下 [C13]。
- 发送前检查一次全部通过，每条的反例按预期被拒 [C11]。收到后检查全部通过 [C03]。
- 发送脚本副本 [C14] 与上次那份逐字节相同，与绑定原件只差第 31 行：上限 120000，读包按字节 [C11]。

## 四　第 0 步与前提文件

- 派发旁的 CLAIMS 回执末行 PASS，摘要与收到的派发相同 [N02]。没有发现与派发理由矛盾的文件 [N02]。
- 前提：问题与八份原件，摘要逐件等于派发所列 [C11]（若不同，“咨询看到的是原文”不成立）；request.json [C15] 与 SENT.json [C06]（若不同，参数与字节的结论不成立）；RECEIPT.json [C04]（若不同，状态与用量不成立）；发送脚本副本 [C14]（若不同，“只差第 31 行”不成立） [N02]。
- 工具：拼包脚本 [C16]、检查脚本 [C17]、组请求脚本、由上次脚本改写的 derive.py、扫描脚本、写本件的 make_delivery.py [N02]。背景：总表（六）第一版、上一次的脚本和交付件 [N02]。
- 应有却不存在的文件：无 [N02]。没有连接服务器，没有打开三个密封判断目录 [N02]。

## 五　破坏性命令扫描

- 会话扫描原样在 records\scan_session_run01.txt，从本派发的第一个工具调用起，到收件核对为止，共 19 次调用 [C18]。会话记录把部分调用重复写了一遍（时间为 None 的行）；写本件和过闸门在扫描之后，不在其内 [N02]。
- 列在 ssh 下的一行是扫描命令自己，命令里有 ssh 字样，并没有连接 [N02]。
- 删除只有检查脚本自建自删的替身目录 [N02]。T5 内只写了 exec；另在我自己的记忆目录里加了一个文件和索引里的一行 [N02]。
- `neg\` 里有两份没有发出的本机文件：与发出的包相同的一份，和加了假地址的反例；两份都含内部读数，保护级别同问题、A、B [N02]。

```claims
C01 | sha | T5\cl_mainline_consult_baseline_20261226\DISPATCH_CONSULT_BASELINE_ROLE_20261226.md | 289d777d3c1e6636fe008dea55b89c5388986b0b8d8c9f92318d79928942d347
C02 | sha | T5\cl_mainline_consult_baseline_20261226\exec\ANSWER.md | df9520bad1de7ac4af9c059e66952fe91c590a703808b44e075af2f06cd537bf
C03 | sha | T5\cl_mainline_consult_baseline_20261226\exec\records\check_post_run01.txt | 4b5a03ef1eabbe44b5371e1a5aac41845860a717be1c7e2e8b3e2f9c60ed65fe
C04 | sha | T5\cl_mainline_consult_baseline_20261226\exec\RECEIPT.json | a67c1084b451ac64bb23752ad110452ac4a4f6c654d0b92758b47702c35f5a54
C05 | line | T5\cl_mainline_consult_baseline_20261226\exec\RECEIPT.json | 22 | contains "100379"
C06 | sha | T5\cl_mainline_consult_baseline_20261226\exec\SENT.json | d940d8b7964f8e82a77fcf6b0842fcbaa2f2da3c1378c703592c09ff0ed9c5c0
C07 | sha | T5\cl_mainline_consult_baseline_20261226\exec\ACK.json | 577b6cc4e621f62c9d8a58a2611c11e11dc3a4def173c75c13492010f0558ab2
C08 | sha | T5\cl_mainline_consult_baseline_20261226\exec\QUESTION.md | 406bd1361841059a8859325211fd3112e6f04eac29f4ea0b5c460738f7b868ce
C09 | sha | T5\cl_mainline_consult_baseline_20261226\exec\records\BUILD_RECORD.json | 924820377448dcdd8575bb67b4b12f2d706e4db8736722a3f4ace712cf3c2dfa
C10 | sha | T5\cl_mainline_consult_baseline_20261226\exec\records\scan_before_run01.txt | 3091003c6fe0d5b38304eb18cd3ecc731aa563dd3a01b4b23bae912ccf76bac4
C11 | sha | T5\cl_mainline_consult_baseline_20261226\exec\records\check_pre_run01.txt | 719d3e7da624b645522820339bcb367adde8324a23b285681cac3372d305f691
C12 | sha | T5\cl_mainline_consult_baseline_20261226\exec\ACCEPTANCE_PLAN_CONSULT_BASELINE_ROLE_20261226.md | 94730cf673171b874db807e43a6ef5c88c47819fc7d7fe4cb7906ac47021e9f6
C13 | sha | T5\cl_mainline_consult_baseline_20261226\exec\records\plan_sha_before_first_run.txt | ed809a8a4d63a178ecce354944b0931fec0729e8700a61d97371b83a99f8dd97
C14 | sha | T5\cl_mainline_consult_baseline_20261226\exec\consult.py | a8226728adfb2f263da04a9dd3536a3da3590ff592199aff1edc85d91763d36d
C15 | sha | T5\cl_mainline_consult_baseline_20261226\exec\request.json | 7cfd6d65971d5e91453bffd9668d72d45e8b483d720dfe0d9c57cca5098e423d
C16 | sha | T5\cl_mainline_consult_baseline_20261226\exec\tools\build_package.py | 3a1e3e9e5fae05a002bb77be5e71199bd3fe051132829f81d8fcf86618629b28
C17 | sha | T5\cl_mainline_consult_baseline_20261226\exec\tools\check_consult.py | 91f53a9dc99be28f70d88a55bcfafffe3390bb264adda57cc1d2887339aa5bed
C18 | sha | T5\cl_mainline_consult_baseline_20261226\exec\records\scan_session_run01.txt | b311d20d52cf576e0824252d7691a1730f24ebe816281258ddad17a2f780346e
N01 | nocode | 分级说明
N02 | nocode | 执行方对本次所做和所见的陈述
```
