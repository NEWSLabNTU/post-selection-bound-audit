# 验收计划：登记页外审组包（派发 78c2b52c…）

写于 2026-12-23 01:29，科研（11）。在第一次运行核查脚本之前记下本件摘要。

组包脚本 `exec\tools\build_package.py` 703fd93daffddd9c55f1668633edf68406082cce8d4bdf2a1bc3dd8c06c110aa
核查脚本 `exec\tools\check_package.py` 536cbbb37bcfe15e3f8057753fe6be2f4f2ecf0f501a9b6fd9b5a6b0cbd7ecee
反例与总跑 `exec\tools\run_checks.py` 9f2da996cd38a4ea0ffd6bfaca44eb5ccdb48452b07b40fa2af685cdfb8b2327

| 行 | 要成立的 | 检查与期望值（来源） | 必过的例子 | 必拒的单项反例 |
|---|---|---|---|---|
| R1 | 包里每一段都能对回原件的文件和行号，除换掉的服务器路径外逐字相同 | check_package.py R1：每行材料按“行号 + 文件”取原件该行，服务器路径换成 `[server path]` 后必须逐字相等；D1–D6 的文件和摘要必须等于派发 C01–C06（派发原文）；全文块必须是 1..N 全部行；节选只在绑定行前后两行内且含绑定行；D1 声明块里全文之外的每一行声明恰好出现一次（节选、只绑摘要或未放入） | stage01 包 | neg_r1_onechar：D2 第 65 行改一个字母；neg_r1_dropline：删掉 D3 第 40 行 |
| R2 | 包里没有 DenseTNT 读数、地址、账号、密钥 | check_package.py R2：整包逐行查服务器路径、IPv4、账号字样、密钥字样，命中即不过；提到 DenseTNT/dense/S6 且带小数、等号数字或 mm/% 的行，必须逐行在我判读过的允许表里（只收设计文字），否则报出；节选文件名不得是标签、真值、私表、逐窗一类 | stage01 包 + 允许表 | neg_r2_dense：塞进一行“DenseTNT pooled L = 0.734 …”；neg_r2_path：把 D2 第 83 行换回原服务器路径 |
| R3 | 发出的字节与检查过的字节相同 | check_package.py R3：request.json 必须等于 consult.py 断言的请求（模型、强度、上限照 consult.py 第 31 行），input 的 UTF-8 字节等于 QUESTION.md；发出前 presend 再核登记页摘要、QUESTION.md 与 request.json 摘要、consult.py 副本摘要；发出后 SENT.json 的两个摘要必须等于核过的值 | stage01 包 | neg_r3_request：request.json 的 input 改一个字母 |
| X1（未列出的性质） | 只问派发的两问，不加问题 | check_package.py X1：派发第 12、13 行逐字在包头；包头问号恰为 2 个 | stage01 包 | neg_x1_question：包头加第三问 |

允许表：第一次运行不带允许表，输出被标记的 DenseTNT 行；我逐行判读后写入 `exec\tools\ALLOW_DENSE_r1.txt`，只收设计文字，每行写理由。读数一律不收。

X1 防的是：多出一问会改变审查范围，派发明令“不加别的问题”。
