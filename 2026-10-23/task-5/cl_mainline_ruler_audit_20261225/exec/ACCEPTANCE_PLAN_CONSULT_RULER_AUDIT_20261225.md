# 验收计划：尺子复盘的跨家族咨询（派发 454ca3a0…）

写于 2026-12-25 15:10，在第一次运行检查之前记下本件摘要。此前已做两件事：对七份原件逐份扫描（D 报路径与账号，F 报一个地址，其余 CLEAN），并运行了拼包脚本一次。

检查脚本 `exec\tools\check_consult.py` d77808bbc18e740b59c0592c6220e850172043493113c72ea71dd332f9426da5（发送前 pre，收到后 post）
拼包脚本 `exec\tools\build_package.py` 05f17e951d430c5065f96a1ee9e954dd693ff1e1a6a023ccda402a99a763bfa1
组请求脚本 `exec\tools\make_request.py` 9d9a8881aa2bcab854c6076ea3ae5cf9b5d841267c5a2c0c053353f08aa82743
发送脚本副本 `exec\consult.py` b9a44f7c5fef69bd524385a4ebbab422e4ab512c0a53aa70e387f848c05b3a2c（与原件只差第 31 行的上限）
拼包记录 `exec\records\BUILD_RECORD.json` ca91b0f742d4385a17bbc67f9e9067a79082728efe8d484f4fdc61efb198745c（7 处占位替换）

| 行 | 要成立的（派发第四节） | 检查与期望值（来源） | 必过的例子 | 必拒的单项反例 |
|---|---|---|---|---|
| A1 | 问题与六份原件除占位替换外逐字节等于原文件 | 按标签切开，次序为问题、A 至 F；原件摘要等于派发 C03 至 C09；逐行比对，只有记录里的 7 处可以不同，且原文长度与记录相同，差异清单为空；发出后 SENT.json 的 body_sha 等于包的摘要 | QUESTION.md | 删掉 C 的一行；改占位所在行的一个字 |
| A2 | 请求参数与第三节四项逐项相同 | gpt-6.3-astra、max、120000、后台（派发第三节）；input 等于包的全文；回执里的上限和强度相同 | request.json | 上限改成 100000 |
| A3 | 发送前扫描是 CLEAN | 派发 C12 绑定的扫描脚本，返回码 0，末行 RESULT CLEAN | QUESTION.md | 末尾加一行假地址，应返回 1 |
| A4 | 目录里没有文件含密钥 | 逐文件查形如密钥的字符串和环境变量里的实际值，应为 0 个；只打印文件名 | exec 全目录 | 内存里放一段形如密钥的字符串 |
| A5（自加） | 创建请求只发一次，防重复花费 | 用替身接口跑真实发送代码，创建计数 1；发出后只有一套回执且编号一致 | 没有 SENT.json 的临时目录 | 已有 SENT.json 时再发，创建计数 0，报 FileExistsError |
