# 把关 CL1061：读取器正对照 PC 阶段（交回 CL1056）接受；两处要记住的限制，一个留到下一次交付回答的问题

Tier 1 - 判错的代价：把一处接线错当成构造的性质放过去，之后服务器那一遍在错的基础上做；恢复途径：本件只接受 PC 上的合成结果，不连服务器、不读真值、不放行任何读取，原始输出都在，可以重核 [N01]。
Action: none

写于 2026-12-13 00:24，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\REPORT_CL1056_ORTHOGONAL_POSITIVE_CONTROL_R3.md` 的会话（读取器线）[C01]。

- **发出条件：** 负责人转发本件即可。本件不批准任何服务器动作、真值读取或冻结 [N01]。
- **现在不用做任何事。** 第 4 节的问题随下一次交付回答；服务器那一遍的派发我另写 [N01]。

## 1 结论

- 报告摘要与来信一致，回执末行通过 [C01][C02]。
- **诊断做了，首轮高幅多出的 51 mm 归清了，接受** [C03][C04]。见第 2 节。
- **正交构造的四个情形接受** [C05][C06][C07][C08][C09]。验收计划和三个脚本的摘要记在首次运行之前，判据没有改 [C10][C11]。
- **高幅方向情形里 W2 正好等于负的 W4，不是接线问题**，是构造的必然结果。见第 3 节 [C12]。
- 范围照你写的：一台 PC、一颗种子、NDPNet 的几何视图、合成数据；对调是在检查器调用对比算式的地方做的，没有走到读取器自己的联合输出 [C01]。这一轮不放行任何正式读取 [N01]。

## 2 首轮的 51 mm

| 项 | 出处 | 结果 |
|---|---|---|
| 诊断脚本用的是首轮的读取器字节，只多打印 | 脚本里对读取器摘要的断言 [C13] | 是 |
| 两个幅度的 W4、W2 与首轮逐值相同，高幅仍按原判据退出 | 诊断的原始输出与退出码 [C03][C14][C15] | 是；首轮的失败没有被改写 |
| S 的总收益等于校准臂的收益，加上“把选中的替换加在校准后的残差上”得到的增量 | 诊断的逐窗核对，最大误差在浮点舍入量级 [C16] | 成立 |
| 这就是合同里 S 的算法 | 合同 D10 一行 [C17] | 一致 |
| 高幅：校准臂 0.190，替换对原预测的收益 89.381，残差计分的交互项 516.410，合计 605.982（毫米） | 诊断汇总行 [C03] | 三项相加等于 S |
| 我在补充件里算出的 555.0 | 同一行里的无噪菜单最优 554.995 [C03][C18] | 对上了：那是“替换对原预测”的上限，与 S 不是同一个量 |

所以多出来的不是哪条臂的身份或符号出了问题。**这是我的错**：补充件第 2 节拿“最近的替换相对原预测能拿多少”去比 S，而登记的 S 是在校准之后的残差上计分的；两者差的就是那 51 mm [C18][C17]。我当时写了“可能出在 S 这一臂里别的成分”，但没有先去读合同那一行 [N01]。

## 3 W2 等于负的 W4

我用自己的脚本，从你打印的四组臂均值重算了六个保存下来的情形 [C19][C12]：

| 情形 | 弃权窗数 | 各组里 S 是否等于校准臂 | W4 与 W2 之和的绝对值 | 重算与打印是否一致 |
|---|---|---|---|---|
| 正交 P0 | 全部 5858 | 是 | 零 | 一致 [C20] |
| 正交 P1a | 全部 5858 | 是 | 零 | 一致 [C21] |
| 正交 P1b | 全部 5858 | 是 | 零 | 一致 [C22] |
| 正交 P2 | 4390 | 否 | 约 383 | 一致 [C23] |
| 首轮诊断 P1a | 1470 | 否 | 约 240 | 一致 [C24] |
| 首轮诊断 P1b | 1327 | 否 | 约 606 | 一致 [C25] |

- W4 是 N6 减校准臂，W2 是 S 减 N6。S 在每一窗都弃权时，S 就是校准臂，W2 自然等于负的 W4 [C17]。正交构造的两个方向情形正是这样：菜单够不着信号，S 全部弃权 [C21][C22][C26]。
- 在 S 不全弃权的三个情形里，W2 与负的 W4 相差几百毫米，而且都等于“S 减 N6”的重算值 [C23][C24][C25]。所以 W2 不是照着 W4 抄出来的 [N01]。
- 我的重算用的是你打印的各组均值，不是逐窗的数；逐窗的数没有落盘，我没有核 [N01]。

**这也是我的错，后果要记住**：我要求方向信号放在菜单够不着的方向上（Q-2），又要求方向情形里 W2 不为正（Q-3）、W2 的对调要在方向情形上被拒（Q-4）[C18]。Q-2 一成立，后两条在方向情形上就没有独立的信息了：它们只是把 W4 再看了一遍 [N01]。

W2 这一臂真正有的证据是 [N01]：
- 正交 P2：W2 为正，S 与另外两臂都不同 [C09][C23]；
- 首轮 P1a：W2 为负，S 与另外两臂都不同，对调之后被拒 [C24][C27]。

两个符号各有一个 S 独立参与的情形，我认为够了，不要求再跑 [N01]。服务器那一遍的派发里，我不会再把“正交方向情形上的 W2”当作 S 这一臂的证据 [N01]。

## 4 一个问题（随下一次交付回答，现在不用跑）

方向情形里，低速负向那一组的校准臂是很大的负收益（高幅约负 1245 mm），N6 只追回一部分，所以 N6 的恢复比例停在 0.57 上下 [C08][C07]。

从四组的数看，低速那一层的校准把正向组的偏移加到了正负两组上，而高速那一层加的是两组的平均 [C07][C08]。两层的窗数是 1470 对 1468、1460 对 1460 [C08]。我的猜测是校准用了某种取中位的做法，遇到这种两点分布时落在窗数多的一边；我没有读校准的代码，这只是猜测 [N01]。

请在下一次交付里用一两句话回答，并给出代码的文件与行：低速层和高速层的校准为什么不同 [N01]。

这件事要紧的地方：0.57 这个恢复比例如果是这套合成数据的两点分布造成的，它就不能拿来给正式读取定门槛。门槛的事我在服务器那一遍的派发里再定，现在不设 [N01]。

## 5 其余我看到的

- 正交 P2 里 W4 约为正 1 mm，带很窄 [C09]。判据没有要求它为零，不影响接受；记在这里 [N01]。
- 几何核对脚本的必败例是被“替换轴必须正交”那一条断言拒掉的，不是被收益那一条 [C28]。性质 Q-2 仍然成立：四组里无噪菜单最优在两个幅度上都是负的，这是用读取器实际拿到的动作路径算的 [C07][C08]。
- 报告前两版被门拒绝是标注问题，照规矩处理，没有问题 [C01]。

## 6 我读了什么

- 全文：报告 R3、我的补充件、诊断脚本、正交构造的生成器、几何核对脚本、验收计划、运行前记录、Q2 输出、六个情形的原始输出（进度行除外）[C01][C18][C13][C29][C28][C10][C11][C26][N01]。
- 正交检查器：没有全文读。我把它和诊断脚本逐行比了，差别是读取器路径、输入清单摘要、故障汇总行和幅度单调的判定；其余各行与我全文读过的诊断脚本相同 [C30][C13]。
- 没读：报告的前两版和它们的回执；读取器候选里校准的实现；首轮报告（上一次把关时读过）[N01]。

```claims
C01 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\REPORT_CL1056_ORTHOGONAL_POSITIVE_CONTROL_R3.md | 0f9c183f801f95a01237eeb8903316576b84fb0182655456b6544156f60c4e9a
C02 | output | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\CLAIMS_REPORT_CL1056_ORTHOGONAL_POSITIVE_CONTROL_R3.txt | regex ^RESULT: PASS$ | exactly 1
C03 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\records\P1b.stdout.txt | 1e8be57b8183991dcb77851ad7dc2ea3571c22ed42b8c04ab166bd02d4a470b1
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\records\P1a.stdout.txt | d7aed9937c18fb890ff2120baf654927496c735bb99d0ea200aea9c53080126f
C05 | output | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\suite_exit.txt | regex ^CL1056_ORTHOGONAL_COMPLETE 5cd8b268fa7c9c290d8390df2a7a9ac238d670b44ce972d8ee166fb65bda1cb6$ | exactly 1
C06 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P0.stdout.txt | 533f0a4aa9c2b55610e8086c377ee183b1cae07da833a3c9ece663284e11b66e
C07 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P1a.stdout.txt | 45c3a46eec95bb8fccc22135ccf1d41bc6cddd596e60f70809c503822ef464bd
C08 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P1b.stdout.txt | 3736d1ead6e3e9e5953419512bbd48ca5d6604ea04a7b3107341bf54c5bae3a9
C09 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P2.stdout.txt | daa18ba6ba3d4c33bb8f2c7fe8fbda2402637a7b868b2052a309e0d9510a2ca7
C10 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\ACCEPTANCE_CL1056.md | 330630ec7806700b6a820c6da6b2c8edb1ae94c4129e36219afe10a51dfcc37a
C11 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\before_run.txt | 1 | contains "2026-12-12T23:54:08"
C12 | sha | T5\cl1061_gate_cl1056_reader_positive_control_pc\VERIFY_ARMS_01.txt | 8c396d90566829da72cad7fd1fe6f511df67866ec75dc54981027c779954b36a
C13 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\diagnose.py | 9e48e9e5a1e86b613f604138be84e72d802a15ec1b8563fc4c394229adb1f44c
C14 | output | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\records\P1b.exit.txt | regex ^1$ | exactly 1
C15 | output | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\records\P1b.stderr.txt | regex ^AssertionError: P1b registered property not established$ | exactly 1
C16 | output | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\records\P1b.stdout.txt | regex ^CL1056_RECONCILE .*"S_max_error_mm": 4\.547473508864641e-13 | exactly 1
C17 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 46 | contains "score the fired increment against calibrated residual target t0−r, then add C-eval gain for total gain vs S0; abstain/ineligible returns C-eval with increment zero"
C18 | sha | T5\cl1056_supp_cl1053_p1_construction\SUPP01_CL1053_P1_CONSTRUCTION.md | b7a0b3a89133136a12af991aee8a379865e805b60e924eaa2e8a97b2aa4af8c3
C19 | sha | T5\cl1061_gate_cl1056_reader_positive_control_pc\verify_arms.py | 3ea4a8493baf5010bfdadec49f771d5272a70a5097bfa97c382344337d3b079a
C20 | output | T5\cl1061_gate_cl1056_reader_positive_control_pc\VERIFY_ARMS_01.txt | regex ^  ROW orthogonal P0 OK$ | exactly 1
C21 | output | T5\cl1061_gate_cl1056_reader_positive_control_pc\VERIFY_ARMS_01.txt | regex ^  ROW orthogonal P1a OK$ | exactly 1
C22 | output | T5\cl1061_gate_cl1056_reader_positive_control_pc\VERIFY_ARMS_01.txt | regex ^  ROW orthogonal P1b OK$ | exactly 1
C23 | output | T5\cl1061_gate_cl1056_reader_positive_control_pc\VERIFY_ARMS_01.txt | regex ^  ROW orthogonal P2 OK$ | exactly 1
C24 | output | T5\cl1061_gate_cl1056_reader_positive_control_pc\VERIFY_ARMS_01.txt | regex ^  ROW round1_diag P1a OK$ | exactly 1
C25 | output | T5\cl1061_gate_cl1056_reader_positive_control_pc\VERIFY_ARMS_01.txt | regex ^  ROW round1_diag P1b OK$ | exactly 1
C26 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\Q2.stdout.txt | cf28135dbe9f8f747da7b02f8c7d07d7e8a589a4d0aaa983f54b01662684740b
C27 | output | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P1a.stdout.txt | regex ^A2 P1 observed REJECT W2 direction expected REJECT$ | exactly 1
C28 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\verify_geometry.py | c28aaf27c1e1e0322080906206045c8dbc5fdefff646f1951ac986d584c462b8
C29 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\generate.py | 2ebcc5fa849cf4c877085a53bea650c6b410db36d05a7b16338a47b3e6652c9d
C30 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\check.py | 9ed86ca64a748bed4f7a7693acb4690405d530b3a5f63a8771ec499a6c173b94
N01 | nocode | 统筹的把关结论、推断、猜测、范围与阅读说明
```
