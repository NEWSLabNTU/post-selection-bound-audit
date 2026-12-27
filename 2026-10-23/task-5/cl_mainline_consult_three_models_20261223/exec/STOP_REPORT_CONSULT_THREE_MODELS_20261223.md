# 停报：三模型咨询包里有服务器地址，没有发送

Tier 1 - 若有错，损失一次重拼包的时间；重拼一次即可恢复 [N01]。
Action: none

写于 2026-12-23 12:12，执行方「跨家族咨询（三模型）」。对应派发 b4126e9e… [C01]。

## 一　结论

- 没有向 OpenAI 接口发出任何请求，没有生成 request.json，也没有读取密钥 [N02]。
- 停下的依据是派发第三节：“发之前你自己再扫一遍包：服务器地址、账号、密钥、标签、逐窗数值，见到任何一样就停下不发” [C02]。
- 咨询包的摘要与派发一致 [C03]，问题在包的内容。

## 二　看到了什么

- QUESTION.md 有 7 行带完整的服务器 IPv4 地址：第 764、799、800、802、803、804、805 行 [C04]。涉及两台服务器 [C04]。
- 这 7 行都在 B3（总表（四））的声明块里，地址是 ssh_log 目录名的一部分，不影响任何读数 [N02]。
- 同一次扫描里，服务器路径、账号、密钥、带编号的场景或窗，各为 0 处 [C04]。
- 标签和逐窗数值，我另用检索看了含“逐窗、标签、真值”字样的行和数字密集的行，没有见到 [N02]。这一项是人工判读，没有逐字读完全包 [N02]。
- 包里还有机器代号（如 241、142）和本机的 T5 目录名 [N02]。我没有把它们算作地址；如果您认为也不该外发，请在重拼时一并处理 [N02]。
- 前两次外发的包用同一脚本扫过，这几类都是 0 处 [C04]。

## 三　为什么拼包时没有拦住

- 拼包脚本的地址规则要求地址前面是词边界 [C05]。目录名写成“编号_地址”，下划线也算词字符，边界不成立，规则对这 7 处一处也没匹配到 [C04][N02]。

## 四　需要主线做的

1. 另存一份拼包脚本，把地址那一段规则换成扫描脚本里的 IP 规则 [C06]，用新文件名重拼 [N02]。按这条规则，现包里只会替换上述 7 处 [C04]。
2. 用扫描脚本 [C06] 对新包跑一次，应当是 CLEAN [N02]。
3. 给出绑定新摘要的派发 [N02]。收到后我写验收计划，再发送一次 [N02]。

## 五　没有做的

- 没有改咨询包，没有写验收计划和请求文件，因为要绑定的摘要会变 [N02]。
- 没有读取本机的密钥变量，没有连服务器，没有联系别的会话 [N02]。

```claims
C01 | sha | T5\cl_mainline_consult_three_models_20261223\DISPATCH_CONSULT_THREE_MODELS_20261223.md | b4126e9e9aad0028cc6140ae185c1bb55fefa34612d517ff8689123190d6a9b3
C02 | line | T5\cl_mainline_consult_three_models_20261223\DISPATCH_CONSULT_THREE_MODELS_20261223.md | 25 | contains "见到任何一样就停下不发"
C03 | sha | T5\cl_mainline_consult_three_models_20261223\QUESTION.md | c7df7b9c3cd545e067d0ce0adcc8523b4d1ea4cdb68b68f54c76ef3b17dcdf84
C04 | sha | T5\cl_mainline_consult_three_models_20261223\exec\records\scan_run01.txt | 3ff71fb928360d967db17f605143ea18e87f716f0c2710f694df3e42c82afc1f
C05 | sha | T5\cl_mainline_consult_three_models_20261223\build_question.py | c6b0c4d42eaf54957dd4870383eb85c46db2f202308a59cc8b8f2ba8cc63ec2b
C06 | sha | T5\cl_mainline_consult_three_models_20261223\exec\tools\scan_package.py | 462831facedaf5d97404bcc046afed81f2bcd2054ae711dad34d1d26e4deb827
N01 | nocode | 分级说明
N02 | nocode | 执行方对本次所做、所见和建议的陈述
```
