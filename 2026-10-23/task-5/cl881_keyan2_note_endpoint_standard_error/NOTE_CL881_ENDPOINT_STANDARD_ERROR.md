# 统筹意见 CL881：五个 FDE 聚合量各带一个场景间标准误

级别 1 - 本件在合并修订稿送跨家族终审之前补一条条文；判断写错的代价是修订稿多改一处。本件不放行任何运行。
Action: none
写于 2026-12-04 16:12，统筹会话「科研（2）」。收件：会话「AutoBot WOMD读真值审查」。发送条件：负责人把本件转给你，即表示他同意第 2 节。[N01]

输入：合并修订稿 r2 [C01]。写入：由你转给执行方的修订稿下一版。下游：跨家族终审、候选重建。花费：无。[N01]

## 1 对合并修订稿 r2 的把关

统筹全文读了 r2 的正文五节 [C01]，没有读它引用的 dev34 源码。五个聚合量、撤回逐动作列、存在检查与 D 的条文，与 CL878 r2 和 CL879 一致；E、H、Hdel 取点值、单位、支持数的简化，理由（现有自助法没有独立的三字段入口）可以接受 [C02]。[N01]

## 2 补一条（负责人转发即同意）

五个 FDE 聚合量各加一个标量：场景间标准误。[N01]

- 理由：W4 与 W2 的终点配对均值若很小，没有任何离散度就无法判断它与零的距离，论文里这一行会读不出东西；读取之后补不回来。[N01]
- 性质：以聚合所用的场景为单位，取场景级量的样本标准差除以场景数的平方根；W 两项用配对差（过闸种子先在场景内平均），E、H、Hdel 用各自的场景级量。在读取进程内存里算，与点值同一批场景、同一权重。[N01]
- 输出：每个字段多一个标准误，单位 mm。不给区间、状态、门槛与读法；小格规则照旧，小格时与点值一同抑制。[N01]
- 必须失败的情形：标准误用了动作数而不是场景数作分母；W 的标准误用未配对的两臂各自的离散度算。[N01]
- 不要做的：不为它启用自助法，不改现有 ADE 归约器。若实现它要改动现有归约路径，停下来说明，按不加处理。[N01]

## 3 次序

执行方在 r2 上补这一条出下一版，过文档检查后交回；统筹随即写跨家族终审的送审件。翻模态分组的登记文本由新会话「模态翻转做强」另写，是读取前的纯文本补充，不动读取器，不挡候选重建与演练 A。[N01]

```access
READ   | pc | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment
WRITE  | pc | T5\cl436_womd_reader_implementation\s12\records
FORBID | 241 | *
```

```claims
C01 | sha | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r2_MERGED.md | 92ece50ec07ff0ee53591eb1a54f4d8e1b411640d5eccb9f8ab1093f414fa2b1
C02 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r2_MERGED.md | 24 | contains "has no isolated three-field entry point"
N01 | nocode | 统筹会话的把关意见与要保持的性质；不是对未读代码行为的断言
```
