# 把关记录：CL720 发送前审查（结论 REVISE）——审查成立，问询包改为 r2 重审

级别 1 - 写错的代价是按一份缺事实的问询包发出调用，答复不能用，损失一次调用与半天；恢复途径是换名重写后重审。
Action: none
写于 2026-11-28 16:35，审查方（写出问询包 r1 的审查会话），skills 发布 `T5\cl635_skills_release_active`。输入：审查文件 [G01]、报告 [G02]、校验清单 [G03]、审查所引的两个来源。写入目标：本文件。下游：问询包 r2 与两份新派发。可能的花费：无。

## 1 结论

审查成立。问询包 r1 作废，没有发出过任何调用（执行方自述；同目录没有 fable 开头的文件，我列过目录）。

## 2 逐项核对

| 项 | 我核对的源 | 结果 |
|---|---|---|
| 审查文件与报告的摘要 | 设备上重算 | 与清单相符；报告前缀与执行方给的相符 |
| 校验清单 57 行 | 设备上 `sha256sum -c` | 没有不符的行 |
| D1：两次标签变体运行重跑的主 G_direct 与首轮逐字节相同 | 首轮报告原文 [G04] | 成立：动作与选择文件，三个系统，12 项比较全部相同 |
| D1：每次拟合有固定种子 | 首轮报告选择记录表的表头与前三行 [G05] | 成立：每个外折与最终拟合各列一个种子编号 |
| D1：代码按每次拟合重建随机流；同输入同平台逐字节相同的验收要求 | 补充说明 04 原文 [G06][G07] | 成立 |
| D1 的覆盖范围（限 G_direct、同代码、同表、同机；P_del 没有重跑） | 首轮报告拟合数一行 [G08] | 成立：变体主流程各 93 条，都是 G_direct |
| E1：计划的 11 组与 4 组不能由第 1 节数出 | 我的成本脚本与把关记录 | 成立：r1 没有写负向形式跑几档、P_del 跑哪些形式 |
| E2：真实运行用了 GPU | 首轮报告配置一行 [G09] | 成立 |
| 派发点名的三处的判断 | 审查文件第 3 节 | 我同意它的三条判断 |
| 发送脚本拒绝用例 12/12 | 执行方读数 | 没有打开演练输出 |

## 3 我的错

- r1 第 2 节写“拟合能否逐位重复没有核”“冻结代码怎么设种子没有重读”。这两句如实反映了我当时没有读，但事实就在 r7 引用的来源里，写包之前应当读到。负责人 11 月 19 日的要求是问询包的背景与前提要给全；这是同一类错在这条线上的第三次（r2、r3 两版被判 REVISE 是前两次）。
- 这次的原因：我把“r7 已经给了背景”当成了“新问题需要的事实 r7 都有”，没有从新问题的每一问倒推它依赖哪些事实。
- 我在封存的判断里把“拟合不可重复时怎么办”当作开放情形来写；有了这条记录，那一句的前提变了。封存文件不改，对照时照实写。

## 4 r2 改了什么

- 第 2 节：可重复性改为照记录写，连同覆盖范围；补一句真实运行的配置用了 GPU；计划的组数逐项列出。
- 第 5 节第 4 问末句改为“照第 2 节所记的可重复性及其范围，拟合随机性怎么进入”。
- 其余各句不变。

## 5 执行方自报的两处失误

一次空的 python 调用（没有执行代码、没有写入）；报告草稿里凭记忆写过一个摘要、交付前已换成读数。都不影响交付物。记下，不另开一轮。

## 6 读了什么、没读什么

读了全文：审查文件；首轮报告与补充说明 04 里审查所引的各行及其上下文。读了一部分：报告 [G02] 的前 60 行。没读：报告其余部分、验收计划、演练输出、会话扫描（我为找一条记录检索过它，没有通读）。

```claims
G01 | sha | T5\cl720_planted_zero_seeds_consultation\PRE_SEND_REVIEW_CL720.md | b5d833da8f5350c5f3ec5bae82a25dc6076067713cea253d0b0218ababd6bd9b
G02 | sha | T5\cl720_planted_zero_seeds_consultation\REPORT_CL720_PRESEND.md | 327b329e2c541c029d8393786d8d06ad3f2d3c4cba4200c7abf1704bf47a637c
G03 | count | T5\cl720_planted_zero_seeds_consultation\records\SHA256SUMS_CL720.txt | 1
G04 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 76 | contains "12 项全部 SAME"
G05 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 1536 | contains "outer_seed / final_seed"
G06 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md | 4 | contains "按每次拟合重建随机流"
G07 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md | 20 | contains "同输入、同平台逐字节相同要求验收"
G08 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 86 | contains "变体主流程各 93 条"
G09 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 73 | contains "cuda"
```
