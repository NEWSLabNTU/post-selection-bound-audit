# 交付：机制读取设计页的跨家族复核，答复已收到

Tier 1 - 若有错，损失一轮咨询和它的接口用量；重发一次即可恢复 [N01]。
Action: none

写于 2026-12-26 10:42，执行方「跨家族咨询（三模型）」。对应派发 0625d8d5… [C01]。

## 一　结果

- 答复 ANSWER.md [C02]，状态 completed，没有截断 [C03]。
- 回执 RECEIPT.json [C04]。用量：输入 55708、输出 42179（其中推理 33268）、合计 97887 [C05]。
- 创建请求在 10:28:31 记下并发出，答复在 10:42:15 收到 [C06][C04]。只创建了一次 [C07]。
- 接口没有因长度拒收，Material D 和 E 都保留在包里，没有去掉 [C08][C07]。
- 答复分七节，与七个问题一一对应，前有总评，末有放行建议 [C02]。总评的原话是 “revise before authorizing the truth read” [C02]。我只看了标题、开头和结尾，没有评价内容 [N02]。
- 答复是据含 DenseTNT 内部读数的包写的，与总表同级保护，不外传 [N02]。

## 二　咨询包与占位替换

- 包 QUESTION.md [C08]，拼包记录 [C09]。标签行写作 `===== Material A =====` 的样式，不带路径 [N02]。
- 占位替换 0 处 [C09]。拼好后直接扫描即为 CLEAN [C10]；扫描脚本不查的机器名、账号、服务器路径另查，也是 0 处 [C11]。
- 按“别的字不动”随包发出的：F 的负责人原话，B 里的投稿截止日期、负责人离开台北的日期、封存判断的文件名和结算状态，241 这类机器简称，以及 T5 下的相对路径 [N02]。封存的概率不在包里 [N02]。

## 三　验收

- 验收计划 [C12]，摘要在第一次运行拼包、扫描和检查之前记下 [C13]。
- 发送前检查一次全部通过，每条的反例按预期被拒 [C11]。收到后检查全部通过 [C03]。
- 发送脚本副本 [C14] 与上次那份逐字节相同，与绑定原件只差第 31 行：上限 120000，读包按字节 [C11]。

## 四　第 0 步与前提文件

- 派发旁的 CLAIMS 回执末行 PASS，摘要与收到的派发相同 [N02]。没有发现与派发理由矛盾的文件 [N02]。
- 前提：问题与六份原件，摘要逐件等于派发所列 [C11]（若不同，“复核看到的是原文”不成立）；request.json [C15] 与 SENT.json [C06]（若不同，参数与字节的结论不成立）；RECEIPT.json [C04]（若不同，状态与用量不成立）；发送脚本副本 [C14]（若不同，“只差第 31 行”不成立） [N02]。
- 工具：拼包脚本 [C16]、检查脚本 [C17]、组请求脚本、由上次脚本改写的 derive.py、扫描脚本、写本件的 make_delivery.py [N02]。背景：总表（六）第二版、上一次的脚本 [N02]。
- 应有却不存在的文件：无 [N02]。没有连接服务器，没有打开封存判断的目录 [N02]。

## 五　破坏性命令扫描

