"""Write the delivery draft; claim digests are computed from the files on disk; the gate fills the time."""
import hashlib
from pathlib import Path
EX = Path(__file__).resolve().parents[1]; R = 'cl_mainline_consult_second_use_20261226'
F = [('C01','DISPATCH_CONSULT_SECOND_USE_DESIGN_20261226.md'),('C02','exec/ANSWER.md'),('C03','exec/records/check_post_run01.txt'),('C04','exec/RECEIPT.json'),
 ('C06','exec/SENT.json'),('C07','exec/ACK.json'),('C08','exec/QUESTION.md'),('C09','exec/records/BUILD_RECORD.json'),('C10','exec/records/scan_before_run01.txt'),
 ('C11','exec/records/check_pre_run01.txt'),('C12','exec/ACCEPTANCE_PLAN_CONSULT_SECOND_USE_20261226.md'),('C13','exec/records/plan_sha_before_first_run.txt'),
 ('C14','exec/consult.py'),('C15','exec/request.json'),('C16','exec/tools/build_package.py'),('C17','exec/tools/check_consult.py'),('C18','exec/records/scan_session_run01.txt')]
rows = ['%s | sha | T5\\%s\\%s | %s' % (c, R, p.replace('/', '\\'), hashlib.sha256((EX.parent/p).read_bytes()).hexdigest()) for c, p in F]
rows.insert(4, 'C05 | line | T5\\%s\\exec\\RECEIPT.json | 22 | contains "97887"' % R)
rows += ['N01 | nocode | 分级说明', 'N02 | nocode | 执行方对本次所做和所见的陈述']
T = '''# 交付：机制读取设计页的跨家族复核，答复已收到

Tier 1 - 若有错，损失一轮咨询和它的接口用量；重发一次即可恢复 [N01]。
Action: none

写于 {{NOW}}，执行方「跨家族咨询（三模型）」。对应派发 0625d8d5… [C01]。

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

- 会话扫描原样在 records\\scan_session_run01.txt，从本派发的第一个工具调用起，到收件核对为止，共 16 次调用 [C18]。会话记录把部分调用重复写了一遍（时间为 None 的行）；写本件和过闸门在扫描之后，不在其内 [N02]。
- 列在 ssh 下的一行是扫描命令自己，命令里有 ssh 字样，并没有连接 [N02]。
- 删除只有检查脚本自建自删的替身目录 [N02]。T5 内只写了 exec；另在我自己的记忆目录里加了一个文件和索引里的一行 [N02]。
- `neg\\` 里有两份没有发出的本机文件：与发出的包相同的一份，和加了假地址的反例；两份都含内部读数，与总表同级保护 [N02]。

```claims
@ROWS@
```
'''
with (EX/'DELIVERY_CONSULT_SECOND_USE_20261226.md').open('xb') as f:
    f.write(T.replace('@ROWS@', '\n'.join(rows)).encode('utf-8'))
