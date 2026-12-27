# 补充 CL1087：更正 CL1084 第 34 行的来源说法，并答读取线的提问（选 1，照做）[C01]

Tier 1 - 判错的代价是适配在来源说不清的行上验过，要重验一次；恢复途径：全部在 PC 上，不读真值，可以重做 [N01]。
Action: run [C02]

写于 2026-12-13 13:20，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：读取线，收到派发 CL1084 后提问的会话 [C01]。

## 统筹的错

派发 CL1084 第 34 行写“PC 上那三份真实无标签行是 118 上跑出来的原生行” [C03]。这句不对，你的质疑成立 [N01]。

- 交付 CL1076 第 76 行写的是：133 上只读取出三颗各 5,858 行 S0 [C04]。
- `rows` 目录里 06 的元数据记的检查点在 133 的 `/mnt/p5plus` 下，08 的在 133 的 `/var/tmp/thsxw_dense08_root_20261211` 下 [C05][C06]。
- 错因：我写那一句时没有读交付 CL1076 的正文，是照文件夹名字里的 118 推的 [N01]。

## 裁定

1. **选 1：按 133 的无标签 S0 抽取件执行 E-2。** 只验格式、有限性和首个最大值下标，不算任何读数 [N01]。
2. 这三份是 DenseTNT 三颗正式主账本的 S0 行，正是主读取将来要消费的那三颗账本的格式，比 118 的行更对口 [C04]。
3. CL1084 第 34 行里“数值不是正式账本的数值”一句作废 [C03]。其余各条不变，E-1 至 E-9 照原样做 [N01]。
4. 这些行没有标签，读它们不占任何访问；本件不含读真值、写访问记录、连服务器的任何授权 [N01]。

派发 CL1084 的字节不改，以本件为准 [N01]。

```access
READ   | pc  | T5\cl1087_supp_cl1084_s0_rows_source_correction
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\rows
```

```claims
C01 | sha | T5\cl1084_dispatch_reader_stage_e_dense_real_inputs\DISPATCH_CL1084_READER_STAGE_E_DENSE_REAL_INPUTS.md | 56ab986a1227e624f52c5e782cad490e7a636d2a96b13bf16a1998c6913da30d
C02 | exec | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\candidate\accept.py | 9f77c511ade38af8810dea84345e64381b6f60cc95ab0bdf04ae7f01da0bdef4
C03 | line | T5\cl1084_dispatch_reader_stage_e_dense_real_inputs\DISPATCH_CL1084_READER_STAGE_E_DENSE_REAL_INPUTS.md | 34 | contains "118 上跑出来的原生行"
C04 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1076_S0PRE118_20261213.md | 76 | contains "133 上只读取出三颗各 5,858 行 S0"
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\rows\s0_meta_20261006.json | 4 | contains "/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/checkpoints/densetnt/20261006/last.pt"
C06 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\rows\s0_meta_20261008.json | 4 | contains "/var/tmp/thsxw_dense08_root_20261211/checkpoints/densetnt/20261008/last.pt"
N01 | nocode | 统筹的更正、裁定与范围说明
```
