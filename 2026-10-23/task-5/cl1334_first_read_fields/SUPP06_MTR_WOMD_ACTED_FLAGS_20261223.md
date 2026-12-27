# 补充件六：MTR WOMD 首读，补逐窗出手标志；窗口清单不同时合并点值也不出

Tier 1 - 若有错，共同出手一表读后补不准，或合并点值跨了不同的窗；首读之前都能改正 [N01]。
Action: run
Kind: supplement

写于 2026-12-23 01:48，统筹（Claude 会话）。收件：MTR WOMD（241）。并进同一件合并交付。只在本机用自造数据做，不连服务器，不接标签，不批首读。

## 统筹的错

- 主线总表 12 月 22 日 22:19 的答复写明，出手标志这一要求也适用于 MTR，由我转给你 [C01]。我漏转了，今天才补。
- 补充件五第二节只写了“合并带必须没有”。修订 02 说的是清单不同就不出合并值 [C02]，点值也在内。我写窄了。

## 一　逐窗出手标志

现在每颗的统计记录存了各臂的逐窗收益和 S 选的输入，没有存出手标志 [C03]。只看收益，分不出“弃权”和“出手但误差没有变”。

请把评分时已有的出手标志，逐臂逐窗写进每颗的私有记录；另存一列“这个窗有没有可换的动作”。要求照主线总表答复第一节 [C04]，要点如下。

|要成立的|护住什么|该拒的例子|
|---|---|---|
|标志取自评分时的决策记录，不由收益反推|记的是真实决策|自造一个出手但误差没有变的窗，若记成弃权，验收必须不过|
|不可换、可换但弃权，两类分得开|S 不出手的解释|两类窗数合成一个数，验收必须不过|
|S 的标志与已存的 S 选择一致：出手有编号，弃权为 −1|同一批决策|改一个窗的标志，验收必须不过|
|标志只在私有记录，合并文件里没有|保护级别|合并文件里出现逐窗标志，验收必须不过|
|写标志出错，主表照常收下，不要求再读一次|真值只读一次|写标志时人为报错，主表字节不变|

自造数据上再核一次加和：W2 等于 B_S、D_I、O 三项之和，四类窗数之和等于合格窗数，定义见答复 [C05]。这张表以后在受限端算，这次不写算表的程序。

`N6-1se` 的标志也要存。它和 N6 用同一个修正量，只是阈值不同 [C06]，所以有了标志，C 侧的数读后就能算：两臂都出手的窗取 N6 的 C 侧损失，`N6-1se` 弃权的窗取 C-eval 的 C 侧损失。请用自造数据试一次，并报有没有“`N6-1se` 出手而 N6 弃权”的窗；有的话，那些窗算不出。

## 二　窗口清单不同时

`endpoint39.py` 现在写的是“只出点值，不出带” [C07]。请改成点值和带都不出，状态仍写失败和原因。该拒的例子：两个窗对调，合并点值和合并带都必须没有。

`endpoint39.py` 还没有交付 [C07]，原地改或另出新名都可以；交付里给最终的路径和摘要。

## 三　交付

仍是那一件，目标仍是 12 月 23 日 12:00。只重跑受影响的项和一次三颗完整路径。来不及就先报新的时间，不拆成两件。

```access
READ | pc | T5\cl1336_answer_keyan11_acted_flags
READ | pc | T5\cl1334_first_read_fields
READ | pc | T5\cl436_womd_reader_implementation
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields
```

```claims
C01 | line | T5\cl1336_answer_keyan11_acted_flags\ANSWER_KEYAN11_ACTED_FLAGS_20261222.md | 37 | contains "MTR 的 WOMD 首读是同一个要求，由统筹转给那一线"
C02 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 35 | contains "A mismatch blocks the aggregate"
C03 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\staged_r9.py | 176 | contains "S_choice=z.fit.s_choice"
C04 | sha | T5\cl1336_answer_keyan11_acted_flags\ANSWER_KEYAN11_ACTED_FLAGS_20261222.md | c2d3279ffddaa78a23b1c0f1ed9c1651bdbb7e86cdd980dd330fb058f4a25b4e
C05 | line | T5\cl1336_answer_keyan11_acted_flags\ANSWER_KEYAN11_ACTED_FLAGS_20261222.md | 33 | contains "W2 等于 B_S、D_I、O 三项之和"
C06 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 399 | contains "x['c']), x['sc'], ch1['tau']"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\endpoint39.py | 134 | contains "points only, no pooled band"
C08 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\staged_r9.py | 1ed9311e623f2e875a82baab75db29cf82ecd9adf63a02a0c9cd750ba8b58493
N01 | nocode | 分级说明
```
