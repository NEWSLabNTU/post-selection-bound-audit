import datetime, os
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = """# 停止记录：补充报告过门时出现 NO MATCH

记录时间（时钟读出）：%s

- 第一次过门：绑定的 run_checks.py 旁有新版，被拒。输出 records/gate_report_1.txt。改动一处：加 SUPERSEDED-OK 行。
- 第二次过门：被拒。输出 records/gate_report_2.txt，回执副本 records/refused_CLAIMS_report_2.txt。
  - 五条按行号绑定的 claim（C26、C27、C31、C34、C38）NO MATCH。
  - 27 条 N 标记（N11 至 N33 中的 23 条）的种类写成 nonvalue，门不认识。
  - 第 507 行被当成代码断言，要求另加标记。
- 诊断（只读）：tools/diag_lines.py，输出 records/diag_lines.txt。五个数值都在各自原文里；差的是行号，3 到 8 行。生成脚本按文本模式打开原文，单独的回车符也被算作换行，门只按换行符计行。
- 补充件第 43 行：出现 MISMATCH 仍然停下；第 44 行：拿不准就停下来问。没有再改报告，没有再过门。
""" % datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
T = T.replace("27 条 N 标记（N11 至 N33 中的 23 条）", "N11 至 N33 共 23 条 N 标记")
p = H + "/records/STOP_gate_report_2.md"; assert not os.path.exists(p); open(p, "w", encoding="utf-8", newline="\n").write(T); print(T)
