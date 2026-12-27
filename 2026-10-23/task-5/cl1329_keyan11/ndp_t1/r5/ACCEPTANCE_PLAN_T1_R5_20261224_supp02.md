# 验收计划补充二：241 上带先封的整链 r07（科研（11），2026-12-24）

接 ACCEPTANCE_PLAN_T1_R5_20261223.md（9b1e5b6d…）和补充一（eca6fb66…）。依据：补充三 SUPP03_NDP_T1_WALK36_AND_C_DRIVE_20261224.md（43ab8a21…）第二节的验收表；负责人 12-24 的裁定 ORDER_OWNER_R07_NOW_20261224.md。本补充写在验收脚本第一次在 241 上运行之前；本机只用自造的假目录跑过一次冒烟（acc_smoke01_run01.txt 530d7d86…），那一次不算验收。

被检对象：241 上 r07 的根目录 /home/thsxw/cl1330_ndp_t1_NDPNet-T1-REHEARSAL-r07（若 r07 按规停下，就是 S5 退出后自动起的 r08），对照 r03。
起跑与守候：run_t1s7_01.sh b805920c…（内含守候脚本 sup_t1s7_01.sh bab9e736…），由 build_t1s7_01.py 30c7a3be… 从 run_t1s7.template.sh aa0166b2…、sup_t1s7.template.sh 74c6caa9… 生成；241 上的只读试跑 sup_probe_01.sh 3a1b7f8e…。
检查脚本：acc_t1s7.py 155b4d80…；发送模板 run_acc_t1s7.template.sh 6867d225…；生成脚本 build_acc_t1s7.py aa372b69…；导出程序 ndpx3.py 0a90b843…（原样，不改）。

| 行 | 性质 | 护住什么（补充三） | 检查与期望值的来源 | 必须通过的情形 | 必须不通过的单项违例 |
|---|---|---|---|---|---|
| E1 | 三颗都在策略训练之前封上，比对都相同 | 断了还能不碰标签补出这一颗 | result.json 的 seal_log 每颗恰好一条 sealed、一条 compare equal；early_seal/<种子>/ 恰好五个文件；SEAL.json 的阶段是 before policy training，所记摘要等于三个文件的流式摘要；compare.json 为 ok、无差异；另行独立比对：两个文件与正式写出的逐字节相同，seed.json 去掉 controls 后相同；SEAL.json 的写入时间晚于该颗 seed start、早于该颗第一条 policy start（期望值来自 seal36.py 的模块说明和补充三表格第一行） | r07 的真实产出 | 去掉一条 sealed；compare.json 改成 ok 为假；SEAL 时间挪到 policy start 之后。任一被放过，本行即 FAIL |
| E2 | 每颗的 actions.jsonl、components.npz 与 r03 逐字节相同 | 登记的读数不因先封而变 | 两边流式 SHA-256 相比，只打印 EQUAL 或 DIFFERENT 和字节数（期望来自补充三表格第二行） | r07 对 r03 | 拿 r07 第一颗对 r03 第二颗，必须 DIFFERENT |
| E3 | 合并判读照样通过 | 正式流程不受影响 | result.json：status complete、judge ok 为真、journal 名单与 r03 相同 | r07 | 把 judge ok 改成假的副本，必须不过 |
| E4 | 用真正的导出程序跑这一份，取回件里没有先封的东西 | 保管边界 | ndpx3.py 原样，由它自己的入口 run() 以演练方式跑（与 12-23 对 r01、r02 的用法相同）；记下它打开的每个文件：都在它自己列名的输入里，没有一个在 early_seal 下，没有一个与先封件逐字节相同；运行期间没有以 early_seal、SEAL.json、compare.json 为名的打开；输出里没有目录名、阶段文字、任何先封件的摘要，也没有带 seal 的键 | r07 | (a) 往打开集合里加一件 SEAL.json；(b) 把一件已读文件的内容换成 SEAL.json 的（换名的逐字节拷贝）；(c) 把 SEAL.json 嵌进输出；(d) 把一件先封件的摘要写进输出的 binding。任一被放过，本行即 FAIL |
| E5 | 总峰值不超过 22,372,084 KiB | 32 GiB 的上限还成立 | exit.json 的 rc 为 0，maxrss_kib ≤ 22372084（与 DenseTNT T1 a01 外层的 maxrss 同一种量）；另列 result.json 的 peak_bytes | r07 | 22372085 必须不过 |

未列出但要防的（我的工具，不阻断）：
- E6：真号目录不存在；timing 在；按日志算每颗和整链的时长，用来重估正式总时长。
- 守候判读：S5 某一路的最后一行如果是等别的路交结果（wait_peers、verify_peers），它本来就几乎不占 CPU，这一路不算进平均；一路都不算时，判读就结束。这是为了不把 S5 收尾时的等待误判成被我拖慢，不放宽 0.70 倍的规则。
- 若 actions.jsonl 与 r03 不同：先查清来源再报，比对办法不改（补充三原话）。

本机不能检的部分：E4 的导出程序只在 241 上能过主机检查；本机冒烟里 E4 按预期是 FAIL（HOLD schema），其余五行 PASS，各行的必须不通过的情形都被拦下。
