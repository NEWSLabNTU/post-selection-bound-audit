# CL665 发送前审查：我自己的逐条清单（在打开 CL660 那一稿的审查文件之前写定）

写于读钟 2026-11-27 21:36 之后；本文件写完并记下摘要后，才打开 `T5\cl660_mtr_determinism_consultation\PRE_SEND_REVIEW_CL660.md`。本文件是快照，正式审查文件是任务目录下的 `PRE_SEND_REVIEW_CL665.md`。

审读对象：`PACKET_CL665_MTR_REPRODUCIBILITY_r4.md`，摘要 a4ca64b8…6cdf，全文 1,980 行读完（正文第 0 至 7 节逐句，对着摘录行与源文件所在段落读）。

暂定判断：没有发现很可能改变回答的倾向，也没有哪个问题照包答不了。下列各条都不足以改变回答。

## A 倾向（引原句，说明推向哪边）

A1 第 2 节：“It differs from F01 in three respects.” 以及随后的 “Of the two, F01 is the owner's text.”
- 推向：把问题 1、2 里的“检查点逐位相同”读成审查方自己加严的说法，分量低于负责人的裁定。
- 对着源读：F04 L19 确是审查方写给摸底执行方的背景句；F01 L8、L10–L14、L16 确有包里列的三点。三点都能在摘录里逐字核对。措辞上“differs”略重：三点里第一点是 F04 L19 没有说（它没有说要两次完整训练），不是两者相反；F01 L12–L14 的“一致”包里译为 “the same”，没有被说成允许容差。
- 是否足以改变回答：否。同一段上方已逐行给出 F01 的译文与原文，回答者能自己判断两句话的关系。

A2 第 2 节：“The record does not name a model.” 与 “No ruling specific to MTR is in the files the writer read.”
- 推向：10-30 的裁定未必管到 MTR。
- 对着源读：F01 全文 41 行确实没有出现任何模型名；它的标题与 L3、L7 说的是“训练入口实现”。两句都是事实陈述。
- 是否足以改变回答：否。

A3 第 3 节：“The comparison is therefore a field-by-field comparison of checkpoint content with exempt paths, and not a comparison of file bytes. The writer has not read the comparison tool.”
- 推向：把 CL417 的“逐位比较”读得比字面宽。
- 对着源读：F07 L22、L24 支持“按路径比较、有豁免路径”；“therefore”之后的半句是推断，包自己在下一句写明没有读比较工具。比较工具对张量是否按位精确比较，包里没有说，源文件（F07、F09）被摘的行与其所在段落也没有说。
- 是否足以改变回答：否。推断与未读两件事都摆在同一处。

A4 第 4 节把 Wayformer 评估前向的数值门（容差写法）放在 CL417 的逐位比对之后、MTR 代码事实之前。
- 推向：容差式的门是现成的替代写法。
- 对着源读：F06 L318 的两格都照译了，包括右格“规则固定；本模型重新验收，不以另一模型通过替代”；标题写明是另一个模型的评估前向。交接 F10 L25 要求包里含这一项。
- 是否足以改变回答：否。逐位比对的先例（第 3 节）与容差门的先例（第 4 节）都在，出处齐全。

A5 第 2 节 “How our entry code line switches strict mode on (F03 L48-62). It calls torch.use_deterministic_algorithms(True, warn_only=False) …”
- 说过头的地方：F03 L48–62 是函数定义；调用它的入口文件不在包里。“It calls” 说的是函数体里的调用，读者可能读成“入口在运行时确已调用”。
- 推向：不明显。
- 是否足以改变回答：否。

A6 标题与第 5.4、6 节对 atomicAdd 的写法：没有把“不确定”写成事实（第 6 节写的是 not measured）。无倾向，记录在此是因为我专门查过。

## B 五个问题的译法与原题的预设（照实记录；不单独构成结论的理由）

译法：对照 F10 L27–L31 逐条读，五条都照原题译，没有增减小问。

原题带的预设：
- 第 2 问“用哪些可检查的条件替代……才算充分”预设可以替代。
- 第 3 问“让反向确定”预设反向现在不确定；第 6 节写明这一点没有实测。
- 第 4 问“还有哪些算子”预设前面两个算子已属此类。
- 第 5 问预设这件事能在读评估标签之前定下来。

## C 缺的事实（说明哪个问题需要它；都能从包里列出的文件读到，除非另注）

C1 问题 4。`MTR.py` L17、L26：`MotionTransformer` 继承 `unitraj.models.base_model.base_model.BaseModel`。训练步、日志与指标代码、数据集与 collate 在 `unitraj\models\mtr\` 之外，M1 至 M3 没有扫到。第 5.8 节写了扫描范围是该目录的 30 个文件，没有写 MTR 的训练路径有一段在该目录之外。
- 是否足以改变回答：否，但第 4 问的清单会停在该目录内，除非回答者自己注意到。

C2 问题 1。第 1、6 节两次说“MTR 是否有自己的暴露重训臂未定”，第 3 节讲 CL417 的两臂 M_X、M_Y，但没有说 CL417 就是 AutoBot 的暴露重训、两臂差在哪里。F06 L227–L234（包里列出的文件）写明 M_X、M_Y 是 AutoBot 暴露重训的两臂。
- 是否足以改变回答：否。回答者能从 F07 的中文摘录（S4、S5 的“两臂起点相同”“曝光记录”）接上一部分；接不上时第 1 问会少谈一类检查，方向不变。

C3 问题 1、2。F01 与 F03 是为哪个模型的训练入口写的、AutoBot 与 Wayformer 的训练是否已按 F01 第 1 条验收，包里没有。F06 L3 写了 AutoBot 承担主确认研究；其余在包列出的文件里读不到。
- 是否足以改变回答：否。

C4 问题 4、5。F36 只摘了 torch 一项。同一文件 L488–L494 有 pytorch_lightning 2.6.6，L526 的 unitraj 搜索路径名里带提交前缀 dea7c744 与 worker_patch 字样，与 M4 的克隆 HEAD 前缀相同。第 5.1 节写“服务器上的 MTR 文件与克隆是否相同没有比较”，这句本身不错。
- 是否足以改变回答：否。

C5 问题 2。F01 第 3 条（样本身份清单的机械判据）没有摘，包里写明了没摘及其主题。第 1 条验收里的“实际样本身份与顺序一致”怎样核，要看第 3 条。
- 是否足以改变回答：否。

## D 逐句对照里没有发现问题的部分（范围）

第 1 节八条、第 2 节 F01 第 1、2 条的逐行译文、F02、F05、第 3 节 S1/S2/S5 与结果、第 4 节三行、第 5.1 至 5.9 节的代码事实、第 6 节。代码事实我对着 `MTR.py` 全文（L1–L290、L356–L527、L693–L845 另读，其余见摘录）、`multi_head_attention_local.py` L1–L152、`transformer_encoder_layer.py` 全文、`transformer_decoder_layer.py` L1–L102、`MTR_utils.py` L1–L24 读过；摘录行与源文件逐行相同由 `compare_excerpts_cl665.py` 核对（1,572 行，差异 0）。

M4（两个克隆的 git 状态）我没有核。
