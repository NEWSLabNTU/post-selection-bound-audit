# DenseTNT-CL1330-T1-a01-four-r3 本机离线核对

本轮只核 render 和替身，无现场令。原 four_pc01/PINS.txt 六项逐一相符。该版 receive.py 第169行只核前缀，故不得单独使用。新外层 gate.py 独立于原冻结件，保持请求和协议字节不变。

台北原岗后续获单独指示时，从 T5 用原 python -IB 载入本目录 gate.py，仅原保管人使用 after_handoff(order, preconditions)。每次先核原六件、PC bind241.json 原字节以及原配置。order 只收四个独立交接字段 receipt、configuration、request_sha256、binding。前二者分别是原 #10458 同号签收封装全长摘要与 bind241.configuration 原值，后两者必须来自独核交接。全部逐字核对，不接受截短、默认或自动补填。preconditions 沿用原 11 项实证，不自动置真。仅原令实到后才可核其当时状态。本轮没有调用 after_handoff、receive_once 或真实保管通道。

offline(order) 只在内存中核原 24 指纹文件摘要、生成完整原请求、核请求 SHA 及绑定，输出仅限行政摘要。为防生成和交付之间变动，未来实发仍在进原独占收件之前对同一已核代码在内存中生成的实际请求再核两摘要，不二次发站。指纹、原签收和请求正文不在本目录保存。OFFLINE.json 只含离线核对的行政摘要。

test_gate.py 仅合成，禁止调用真实入口。此核验不证明当时排他、未用、无在途或实站可达。这些事实须由原岗依当时交接确认。