- 会话扫描原样在 records\scan_session_run01.txt，从本派发的第一个工具调用起，到收件核对为止，共 16 次调用 [C18]。会话记录把部分调用重复写了一遍（时间为 None 的行）；写本件和过闸门在扫描之后，不在其内 [N02]。
- 列在 ssh 下的一行是扫描命令自己，命令里有 ssh 字样，并没有连接 [N02]。
- 删除只有检查脚本自建自删的替身目录 [N02]。T5 内只写了 exec；另在我自己的记忆目录里加了一个文件和索引里的一行 [N02]。
- `neg\` 里有两份没有发出的本机文件：与发出的包相同的一份，和加了假地址的反例；两份都含内部读数，与总表同级保护 [N02]。

```claims
C01 | sha | T5\cl_mainline_consult_second_use_20261226\DISPATCH_CONSULT_SECOND_USE_DESIGN_20261226.md | 0625d8d58f26d7697e2addb333dfe8869c91332b132389b4457ba19c03131cc3
C02 | sha | T5\cl_mainline_consult_second_use_20261226\exec\ANSWER.md | 7c4f595a911d05fa209e2c0636558e5eae1d8bf74909c0c42e1c55762823e65c
C03 | sha | T5\cl_mainline_consult_second_use_20261226\exec\records\check_post_run01.txt | bb2528963e925f0dd1e57e2a0886e28e3fcc64c68694d6ad7b4800c6c858b4dd
C04 | sha | T5\cl_mainline_consult_second_use_20261226\exec\RECEIPT.json | 5f17a31eafc1f5aa8acab5f5c1b4992e027f5fbcdc35764c543ba1159c1f49b2
C05 | line | T5\cl_mainline_consult_second_use_20261226\exec\RECEIPT.json | 22 | contains "97887"
C06 | sha | T5\cl_mainline_consult_second_use_20261226\exec\SENT.json | 3d89af5d55e29c9c7abd671e3c29a79090865233bde99cbe71d59ab1fec388f2
C07 | sha | T5\cl_mainline_consult_second_use_20261226\exec\ACK.json | b7f7cd3e99371fcae60f1c49c5602b822109879d88eea7052f108bd3481bc1d7
C08 | sha | T5\cl_mainline_consult_second_use_20261226\exec\QUESTION.md | 58142d6656461ba694430d59c47fdc0caef82d35b30f65f4d60ab22459b63f34
C09 | sha | T5\cl_mainline_consult_second_use_20261226\exec\records\BUILD_RECORD.json | 8cc8bfa2c515be01e56fd117532997e4e38d49c181d51d470d81d1daa3d1bded
C10 | sha | T5\cl_mainline_consult_second_use_20261226\exec\records\scan_before_run01.txt | d6a767a2392dd20cffd1414db460cf3f2c04a52e6d186a0d2d02da39e4240f14
C11 | sha | T5\cl_mainline_consult_second_use_20261226\exec\records\check_pre_run01.txt | 251cc7092b2e270f16eaf1d160883ce26e6115a73e300c7127d9e6d34ef3d756
C12 | sha | T5\cl_mainline_consult_second_use_20261226\exec\ACCEPTANCE_PLAN_CONSULT_SECOND_USE_20261226.md | ecf6cc530c6dc89be60bca6032aeefc87e49aa930f9de18d529a5355703e5ddc
C13 | sha | T5\cl_mainline_consult_second_use_20261226\exec\records\plan_sha_before_first_run.txt | 784279e0672fcad7d86c251f4ef096183a5283295cd1c692ee3ba04d49829cfe
C14 | sha | T5\cl_mainline_consult_second_use_20261226\exec\consult.py | a8226728adfb2f263da04a9dd3536a3da3590ff592199aff1edc85d91763d36d
C15 | sha | T5\cl_mainline_consult_second_use_20261226\exec\request.json | c020265cd345e1b9afa693f84f98a589a8c43822619fec4d481c97a3b5eedbab
C16 | sha | T5\cl_mainline_consult_second_use_20261226\exec\tools\build_package.py | e88a611c099e7a9d8dc79d950b673e93097a7ae4a7e693091ceee91e53572476
C17 | sha | T5\cl_mainline_consult_second_use_20261226\exec\tools\check_consult.py | fb20722be3ff0fdeab46c08e0b518ae3873342c45d6908408805be119cf9dd8a
C18 | sha | T5\cl_mainline_consult_second_use_20261226\exec\records\scan_session_run01.txt | e4509132ad201f250844e074c8128964e7fc0a9b8523d6c2c63e0e4b7f6cd7eb
N01 | nocode | 分级说明
N02 | nocode | 执行方对本次所做和所见的陈述
```
