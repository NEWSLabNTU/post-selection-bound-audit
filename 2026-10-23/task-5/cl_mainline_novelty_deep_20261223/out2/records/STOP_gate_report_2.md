# 停止记录：补充报告过门时出现 NO MATCH

记录时间（时钟读出）：2026-12-24 00:13:45

- 第一次过门：绑定的 run_checks.py 旁有新版，被拒。输出 records/gate_report_1.txt。改动一处：加 SUPERSEDED-OK 行。
- 第二次过门：被拒。输出 records/gate_report_2.txt，回执副本 records/refused_CLAIMS_report_2.txt。
  - 五条按行号绑定的 claim（C26、C27、C31、C34、C38）NO MATCH。
  - N11 至 N33 共 23 条 N 标记的种类写成 nonvalue，门不认识。
  - 第 507 行被当成代码断言，要求另加标记。
- 诊断（只读）：tools/diag_lines.py，输出 records/diag_lines.txt。五个数值都在各自原文里；差的是行号，3 到 8 行。生成脚本按文本模式打开原文，单独的回车符也被算作换行，门只按换行符计行。
- 补充件第 43 行：出现 MISMATCH 仍然停下；第 44 行：拿不准就停下来问。没有再改报告，没有再过门。
