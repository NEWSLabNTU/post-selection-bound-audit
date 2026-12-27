# CL1079｜Wayformer nuPlan D2-B 正式读取前独立复审
Tier 1 - 误判可能浪费一次开发读取。当前可在签发前修订准备条件。
Action: none

本会话直接复审，未调用外部 API。证据限于指定包内 25 份材料的收录行，文中行号均为原文件行号。未连服务器，未打开标签或访问记录。本意见不授权读取。[C01][C02]

## 1　走查遗漏

**SHOULD｜读前。** 正式入口走 shell 第 14 行。换目录、解释器检查和启动本身可失败。P1 在 P2 校验特征前已读 CSV，拆车日也可能抛错。P2 的 setup、建目录、导入和特征校验均可直接异常退出。动作重建只捕获 ActionsMismatch，统计模块摘要错抛 RuntimeError，均不能笼统归为 rc 4 或 2。（WALK:14–20，run_d2_b_cl1044_r2.sh:2–14，run_d2_b_chain_cl1044.py:15–24，d2_f1.py:52–79，d2_dayseries_b.py:64–118，report_r4.py:45–55）[C01]

**SHOULD｜读后。** 打开失败通常仍有边界、动作表、更新的记录与 STOP。验证成功后的报告器异常可绕过 stop。内部检查按特征日数判断，40 来自本次特征。各输出分步写入，失败时可能已有完整日表，甚至已有 rc 0 记录而缺 DONE。（WALK:21–26,36，d2_dayseries_b.py:68–74,109–143,155–201，stderr.txt:1）[C01]

## 2　读后的风险与数值

**NOTE｜真实分支。** 拟合成功和相同清单是强先例。授权列三笔预留，退出记录不能独证三次实开。路径相同也不能证明环境未变。一次逻辑开表中，每个数组先读字节验摘要，再按路径用 np.load 重开。文件变化、形状或类型不符、前三数组非有限、三系统维度、来源字段或切片重序列化不符仍可中止。F-3 有助于排除版本差异。（AUTHORITY_CL1019_WF31_FIT.json:1，wrap_fit_241_r2.sh:6，stdout.txt:10,64–67，labels_r4.py:89–109,131–155，GATE:57）[C01][C03]

**MUST 1｜锁定拟合来源。** 同一动作、标签、映射、实现及浮点环境下，若 P7 无损往返，16 点应可逐位复现。比较器实际接受有限且绝对差 ≤1e-9。报告器从 policy31.core 导入聚合与组件，三模块回执列的是 variants_v12.core，包中缺转接代码及 jdump 定义。重抽仍会执行，统计模块内部异常不能排除。（report_r4.py:13,73–93,116–122,235–252,368–372，d2_lib.py:39–54，run_pipeline_r4.py:186–214,235–257，d2_compare.py:18–43）[C01][C04]

F-1 现算摘要与 F-2 解析能接纳一份过期但自洽的 P7，直到读后才发现差异。签发前把 P7、六份动作及六份选择逐项对已验收的 own_base 清单，运行代码对拟合锁定清单，并核实报告器实际绑定的聚合与组件。已有同摘要凭据可复用。反例是保留均值块、只改一个系统的有限点值并重算配置。（GATE:55–57，d2_b_entry.py:83–103，run_pipeline_r4.py:160–168,275–283，d2_dayseries_b.py:112–125,181–185）[C01][C05]

**NOTE｜容差。** 普通累加的绝对误差取决于分量绝对量级及分组，抵消后的小点值不能单独保证余量。若采用所示三级 fsum，按双精度正常舍入、无溢出且每次 fsum 的相对误差至多两个单位舍入误差估算，单日 n 窗 r 录制的前两层平均累加步数为 n/r−1+r−1 ≤ n−1。2915 窗、40 日再计末层 39 步、三次除法及 fsum 路径的 9 个舍入单位，差值约受 123×2⁻⁵³×最大绝对分量约束。故若分量绝对值均不超 70000 mm，估界低于 1e-9 mm。包无实值上界，F-4/5 给经验余量，不能保证真表，也无据放宽容差。（d2_lib.py:104–120，variants_v12/core.py:59–61,183–207,278–300，d2_dayseries_b.py:145–179，stderr.txt:1）[C01][C06]

## 3　八项预演

**SHOULD。** F-1 共 17 键，含表头，现算 16 项。F-4 直起链不证明 shell 第 14 行。F-6 需在新起的 P2 中落实替身根，单换参数会被硬编码路径拒绝，父进程改变量不随新解释器继承。替身表和参照均须隔离，使用假快照，禁止回落真实路径。替身的实表标记和日志应与正式证据分开。入口只读快照，不追加日志。无法隔离就按第 66 行列未覆盖项。负例应重绑外层摘要，仅错置解锁中的切片顺序，使第 148–149 行拒绝。F-7 也应确认非零退出码落盘。（GATE:55–70，d2_b_entry.py:10–22,68–96,106–133,143–149，run_d2_b_chain_cl1044.py:23，run_d2_b_cl1044_r2.sh:11–14）[C01][C07]

## 4　尝试规则

