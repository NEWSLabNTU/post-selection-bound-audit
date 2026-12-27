# 补充件四：MTR WOMD 首读，补五个终点误差（FDE）汇总

Tier 1 - 若有错，终点误差这组描述性读数会丢掉或写错；首读之前都能改正 [N01]。
Action: run
Kind: supplement

写于 2026-12-22 22:23，统筹（Claude 会话）。收件：MTR WOMD（241）。只在本机用自造数据做，不连服务器，不接标签，不批首读。

负责人 22:21 同意补 [C01]，原话“要” [C01]。

## 一　算什么

照 AutoBot 已签的读取修订 02 第 1 节 [C02]，字段名和定义都照搬，只算正式臂 F。FDE 是第 30 帧（3 秒）的 Top-1 位置误差，单位毫米。

|字段|定义|出处|
|---|---|---|
|`E_FDE`|S0 的 FDE，全部最终窗，含 L=0|[C03]|
|`H_FDE`|按 FDE 重新挑最好的合法替换，收益不为正记 0，L=0 记 0|[C04]|
|`Hdel_FDE`|按 FDE 重新挑最好的合法删除，L=0 不挑，记 0|[C05]|
|`W4_FDE`|FDE(C-eval) 减 FDE(N6)，用已选定的 N6|[C06]|
|`W2_FDE`|FDE(N6) 减 FDE(S)，用已选定的 S|[C07]|

- Top-1 照 MTR 口径：全部 64 路里概率最大，并列取最小原始编号。
- 校正、策略、动作都用 ADE 上已定的，不按 FDE 重新拟合或重新选。H 和 Hdel 不沿用 ADE 的赢家。
- E、H、Hdel 三颗都报，W4、W2 只报过门的种子。合并照现有过门规则。

## 二　存什么

- 每颗每项：点值、窗数、场景间标准误。另存用共用抽样索引前 2,000 行得到的逐次均值，供三颗合并时算登记沿用的那种场景重抽样带。窗数不超过 4 的照小格规则。
- **逐窗、逐动作的 FDE 都不写盘。** AutoBot 那份修订也是这样定的 [C08]。答复三第二节第 3 条说的“每窗留一个 S0 减 S 的差” [C09] 由本件取代，不用做。原生 Top-1 的 FDE 总量照旧。
- 这组数没有 A 到 E 状态，不和 ADE 的 Δ 比，不改任何主终点。

## 三　要成立的

|要成立的|护住什么|该拒的例子|
|---|---|---|
|五个字段三颗齐，合并值等于过门种子的等权平均|只读一次，补不回|拿掉一项，验收必须不过|
|H、Hdel 按 FDE 挑赢家|定义|改成沿用 ADE 的赢家，自造数据上必须对不上|
|W4、W2 的校正取第 30 帧那一行|定义|改成第 29 帧，必须对不上|
|`E_FDE` 与原生总量里的 S0 FDE 相同|同一个量|—|
|这一段报错，主表、补充表、统计表、投影和第 12b 项字节不变，不要求再读|主终点|人为报错一次|
|任何文件里没有逐窗或逐动作 FDE|不写未来坐标|加回一列，检查必须不过|

## 四　时间

和补充件二、答复三并成一次交，目标仍是 12 月 23 日 12:00 前。如果这一段会拖过 08B 和两份 O_CERT，提前说。登记补充由主线总表写、负责人签，首读之前要签好，不挡你现在写程序。

```access
READ | pc | T5\cl436_womd_reader_implementation
READ | pc | T5\cl1329_keyan11
READ | pc | T5\cl1334_first_read_fields
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields
```

```claims
C01 | ruling | T5\cl1334_first_read_fields\OWNER_FDE_AGGREGATES_20261222.txt | 6 | contains "要"
C02 | sha | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 3f0745eabdc85201bdd2d833b28a21a1702727a2d9195341272537e0ceca26d1
C03 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 18 | contains "for every final scene, including scenes with L=0"
C04 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 19 | contains "over the existing legal replacement set, with abstention and zero extension"
C05 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 20 | contains "The nonnegative best FDE gain over the existing policy-legal deletion set"
C06 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 32 | contains "FDE(C-eval) − FDE(N6)"
C07 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 33 | contains "FDE(N6) − FDE(S(F0))"
C08 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 49 | contains "add zero per-action FDE columns"
C09 | sha | T5\cl1334_first_read_fields\REPLY03_MTR_WOMD_FIRST_READ_20261222.md | 86210f0480c387972498dc576c46d38ca08f1d702d7f2e5e8bd029efd2bb9253
C10 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\staged_r3.py | b9ffc8ef603db1f0a7aa5e18a3741c597b99bcb969db64470a55d307cdf8d84e
N01 | nocode | 分级说明
```