**MUST 2｜明确一次预留的使用边界。** 首轮到第 129 行及首次取数组规格均未读数组。第 135 行开始按已用处理，后续循环即使停在第 133 行也可能已读。首个打开成功后、首块读取前才打印标记，合成也打印。边界文件只表意图，rc 2 横跨读前读后，标记缺失不能排除中断。（labels_r4.py:115–143，stdout.txt:144–146，d2_b_entry.py:156–159，d2_dayseries_b.py:112–131）[C01][C08]

入口核快照字节，不解析预留用途和目录，也不消费预留。换一对新目录可重复通过，不能推出免签。预留据称含输出目录，放行件须明确可用目录及重试范围，外层按预留串行、排除旧进程仍在运行。仅在可证尚未触及首次数组打开且授权覆盖时重试。已触及或不明均停报。（WALK:35，EVIDENCE:7，d2_b_entry.py:58,106–123，run_d2_b_chain_cl1044.py:15–24，d2_dayseries_b.py:65）[C01][C09]

## 5　证据

**SHOULD。** args 中快照是路径，摘要追溯至授权。解释器记版本，未记可执行文件路径。label_open 是返回时刻，摘要来自表头，异常时可能尚未落盘，stderr 无法补齐。保留外层命令、实际解释器、两路日志和退出码。若写 facts 中断，F-8 续做前须从绑定特征恢复 facts，核日表摘要，另选新 F1 目录。成功时披露所需日值、比值、NA 和留一编号均可保留，无需存逐窗标签。（EVIDENCE:9–12,16–20,29，d2_dayseries_b.py:66–83,119–131,187–200，run_d2_b_chain_cl1044.py:25–29，d2_f1.py:164–168,224–288）[C01][C10]

## 6　对照的盲点

**SHOULD。** Δ、槽数和动作身份靠入口及重建约束。两项数值检查都能放过写表时把不同车辆、不同日期的两个日值对调。独立聚合丢弃逐日返回值，交换保留均值及分层计数，却能改变簇方差。现代码按同一 d 取名取值，未见此错。应限定对照的证明范围。（DESIGN:8–16，d2_b_entry.py:136–139，d2_lib.py:46–47,77–101，d2_dayseries_b.py:149–175,181–194，d2_f1.py:83–103,239–245）[C01][C11]

## 7　缺失事实

**NOTE。** 除上述缺口，包未收录完整拟合入口与实开回执、实际 CONFIG、P7 和清单、统计模块、完整登记及 F1 规格。正式配置生成器、外层脚本、授权、解锁、快照和补演结果也未供核验。未据此推断已满足放行条件。（WALK:6,42–47，GATE:35–47,68–80，Wayformer 计划:74–77）[C01][C02]

**总评 REVISE。** 两项 MUST 为核实拟合输入和实现来源、明确单次预留与不明中断处置。其余建议不构成新增放行条件。

```claims
C01 | sha | T5\cl1079_wf_d2b_formal_read_review_gpt\review_packet\PACKET_WF_D2B_FORMAL_READ_REVIEW.md | 780e9d231844ffc971665abfb54fd8a546165ce62c3c32bffcf5ec3ea7bd664e
C02 | sha | T5\cl1079_wf_d2b_formal_read_review_gpt\review_packet\INSTRUCTIONS_WF_D2B_FORMAL_READ_REVIEW.md | 3b9300ba4f89d77de3647c220cbad38b1c68e3fc3e16e83a361f3ba41ef19eac
C03 | line | T5\cl1079_wf_d2b_formal_read_review_gpt\review_packet\PACKET_WF_D2B_FORMAL_READ_REVIEW.md | 1593 | contains "_check_slice_binding(header, out, unlock)"
C04 | line | T5\cl1079_wf_d2b_formal_read_review_gpt\review_packet\PACKET_WF_D2B_FORMAL_READ_REVIEW.md | 1729 | contains "from ..core import"
C05 | line | T5\cl1079_wf_d2b_formal_read_review_gpt\review_packet\PACKET_WF_D2B_FORMAL_READ_REVIEW.md | 2553 | contains "man[rel] ="
C06 | line | T5\cl1079_wf_d2b_formal_read_review_gpt\review_packet\PACKET_WF_D2B_FORMAL_READ_REVIEW.md | 864 | contains "np.add.at(rec_sum, dev.rec, values)"
C07 | line | T5\cl1079_wf_d2b_formal_read_review_gpt\review_packet\PACKET_WF_D2B_FORMAL_READ_REVIEW.md | 668 | contains "if Path(a.reference).resolve()"
C08 | line | T5\cl1079_wf_d2b_formal_read_review_gpt\review_packet\PACKET_WF_D2B_FORMAL_READ_REVIEW.md | 1576 | contains "WF31_ACTUAL_FIT_TABLE_OPEN"
C09 | line | T5\cl1079_wf_d2b_formal_read_review_gpt\review_packet\PACKET_WF_D2B_FORMAL_READ_REVIEW.md | 714 | contains "len(b)!=n"
C10 | line | T5\cl1079_wf_d2b_formal_read_review_gpt\review_packet\PACKET_WF_D2B_FORMAL_READ_REVIEW.md | 512 | contains "rec['label_open']"
C11 | line | T5\cl1079_wf_d2b_formal_read_review_gpt\review_packet\PACKET_WF_D2B_FORMAL_READ_REVIEW.md | 536 | contains "iv, _ = indep_agg"
```
